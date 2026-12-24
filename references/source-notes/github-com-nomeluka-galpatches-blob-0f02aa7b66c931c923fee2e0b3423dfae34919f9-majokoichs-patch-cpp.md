# MAJOKOICHS/patch.cpp

## 资料卡片

- 原始网址：https://github.com/Nomeluka/GalPatches/blob/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/patch.cpp
- 实际读取地址：https://raw.githubusercontent.com/Nomeluka/GalPatches/0f02aa7b66c931c923fee2e0b3423dfae34919f9/MAJOKOICHS/patch.cpp
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:43.104930+00:00
- 内容校验：72c1c4eab1a89df7d5beb8c29718fad219e0086d96fba29fa34b7471632d4f04

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/softpal-runtime.md](../implementation-notes/softpal-runtime.md)
- [references/runtime-cases/softpal-pal-font-and-boundary.md](../runtime-cases/softpal-pal-font-and-boundary.md)

## 提取内容

```cpp
#include <windows.h>
#include <iostream>
#include <stdio.h>
#include "patch.h"

static unsigned int a;//text start
static unsigned int b;//text end 
					 //Narrator 0x0fffffff

static unsigned int script_pos;

INT APIENTRY DllMain(HMODULE hDLL, DWORD Reason, LPVOID Reserved) {

    switch(Reason) {
    case DLL_PROCESS_ATTACH:
        break;
    case DLL_PROCESS_DETACH:
        break;
    }
    return TRUE;
}

void SetOriginOrder(unsigned int ay){
	script_pos = *(unsigned int*)(ordermap+ay);
}

unsigned char* GetChsName(){
	return chstext[script_pos+1];
}

unsigned char* GetChsText(){
	if(chstext[script_pos][0]!=0x00){
		return chstext[script_pos];
	}
	else{
		return chstextbuf + (*(unsigned int*)(chstext[script_pos]+1));
	}
}

extern "C" __declspec(dllexport) void signal(unsigned int pos1, unsigned int pos2){
	b = pos1;
	a = pos2;
	SetOriginOrder(a);
}

extern "C" __declspec(dllexport) void rewriteTXT(unsigned int text_end) {
	unsigned int tail;
	unsigned int base;
	unsigned int pos_relocate2;
	__asm{
		mov eax, dword ptr ss:[text_end]; 
		mov tail,eax;
		mov dl, byte ptr ds:[eax - 1];
		cmp dl, 0x00;
		jz f
l:
		dec eax;
		mov dl, byte ptr ds:[eax];
		cmp dl,0x00;
		jnz l
f:
		mov base, eax;

		inc eax;
		mov edx, dword ptr ds:[eax-0x174];
		mov pos_relocate2, edx;
		mov dl, byte ptr 0x00;
	}


	SetOriginOrder(pos_relocate2);

	unsigned char* pstr = GetChsText();

	int len = 0;
	for(len=0;;len++){
		if(pstr[len]== 0x00){
			len += 1 ;
			break;
		}
	}

	memcpy((unsigned char*)(base+1),pstr,len);
}

extern "C" __declspec(dllexport) void rewriteNM(unsigned int name_start) {
	if(b == 0xfffffff){
		return;
	}
	else{

		unsigned int base;
		unsigned int pos_relocate1;

		__asm{
			mov eax, dword ptr ss:[name_start];
			mov dword ptr base, eax;

			mov edx, dword ptr ds:[eax - 0x70];
			mov pos_relocate1, edx;
		}

		SetOriginOrder(pos_relocate1);

		unsigned char* pstr = GetChsName();

		int len = 0;
		for(len=0;;len++){
			if(pstr[len]== 0x00){
				len += 1 ;
				break;
			}
		}
		
		memcpy((unsigned char*)base,pstr,len);
	}
}
```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

