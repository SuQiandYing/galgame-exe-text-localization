from __future__ import annotations

import ctypes
import json
import sys
from ctypes import wintypes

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


def measure_gdi(text: str) -> dict[str, int | str]:
    dc = gdi32.CreateCompatibleDC(None)
    if not dc:
        raise win_error("CreateCompatibleDC")
    font = gdi32.CreateFontW(-24, 0, 0, 0, 400, 0, 0, 0, 1, 0, 0, 4, 0, "Microsoft YaHei")
    if not font:
        gdi32.DeleteDC(dc)
        raise win_error("CreateFontW")
    old = gdi32.SelectObject(dc, font)
    try:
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
        missing = [f"U+{ord(character):04X}" for character, glyph in zip(text, glyphs) if glyph == 0xFFFF]
        if missing:
            raise ValueError(f"Font {face_buffer.value!r} lacks glyphs {missing!r}")
        if not gdi32.GetTextExtentPoint32W(dc, text, units, ctypes.byref(size)):
            raise win_error("GetTextExtentPoint32W")
        return {"text": text, "font_face": face_buffer.value, "glyph_count": glyph_count, "utf16_units": units, "width": size.cx, "height": size.cy}
    finally:
        gdi32.SelectObject(dc, old)
        gdi32.DeleteObject(font)
        gdi32.DeleteDC(dc)


def main() -> None:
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
