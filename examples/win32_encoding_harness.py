from __future__ import annotations

import argparse
import ctypes
import json
import sys
from ctypes import wintypes
from typing import TypedDict

if sys.platform != "win32":
    raise SystemExit("This harness requires Windows")

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)

CP932 = 932
CP936 = 936
CP_UTF8 = 65001
MB_ERR_INVALID_CHARS = 0x00000008
WC_NO_BEST_FIT_CHARS = 0x00000400
WC_ERR_INVALID_CHARS = 0x00000080
DEFAULT_CHARSET = 1
SYMBOL_CHARSET = 2
SHIFTJIS_CHARSET = 128
GB2312_CHARSET = 134
TRUETYPE_FONTTYPE = 4
LF_FACESIZE = 32


class LOGFONTW(ctypes.Structure):
    _fields_ = [
        ("lfHeight", wintypes.LONG), ("lfWidth", wintypes.LONG),
        ("lfEscapement", wintypes.LONG), ("lfOrientation", wintypes.LONG),
        ("lfWeight", wintypes.LONG), ("lfItalic", ctypes.c_ubyte),
        ("lfUnderline", ctypes.c_ubyte), ("lfStrikeOut", ctypes.c_ubyte),
        ("lfCharSet", ctypes.c_ubyte), ("lfOutPrecision", ctypes.c_ubyte),
        ("lfClipPrecision", ctypes.c_ubyte), ("lfQuality", ctypes.c_ubyte),
        ("lfPitchAndFamily", ctypes.c_ubyte), ("lfFaceName", wintypes.WCHAR * LF_FACESIZE),
    ]


FontCallback = ctypes.WINFUNCTYPE(
    ctypes.c_int, ctypes.POINTER(LOGFONTW), ctypes.c_void_p, wintypes.DWORD, wintypes.LPARAM
)
gdi32.EnumFontFamiliesExW.argtypes = [wintypes.HDC, ctypes.POINTER(LOGFONTW), FontCallback, wintypes.LPARAM, wintypes.DWORD]
gdi32.EnumFontFamiliesExW.restype = ctypes.c_int
gdi32.GetTextCharset.argtypes = [wintypes.HDC]
gdi32.GetTextCharset.restype = ctypes.c_int

kernel32.MultiByteToWideChar.argtypes = [wintypes.UINT, wintypes.DWORD, ctypes.c_char_p, ctypes.c_int, wintypes.LPWSTR, ctypes.c_int]
kernel32.MultiByteToWideChar.restype = ctypes.c_int
kernel32.WideCharToMultiByte.argtypes = [wintypes.UINT, wintypes.DWORD, wintypes.LPCWSTR, ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.POINTER(wintypes.BOOL)]
kernel32.WideCharToMultiByte.restype = ctypes.c_int

gdi32.CreateCompatibleDC.argtypes = [wintypes.HDC]
gdi32.CreateCompatibleDC.restype = wintypes.HDC
gdi32.CreateFontW.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.BYTE, wintypes.BYTE, wintypes.BYTE, wintypes.BYTE, wintypes.BYTE, wintypes.BYTE, wintypes.BYTE, wintypes.BYTE, wintypes.LPCWSTR]
gdi32.CreateFontW.restype = wintypes.HFONT
gdi32.SelectObject.argtypes = [wintypes.HDC, wintypes.HGDIOBJ]
gdi32.SelectObject.restype = wintypes.HGDIOBJ
gdi32.GetTextExtentPoint32W.argtypes = [wintypes.HDC, wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(wintypes.SIZE)]
gdi32.GetTextExtentPoint32W.restype = wintypes.BOOL
gdi32.GetGlyphIndicesW.argtypes = [wintypes.HDC, wintypes.LPCWSTR, ctypes.c_int, wintypes.LPWORD, wintypes.UINT]
gdi32.GetGlyphIndicesW.restype = wintypes.DWORD
gdi32.GetTextFaceW.argtypes = [wintypes.HDC, ctypes.c_int, wintypes.LPWSTR]
gdi32.GetTextFaceW.restype = ctypes.c_int
gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi32.DeleteObject.restype = wintypes.BOOL
gdi32.DeleteDC.argtypes = [wintypes.HDC]
gdi32.DeleteDC.restype = wintypes.BOOL


def win_error(operation: str) -> RuntimeError:
    return RuntimeError(f"{operation} failed with Win32 error {ctypes.get_last_error()}")


def decode(code_page: int, raw: bytes) -> str:
    source = ctypes.create_string_buffer(raw)
    units = kernel32.MultiByteToWideChar(code_page, MB_ERR_INVALID_CHARS, source, len(raw), None, 0)
    if units <= 0:
        raise win_error(f"decode CP{code_page}")
    result = ctypes.create_unicode_buffer(units + 1)
    copied = kernel32.MultiByteToWideChar(code_page, MB_ERR_INVALID_CHARS, source, len(raw), result, units)
    if copied != units:
        raise win_error(f"decode CP{code_page} second pass")
    return ctypes.wstring_at(ctypes.addressof(result), units)


def encode(code_page: int, text: str) -> bytes:
    source_units = utf16_units(text)
    source = ctypes.create_unicode_buffer(text, source_units + 1)
    is_utf8 = code_page == CP_UTF8
    flags = WC_ERR_INVALID_CHARS if is_utf8 else WC_NO_BEST_FIT_CHARS
    used_default = wintypes.BOOL(False)
    default_pointer = None if is_utf8 else ctypes.byref(used_default)
    units = kernel32.WideCharToMultiByte(code_page, flags, source, source_units, None, 0, None, default_pointer)
    if units <= 0:
        raise win_error(f"encode CP{code_page}")
    output = ctypes.create_string_buffer(units)
    used_default = wintypes.BOOL(False)
    default_pointer = None if is_utf8 else ctypes.byref(used_default)
    copied = kernel32.WideCharToMultiByte(code_page, flags, source, source_units, output, units, None, default_pointer)
    if copied != units:
        raise win_error(f"encode CP{code_page} second pass")
    if not is_utf8 and used_default.value:
        raise ValueError(f"text is not representable in CP{code_page}: {text!r}")
    return output.raw[:units]


def utf16_units(text: str) -> int:
    return len(text.encode("utf-16-le")) // 2


class Measurement(TypedDict):
    text: str
    font_face: str
    glyph_count: int
    utf16_units: int
    width: int
    height: int


def probe_gdi(text: str, family: str) -> tuple[Measurement, int, list[str]]:
    dc = gdi32.CreateCompatibleDC(None)
    if not dc:
        raise win_error("CreateCompatibleDC")
    font = gdi32.CreateFontW(-24, 0, 0, 0, 400, 0, 0, 0, DEFAULT_CHARSET, 0, 0, 4, 0, family)
    if not font:
        gdi32.DeleteDC(dc)
        raise RuntimeError(f"CreateFontW failed for {family!r}")
    old = gdi32.SelectObject(dc, font)
    try:
        if not old:
            raise win_error("SelectObject")
        charset = gdi32.GetTextCharset(dc)
        if charset == DEFAULT_CHARSET:
            raise RuntimeError(f"GetTextCharset could not identify the charset for {family!r}")
        face_buffer = ctypes.create_unicode_buffer(128)
        face_length = gdi32.GetTextFaceW(dc, len(face_buffer), face_buffer)
        if face_length <= 0:
            raise win_error("GetTextFaceW")
        size = wintypes.SIZE()
        units = utf16_units(text)
        glyphs = (wintypes.WORD * units)()
        glyph_count = gdi32.GetGlyphIndicesW(dc, text, units, glyphs, 0x0001)
        if glyph_count == 0xFFFFFFFF or glyph_count != units:
            raise win_error("GetGlyphIndicesW")
        code_units = (wintypes.WORD * units).from_buffer_copy(text.encode("utf-16-le"))
        missing = [f"U+{unit:04X}" for unit, glyph in zip(code_units, glyphs) if glyph == 0xFFFF]
        if not gdi32.GetTextExtentPoint32W(dc, text, units, ctypes.byref(size)):
            raise win_error("GetTextExtentPoint32W")
        measurement: Measurement = {
            "text": text,
            "font_face": face_buffer.value,
            "glyph_count": glyph_count,
            "utf16_units": units,
            "width": size.cx,
            "height": size.cy,
        }
        return measurement, charset, missing
    finally:
        if old:
            gdi32.SelectObject(dc, old)
        gdi32.DeleteObject(font)
        gdi32.DeleteDC(dc)


def measure_gdi(text: str) -> Measurement:
    result, charset, missing = probe_gdi(text, "Microsoft YaHei")
    if missing:
        raise ValueError(f"Font {result['font_face']!r} lacks glyphs {missing!r}")
    if charset == SYMBOL_CHARSET:
        raise ValueError("A symbol font was selected for ordinary text")
    return result


def enumerate_families(dc: int, charset: int) -> dict[str, int]:
    families: dict[str, int] = {}

    @FontCallback
    def collect(font, metrics, font_type, data):
        name = font.contents.lfFaceName
        if name and not name.startswith("@"):
            families[name] = families.get(name, 0) | font_type
        return 1

    query = LOGFONTW()
    query.lfCharSet = charset
    gdi32.EnumFontFamiliesExW(dc, ctypes.byref(query), collect, 0, 0)
    return families


def name_bytes(name: str, code_page: int) -> int | None:
    try:
        raw = encode(code_page, name)
    except ValueError:
        return None
    return len(raw) if decode(code_page, raw) == name else None


def font_inventory() -> dict[str, object]:
    dc = gdi32.CreateCompatibleDC(None)
    if not dc:
        raise win_error("CreateCompatibleDC")
    try:
        families = enumerate_families(dc, DEFAULT_CHARSET)
        japanese = enumerate_families(dc, SHIFTJIS_CHARSET)
        chinese = enumerate_families(dc, GB2312_CHARSET)
    finally:
        gdi32.DeleteDC(dc)
    if not families:
        raise RuntimeError("EnumFontFamiliesExW returned no horizontal families")

    rows = []
    for name, font_type in families.items():
        measured, charset, missing = probe_gdi(name, name)
        rows.append({
            "family": name,
            "actual": measured["font_face"],
            "charset": charset,
            "symbol": charset == SYMBOL_CHARSET,
            "truetype": bool(font_type & TRUETYPE_FONTTYPE),
            "shiftjis": name in japanese,
            "gb2312": name in chinese,
            "cp932_bytes": name_bytes(name, CP932),
            "cp936_bytes": name_bytes(name, CP936),
            "utf8_bytes": len(name.encode("utf-8")),
            "utf16_units": measured["utf16_units"],
            "missing_label_units": missing,
        })
    return {"default": len(families), "shiftjis": len(japanese), "gb2312": len(chinese), "families": rows}


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect Win32 text conversion and GDI fonts.")
    parser.add_argument("--fonts", action="store_true", help="list horizontal families and probe their own labels")
    if parser.parse_args().fonts:
        print(json.dumps(font_inventory(), ensure_ascii=True, indent=2))
        return
    japanese = "かな漢字"
    chinese = "简体中文"
    mixed = "日本語／中文"
    records: list[dict[str, object]] = []
    for code_page, label, text in [(CP932, "cp932", japanese), (CP936, "cp936", chinese), (CP_UTF8, "utf8", mixed)]:
        raw = encode(code_page, text)
        decoded = decode(code_page, raw)
        if decoded != text:
            raise AssertionError((label, raw.hex(), decoded))
        records.append({"case": label, "bytes": raw.hex(), "byte_length": len(raw), "text": decoded, "utf16_units": utf16_units(decoded)})
    try:
        encode(CP932, chinese)
    except ValueError:
        records.append({"case": "cp932_unrepresentable", "passed": True})
    else:
        raise AssertionError("CP932 unexpectedly represented the Chinese sample")
    try:
        decode(CP_UTF8, b"\xE3\x28\xA1")
    except RuntimeError:
        records.append({"case": "invalid_utf8", "passed": True})
    else:
        raise AssertionError("invalid UTF-8 was accepted")
    measurements = [measure_gdi(japanese), measure_gdi(chinese), measure_gdi(mixed)]
    if any(item["width"] <= 0 or item["height"] <= 0 for item in measurements):
        raise AssertionError(measurements)
    payload = json.dumps({"status": "pass", "conversions": records, "gdi_measurements": measurements}, ensure_ascii=True, indent=2)
    sys.stdout.buffer.write(payload.encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
