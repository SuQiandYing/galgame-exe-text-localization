# src/sdhime_patch.c

## 资料卡片

- 原始网址：https://github.com/YuriSizuku/GalgameReverse/blob/f464b803ae344b7e09a429786977e0ff10a19be2/project/krkr/src/sdhime_patch.c
- 实际读取地址：https://raw.githubusercontent.com/YuriSizuku/GalgameReverse/f464b803ae344b7e09a429786977e0ff10a19be2/project/krkr/src/sdhime_patch.c
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:21:24.575829+00:00
- 内容校验：54948a70ac74bfb743728f31dbf49e4948395ff92859b553d7a3c2511e4326fb

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/runtime-cases/kirikiri-sdhime-cp936.md](../runtime-cases/kirikiri-sdhime-cp936.md)

## 提取内容

```c
/*
    krkr_patch.c, by devseed, v0.1
    compile this dll to change locate and redirect patch path
    for SdHime_つばさの丘の姫王
*/
#include<windows.h>
#include<stdio.h>

__declspec(dllexport) void dummy()
{

}

BOOL iat_hook_module(LPCSTR targetDllName, LPCSTR moduleDllName, PROC pfnOrg, PROC pfnNew)
{;
#ifdef _WIN64
#define VA_TYPE ULONGLONG
#else
#define VA_TYPE DWORD
#endif
    DWORD dwOldProtect = 0;
    VA_TYPE imageBase = (VA_TYPE)GetModuleHandleA(moduleDllName);
    LPBYTE pNtHeader = (LPBYTE)(*(DWORD *)((LPBYTE)imageBase + 0x3c) + imageBase); 
#ifdef _WIN64
    VA_TYPE impDescriptorRva = *((DWORD*)&pNtHeader[0x90]);
#else
    VA_TYPE impDescriptorRva = *((DWORD*)&pNtHeader[0x80]); 
#endif
    PIMAGE_IMPORT_DESCRIPTOR pImpDescriptor = (PIMAGE_IMPORT_DESCRIPTOR)(imageBase + impDescriptorRva); 
    for (; pImpDescriptor->Name; pImpDescriptor++) // find the dll IMPORT_DESCRIPTOR
    {
        LPCSTR pDllName = (LPCSTR)(imageBase + pImpDescriptor->Name);
        if (!_stricmp(pDllName, targetDllName)) // ignore case
        {
            PIMAGE_THUNK_DATA pFirstThunk = (PIMAGE_THUNK_DATA)(imageBase + pImpDescriptor->FirstThunk);
            for (; pFirstThunk->u1.Function; pFirstThunk++) // find the iat function va
            {
                if (pFirstThunk->u1.Function == (VA_TYPE)pfnOrg)
                {
                    VirtualProtect((LPVOID)&pFirstThunk->u1.Function, 4, PAGE_EXECUTE_READWRITE, &dwOldProtect);
                    pFirstThunk->u1.Function = (VA_TYPE)pfnNew;
                    VirtualProtect((LPVOID)&pFirstThunk->u1.Function, 4, dwOldProtect, &dwOldProtect);
                    return TRUE;
                }
            }
        }
    }
    return FALSE;
}

BOOL iat_hook(LPCSTR targetDllName, PROC pfnOrg, PROC pfnNew)
{
    return iat_hook_module(targetDllName, NULL, pfnOrg, pfnNew);
}

int WINAPI MultiByteToWideChar_hook(
	UINT CodePage,
	DWORD  dwFlags,
	LPCCH lpMultiByteStr,
	int cbMultiByte,
	LPWSTR  lpWideCharStr,
	int cchWideChar)
{
	int ret = MultiByteToWideChar(936, dwFlags, lpMultiByteStr, cbMultiByte, lpWideCharStr, cchWideChar);
    return ret;
}

int WINAPI WideCharToMultiByte_hook(
	UINT CodePage,
	DWORD dwFlags,
	LPCWCH lpWideCharStr,
	int cchWideChar,
	LPSTR lpMultiByteStr,
	int cbMultiByte,
	LPCCH lpDefaultChar,
	LPBOOL lpUsedDefaultChar
)
{
	int ret = WideCharToMultiByte(936, dwFlags, lpWideCharStr, cchWideChar, lpMultiByteStr, cbMultiByte, lpDefaultChar, lpUsedDefaultChar);
    return ret;
}

BOOL WINAPI IsDBCSLeadByte_hook(BYTE TestChar)
{
    if (TestChar > 0x80) return TRUE;
    else return FALSE;
}

HFONT WINAPI CreateFontIndirectA_hook(LOGFONTA *lplf)
{
    lplf->lfCharSet = GB2312_CHARSET;
    strcpy(lplf->lfFaceName, "simhei");
    return CreateFontIndirectA(lplf);
}

HANDLE WINAPI CreateFileW_hook(
    LPCWSTR lpFileName,
    DWORD dwDesiredAccess,
    DWORD dwShareMode,
    LPSECURITY_ATTRIBUTES lpSecurityAttributes,
    DWORD dwCreationDisposition,
    DWORD dwFlagsAndAttributes,
    HANDLE hTemplateFile)
{
    wchar_t redirect_name[1024];
    size_t name_start;
    for (size_t i=wcslen(lpFileName);i>=0;i--)
    {
        if(lpFileName[i]==L'\\'|| lpFileName[i]==L'/')
        {
            name_start = i+1;
            break;
        }
    }

    // redirect patch
    if(!wcsncmp(&lpFileName[name_start], L"patch", 5))
    {
       size_t name_end=name_start+5;
       while (lpFileName[name_end]!=L'.' && lpFileName[name_end]!=0) name_end++;
       wcsncpy(redirect_name, lpFileName, name_end);
       redirect_name[name_end]=0;
       wcscat(redirect_name, L"_chs.xp3");
       wprintf(L"%ls %ls\n", lpFileName, redirect_name);
    }
    else
    {
        wcscpy(redirect_name, lpFileName);
    }

    return CreateFileW(redirect_name, dwDesiredAccess, dwShareMode, lpSecurityAttributes, dwCreationDisposition, dwFlagsAndAttributes, hTemplateFile);
}

void install_hooks()
{
#ifdef _DEBUG
    AllocConsole();
    //MessageBoxA(0, "debug install", "debug", 0);
    freopen("CONOUT$", "w", stdout);
    printf("install hook\n");
#endif
    if(!iat_hook("kernel32.dll", (PROC)MultiByteToWideChar, 
        (PROC)MultiByteToWideChar_hook))
    {
        MessageBoxA(0, "MultiByteToWideChar hook error", "IAThook error", 0);
    }
	
	if(!iat_hook("kernel32.dll", (PROC)WideCharToMultiByte, 
        (PROC)WideCharToMultiByte_hook))
    {
        MessageBoxA(0, "WideCharToMultiByte hook error", "IAThook error", 0);
    }

    if(!iat_hook("kernel32.dll", (PROC)IsDBCSLeadByte, 
        (PROC)IsDBCSLeadByte_hook))
    {
        MessageBoxA(0, "IsDBCSLeadByte hook error", "IAThook error", 0);
    }

    if(!iat_hook("Gdi32.dll", (PROC)CreateFontIndirectA, 
        (PROC)CreateFontIndirectA_hook))
    {
        MessageBoxA(0, "CreateFontIndirectA hook error", "IAThook error", 0);
    }
	
	// hook loadlibrary CreateFileW
	DWORD oldprotect;
	LPVOID addrCreateFileW = (LPVOID)0x6A8C68;
	if(VirtualProtect(addrCreateFileW, 0X1000, PAGE_EXECUTE_READWRITE, &oldprotect))
	{
		*((DWORD*)addrCreateFileW) = (DWORD)CreateFileW_hook;
		VirtualProtect(addrCreateFileW, 0X1000, oldprotect, &oldprotect);
	}
	else
	{
		MessageBoxA(0, "VirtualProtect error", "IAThook error", 0);
	}

}

BOOL APIENTRY DllMain( HMODULE hModule,
                       DWORD  ul_reason_for_call,
                       LPVOID lpReserved
                     )
{
    switch (ul_reason_for_call)
    {
    case DLL_PROCESS_ATTACH:
        install_hooks();
        break;
    case DLL_THREAD_ATTACH:
    case DLL_THREAD_DETACH:
    case DLL_PROCESS_DETACH:
        break;
    }
    return TRUE;
}
```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

