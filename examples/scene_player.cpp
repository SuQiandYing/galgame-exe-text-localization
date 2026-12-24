// A deliberately small Windows text runtime. Build and exercise with run_exe_lab.py.
#define NOMINMAX
#include <windows.h>
#include <fcntl.h>
#include <io.h>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

struct TextProfile {
    char tag[8];
    UINT code_page;
};

// This record is part of THIS executable's format. Read it at run time.
#pragma section(".vntext", read)
__declspec(allocate(".vntext")) const volatile TextProfile profile = {"VNTXT01", 932};
static_assert(offsetof(TextProfile, code_page) == 8 && sizeof(TextProfile) == 12);

static void check(bool ok, const char* step) {
    if (!ok) throw std::runtime_error(step);
}

static std::wstring read_message(UINT page) {
    check(page == 932 || page == 936 || page == CP_UTF8, "unknown message encoding");
    check(_setmode(_fileno(stdin), _O_BINARY) != -1, "stdin mode");
    constexpr int max_bytes = 65535;  // The demo scene has a 16-bit byte count.
    std::string raw(max_bytes + 1, '\0');
    std::cin.read(raw.data(), static_cast<std::streamsize>(raw.size()));
    check(!std::cin.bad() && std::cin.eof(), "read failure or oversized scene");
    const int bytes = static_cast<int>(std::cin.gcount());
    raw.resize(bytes);
    check(bytes > 0 && raw.find('\0') == std::string::npos, "empty message or embedded NUL");
    const int units = MultiByteToWideChar(page, MB_ERR_INVALID_CHARS, raw.data(), bytes, nullptr, 0);
    check(units > 0, "invalid encoded message");
    std::wstring decoded(units, L'\0');
    check(MultiByteToWideChar(page, MB_ERR_INVALID_CHARS, raw.data(), bytes,
                              decoded.data(), units) == units, "message conversion failed");
    return decoded;
}

// Only the decoded display field uses this grammar. A trail byte 0x5C stays inside its character.
static std::wstring parse_message(std::wstring_view source) {
    std::wstring body;
    for (size_t i = 0; i < source.size(); ++i) {
        const wchar_t ch = source[i];
        check(ch >= L' ' && !(IS_HIGH_SURROGATE(ch) || IS_LOW_SURROGATE(ch)),
              "GDI demo needs printable BMP text");
        if (ch != L'\\') {
            body.push_back(ch);
            continue;
        }
        check(++i < source.size(), "unfinished command");
        if (source[i] == L'n') body.push_back(L'\n');
        else if (source[i] == L'\\') body.push_back(L'\\');
        else throw std::runtime_error("unknown command");
    }
    return body;
}

struct Line {
    std::wstring text;
    int width;
    int ink;
};

// The scene fixture uses horizontal, unshaped BMP text and hard breaks. No glyph fallback.
struct Canvas {
    static constexpr int width = 132;
    static constexpr int height = 64;
    HDC dc = nullptr;
    HFONT font = nullptr;
    HBITMAP dib = nullptr;
    HGDIOBJ old_font = nullptr;
    HGDIOBJ old_bitmap = nullptr;
    void* bits = nullptr;

    Canvas() = default;
    Canvas(const Canvas&) = delete;
    Canvas& operator=(const Canvas&) = delete;
    ~Canvas() {
        if (old_bitmap) SelectObject(dc, old_bitmap);
        if (old_font) SelectObject(dc, old_font);
        if (dib) DeleteObject(dib);
        if (font) DeleteObject(font);
        if (dc) DeleteDC(dc);
    }

    void open() {
        dc = CreateCompatibleDC(nullptr);
        check(dc != nullptr, "CreateCompatibleDC");
        font = CreateFontW(-24, 0, 0, 0, FW_NORMAL, FALSE, FALSE, FALSE, DEFAULT_CHARSET,
                           OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, ANTIALIASED_QUALITY,
                           DEFAULT_PITCH, L"Microsoft YaHei");
        check(font != nullptr, "CreateFontW");
        old_font = SelectObject(dc, font);
        check(old_font != nullptr, "select font");
        BITMAPINFO info{};
        info.bmiHeader.biSize = sizeof(BITMAPINFOHEADER);
        info.bmiHeader.biWidth = width;
        info.bmiHeader.biHeight = -height;
        info.bmiHeader.biPlanes = 1;
        info.bmiHeader.biBitCount = 32;
        info.bmiHeader.biCompression = BI_RGB;
        dib = CreateDIBSection(dc, &info, DIB_RGB_COLORS, &bits, nullptr, 0);
        check(dib && bits, "CreateDIBSection");
        old_bitmap = SelectObject(dc, dib);
        check(old_bitmap != nullptr, "select bitmap");
        check(SetTextColor(dc, RGB(0, 0, 0)) != CLR_INVALID && SetBkMode(dc, TRANSPARENT), "text style");
    }

    Line draw_prefix(std::wstring_view remaining) const {
        // Limit measurement to the maximum number of positive-width pixels in this box.
        const int count = static_cast<int>(std::min(remaining.size(), size_t(width)));
        SIZE size{};
        int fit = 0;
        check(GetTextExtentExPointW(dc, remaining.data(), count, width, &fit, nullptr, &size),
              "GetTextExtentExPointW");
        check(fit > 0 && fit <= count, "no character fits");
        const std::wstring line(remaining.substr(0, fit));
        std::vector<WORD> glyphs(fit);
        check(GetGlyphIndicesW(dc, line.data(), fit, glyphs.data(), GGI_MARK_NONEXISTING_GLYPHS)
                  == static_cast<DWORD>(fit), "GetGlyphIndicesW");
        check(std::find(glyphs.begin(), glyphs.end(), 0xffff) == glyphs.end(), "font lacks glyph");
        check(GetTextExtentPoint32W(dc, line.data(), fit, &size), "GetTextExtentPoint32W");
        check(size.cx > 0 && size.cx <= width && size.cy <= height, "measured line exceeds box");
        check(PatBlt(dc, 0, 0, width, height, WHITENESS), "clear DIB");
        check(TextOutW(dc, 0, 0, line.data(), fit), "TextOutW");
        check(GdiFlush(), "GdiFlush");
        const auto* pixels = static_cast<const std::uint32_t*>(bits);
        int ink = 0;
        for (int i = 0; i < width * height; ++i) {
            if ((pixels[i] & 0xffffff) != 0xffffff) ++ink;
        }
        return {line, size.cx, ink};
    }
};

static void print_units(std::wstring_view text) {
    for (wchar_t ch : text) std::printf("%04x", static_cast<unsigned>(ch));
}

int main() {
    try {
        const UINT page = profile.code_page;
        const auto body = parse_message(read_message(page));
        Canvas canvas;
        canvas.open();
        wchar_t face[LF_FACESIZE]{};
        check(GetTextFaceW(canvas.dc, LF_FACESIZE, face) > 0, "GetTextFaceW");
        std::vector<Line> lines;
        size_t start = 0;
        for (;;) {
            const auto stop = body.find(L'\n', start);
            auto segment = std::wstring_view(body).substr(start, stop - start);
            if (segment.empty()) lines.push_back({L"", 0, 0});
            while (!segment.empty()) {
                lines.push_back(canvas.draw_prefix(segment));
                segment.remove_prefix(lines.back().text.size());
            }
            if (stop == std::wstring::npos) break;
            start = stop + 1;
        }
        std::printf("{\"cp\":%u,\"acp\":%u,\"face\":\"", page, GetACP());
        print_units(face);
        std::printf("\",\"body\":\"");
        print_units(body);
        std::printf("\",\"lines\":[");
        for (size_t i = 0; i < lines.size(); ++i) {
            const auto& line = lines[i];
            std::printf("%s{\"units\":\"", i ? "," : "");
            print_units(line.text);
            std::printf("\",\"width\":%d,\"ink\":%d}", line.width, line.ink);
        }
        std::puts("]}");
        return 0;
    } catch (const std::exception& error) {
        std::fprintf(stderr, "%s\n", error.what());
        return 1;
    }
}
