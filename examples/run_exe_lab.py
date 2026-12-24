"""Build the bundled, editable Windows scene player and test two data-only EXE changes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
from contextlib import nullcontext


SOURCE = Path(__file__).with_name('scene_player.cpp').resolve()


def build(folder: Path, arch: str) -> Path:
    installer = Path(os.environ['ProgramFiles(x86)']) / 'Microsoft Visual Studio' / 'Installer'
    result = subprocess.run(
        [installer / 'vswhere.exe', '-latest', '-products', '*', '-requires',
         'Microsoft.VisualStudio.Component.VC.Tools.x86.x64', '-property', 'installationPath', '-utf8'],
        stdout=subprocess.PIPE, check=True, timeout=20,
    )
    vs_path = result.stdout.decode('utf-8-sig').strip()
    if not vs_path:
        raise RuntimeError('Install Visual Studio C++ desktop tools and a Windows SDK')
    dev = Path(vs_path) / 'Common7' / 'Tools' / 'VsDevCmd.bat'
    shutil.copyfile(SOURCE, folder / SOURCE.name)
    # The batch file has no user-supplied paths or compiler arguments.
    batch = folder / 'build.cmd'
    batch.write_text(
        '@echo off\n'
        'call "%LAB_DEV_CMD%" -no_logo -arch=%1 -host_arch=x64\n'
        'if errorlevel 1 exit /b 1\n'
        'cl /nologo /std:c++17 /W4 /WX /EHsc /utf-8 /O2 /MT scene_player.cpp '
        '/Fe:jp.exe /link /INCREMENTAL:NO /Brepro Gdi32.lib\n', encoding='ascii')
    subprocess.run(['cmd.exe', '/d', '/c', batch.name, arch], cwd=folder,
                   env={**os.environ, 'LAB_DEV_CMD': str(dev)}, stdout=sys.stderr,
                   check=True, timeout=120)
    return folder / 'jp.exe'


def locate_demo_record(image: bytes, arch: str) -> tuple[int, int]:
    """Only used on the freshly compiled player. The .vntext layout is part of our source."""
    pe = struct.unpack_from('<I', image, 0x3c)[0]
    signature, machine, sections, optional = struct.unpack_from('<4sHH12xH', image, pe)
    if (image[:2], signature, machine) != (b'MZ', b'PE\0\0', {'x86': 0x14c, 'x64': 0x8664}[arch]):
        raise ValueError('Unexpected executable architecture or header')
    table = pe + 24 + optional
    matches = []
    for index in range(sections):
        header = table + 40 * index
        name, size, rva, raw_size, raw, flags = struct.unpack_from('<8sIIII12xI', image, header)
        if name == b'.vntext\0':
            if size != 12 or raw_size < size or raw + raw_size > len(image) or flags & 0x20000000:
                raise ValueError('Unexpected test section layout')
            matches.append((raw, rva))
    if len(matches) != 1:
        raise ValueError('Expected one .vntext record in the demo')
    raw, rva = matches[0]
    if image[raw:raw + 12] != struct.pack('<8sI', b'VNTXT01', 932):
        raise ValueError('Test record does not describe original CP932 build')
    return raw + 8, rva + 8


def run_scene(exe: Path, payload: bytes, failure: str | None = None) -> dict:
    p = subprocess.run([exe], input=payload, capture_output=True, cwd=exe.parent, timeout=12)
    if failure is not None:
        if p.returncode != 1 or p.stderr.strip() != failure.encode('ascii'):
            raise RuntimeError(f'Expected {failure!r}, got {p.returncode}, {p.stderr!r}, {p.stdout[:200]!r}')
        return {'rejected': failure}
    if p.returncode:
        raise RuntimeError(f'{exe.name} failed with {p.returncode}, {p.stderr!r}')
    data = json.loads(p.stdout)
    for key in ('face', 'body'):
        data[key] = bytes.fromhex(data[key]).decode('utf-16-be')
    for line in data['lines']:
        line['text'] = bytes.fromhex(line.pop('units')).decode('utf-16-be')
    return data


def check_scene(exe: Path, page: int, script: str, expected: str) -> dict:
    raw = script.encode(f'cp{page}', errors='strict')
    data = run_scene(exe, raw)
    if data['cp'] != page or data['body'] != expected:
        raise ValueError(f'Wrong code page or visible text: {data}')
    lines = data['lines']
    if ''.join(row['text'] for row in lines) != expected.replace('\n', ''):
        raise ValueError(f'Truncated or reordered text: {lines}')
    if any(row['ink'] <= 0 or not 0 < row['width'] <= 132 for row in lines):
        raise ValueError(f'Empty or overflowing line: {lines}')
    data['bytes'] = raw.hex(' ')
    return data


def exercise(folder: Path, arch: str) -> dict:
    original = build(folder, arch)
    image = original.read_bytes()
    offset, rva = locate_demo_record(image, arch)
    hashes = {original.name: hashlib.sha256(image).hexdigest()}
    players = {932: original}
    for page, filename in [(936, 'gbk.exe'), (65001, 'utf8.exe')]:
        changed = image[:offset] + struct.pack('<I', page) + image[offset + 4:]
        exe = folder / filename
        with exe.open('xb') as output:
            output.write(changed)
        if exe.read_bytes() != changed:
            raise OSError(f'Write verification failed for {filename}')
        hashes[filename] = hashlib.sha256(changed).hexdigest()
        players[page] = exe

    samples = [check_scene(original, 932, r'表A\nかな', '表A\nかな')]
    visible = '简体中文全人日\n选项A'
    script = visible.replace('\n', r'\n')
    for page in (936, 65001):
        result = check_scene(players[page], page, script, visible)
        if len(result['lines']) < 3 or result['lines'][-1]['text'] != '选项A':
            raise ValueError('Pixel wrapping or explicit line break failed')
        samples.append(result)
    if samples[1]['lines'] != samples[2]['lines']:
        raise ValueError('GBK and UTF-8 produced different GDI results')
    samples.append(check_scene(players[936], 936, r'乗n\n日', '乗n\n日'))
    samples.append(check_scene(players[65001], 65001, r'日本語\n简体中文', '日本語\n简体中文'))
    wrong = run_scene(original, '中文'.encode('gbk'))
    if wrong['body'] == '中文':
        raise ValueError('Negative control failed to distinguish CP932 from CP936')
    failures = [(932, b'\x82', 'invalid encoded message'),
                (936, b'\x81', 'invalid encoded message'),
                (65001, b'\xe3(\xa1', 'invalid encoded message'),
                (65001, '𠮷'.encode(), 'GDI demo needs printable BMP text'),
                (65001, b'a\0b', 'empty message or embedded NUL'),
                (65001, b'\\x', 'unknown command'),
                (936, b'a' * 65536, 'read failure or oversized scene')]
    for page, payload, reason in failures:
        run_scene(players[page], payload, reason)
    if original.read_bytes() != image:
        raise OSError('Baseline EXE changed')
    return {'status': 'pass', 'arch': arch, 'sha256': hashes, 'data_offset': hex(offset),
            'data_rva': hex(rva), 'wrong_decoder': wrong, 'scenes': samples,
            'rejected': [{'cp': page, 'reason': reason} for page, _, reason in failures]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--arch', choices=['x86', 'x64'], default='x86')
    parser.add_argument('--keep', type=Path, help='Keep builds in this new directory')
    args = parser.parse_args()
    if sys.platform != 'win32':
        parser.error('Windows with Visual Studio C++ tools is required')
    if args.keep:
        args.keep.mkdir()
    with (nullcontext(args.keep) if args.keep else tempfile.TemporaryDirectory(prefix='vn-text-')) as folder:
        print(json.dumps(exercise(Path(folder).resolve(), args.arch), indent=2))


if __name__ == '__main__':
    main()
