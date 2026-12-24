# hook_proj2/main.cpp

## 资料卡片

- 原始网址：https://github.com/regomne/chinesize/blob/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/ACPX/hook_proj2/main.cpp
- 实际读取地址：https://raw.githubusercontent.com/regomne/chinesize/0c7be6eed8e1a0c5ab7b25024fc5e21125967c7f/ACPX/hook_proj2/main.cpp
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:21:13.696667+00:00
- 内容校验：3e70fe6eecfcb1ba7c6cd7437539e210a907efb4a0e5848810c3dca7a6ee74b2

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/runtime-cases/acpx-font-only.md](../runtime-cases/acpx-font-only.md)

## 提取内容

```cpp
#include <windows.h>
#include <D3D9.h>

#include "ilhook.h"
#include "FuncHelper.h"
#include "acpx.h"

using namespace std;

#define DP(name,addr,pat,hex) {name,addr,pat,hex,sizeof(hex)-1},
PatchStruct g_Patches[] = {
    // search cmp.*9Fh in IDA
    DP(nullptr, 0x503d8, "\x9f", "\xfe") //quote
};
#undef DP

__declspec(naked) void D3dCreate9()
{
    __asm jmp Direct3DCreate9
}

bool IsHalf(const string& s)
{
    for (auto c : s)
    {
        if ((unsigned char)c >= 0x80)
        {
            return false;
        }
    }
    return true;
}

void HOOKFUNC MyCFI(LPLOGFONTA lfi)
{
	lfi->lfCharSet = 0x86;
    //"ＭＳ ゴシック"
    //if (wcscmp(lfi->lfFaceName, L"MS UI Gothic") == 0)
    //{
    //    wcscpy_s(lfi->lfFaceName, L"SimHei");
    //}
}

void HOOKFUNC MyCW(wchar_t** strp)
{
    if (*strp && wcscmp(*strp, L"想いを捧げる乙女のメロディー") == 0)
    {
        *strp = L"『有少女献鸣的爱之奏章』中文版 | 黙示游戏中文化兴趣小组 译制 | 交流群号：153454926";
    }
}

BOOL WINAPI DllMain(_In_ void* _DllHandle, _In_ unsigned long _Reason, _In_opt_ void* _Reserved)
{
    if (_Reason == DLL_PROCESS_ATTACH)
    {
        PatchMemory(g_Patches, ARRAYSIZE(g_Patches));
        //auto rva = get_ep_rva_from_module_address(GetModuleHandle(nullptr));
        static const HookPointStruct points[] = {
            //{ nullptr, rva, before_start, "r", 0, 0 },

            // CreateFileA XXXX.bin的位置，往前回溯3层左右的函数
            { nullptr, 0x110680, MyOpenFile, "f1", STUB_DIRECTLYRETURN | STUB_OVERRIDEEAX, 0 },
        };

        if (!HookFunctions(points))
        {
            MessageBox(0, L"Hook 失败！", 0, 0);
            return TRUE;
        }

        static const HookPointStructWithName points2[] = {
            { "kernel32.dll", "lstrcmpiA", MyStrcmpi, "12", STUB_DIRECTLYRETURN | STUB_OVERRIDEEAX, 8 },
            { "gdi32.dll", "CreateFontIndirectA", MyCFI, "1", 0, 0 },
            //{ "gdi32.dll", "TextOutA", MyTextout, "f12345", STUB_DIRECTLYRETURN | STUB_OVERRIDEEAX, 20 },
        };
        if (!HookFunctions(points2))
        {
            MessageBox(0, L"Hook2 失败！", 0, 0);
        }
    }
    return TRUE;
}
```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

