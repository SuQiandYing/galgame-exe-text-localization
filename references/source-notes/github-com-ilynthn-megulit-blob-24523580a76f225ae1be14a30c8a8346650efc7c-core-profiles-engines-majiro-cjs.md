# engines/majiro.cjs

## 资料卡片

- 原始网址：https://github.com/ilynthn/MeguLit/blob/24523580a76f225ae1be14a30c8a8346650efc7c/core/profiles/engines/majiro.cjs
- 实际读取地址：https://raw.githubusercontent.com/ilynthn/MeguLit/24523580a76f225ae1be14a30c8a8346650efc7c/core/profiles/engines/majiro.cjs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:36.618339+00:00
- 内容校验：b990ff81b24e53dbec958dc80008a2b7d942f0ad6f43ba73d1fafc5bf0258ed3

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/majiro-runtime.md](../implementation-notes/majiro-runtime.md)
- [资源输入候选索引中的 majiro 标签](../resource-candidates.md#tag-majiro)

## 提取内容

```text
// SPDX-License-Identifier: GPL-3.0-or-later
'use strict';
// A message, a name plate, a button face and a row of history can all be
// drawn by the same string function. Only a version with measured surfaces
// can opt in to moving any one of them.
function rect(draw,k,n){
 const t=draw?.engineTable;
 const ints=(v,len)=>Array.isArray(v)&&v.length===len&&v.every(x=>Number.isInteger(x)&&x>=0&&x<=8192);
 if(t?.engine!=='majiro'||(t.centered!==undefined&&t.centered!==1)||!ints(t.canvas,2)||!ints(t[k],n))return false;
 const [w,h]=t.canvas,[x,y,width,height,size]=t[k];
 return w>=320&&h>=240&&size>=8&&size<=96&&size<=height&&width>=size&&x+width<=w&&y+height<=h;
}
function nameLayout(draw){return rect(draw,'nameRect',5);}
function choiceLayout(draw){
 if(!rect(draw,'choiceRect',6))return false;
 const {canvas,choiceRect,choiceInks}=draw.engineTable,[,y,,height,,count]=choiceRect;
 return count>0&&count<=12&&y+height*count<=canvas[1]&&Array.isArray(choiceInks)&&choiceInks.length===2&&
  choiceInks[0]!==choiceInks[1]&&choiceInks.every(x=>Number.isInteger(x)&&x>=0&&x<=0xffffff);
}
function logLayout(draw){
 if(!rect(draw,'logRect',6))return false;
 const [,,,height,size,pitch]=draw.engineTable.logRect;
 return pitch>=size&&pitch<=size*2&&Math.ceil(height/pitch)<=48;
}
function roleMask(draw){
 return (draw?.majiroMessage===true&&logLayout(draw)?1:0)|(draw?.majiroName===true&&nameLayout(draw)?2:0)|
  (draw?.majiroChoice===true&&choiceLayout(draw)?4:0)|(draw?.majiroBacklog===true&&logLayout(draw)?8:0);
}
function combinedMessage(draw,stream){
 // SpecialHookMajiro calls MajiroMessage::Piece on the old stream only.
 // Active measured rows handle NameDisplay first even with #names off.
 return stream==='Majiro'&&draw?.majiroMessage===true&&!(nameLayout(draw)&&(roleMask(draw)&~2));
}
module.exports={engine:'majiro',nameLayout,choiceLayout,logLayout,roleMask,combinedMessage,settings:{source:{scriptSemantics:true}}};

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

