# original-engines/bruns.cjs

## 资料卡片

- 原始网址：https://github.com/ilynthn/MeguLit/blob/24523580a76f225ae1be14a30c8a8346650efc7c/services/original-engines/bruns.cjs
- 实际读取地址：https://raw.githubusercontent.com/ilynthn/MeguLit/24523580a76f225ae1be14a30c8a8346650efc7c/services/original-engines/bruns.cjs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:30.739136+00:00
- 内容校验：13c5001054c8a594879a13b904de422e4760b6284a13a37e04b020ef24563e9f

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/bruns-runtime.md](../implementation-notes/bruns-runtime.md)
- [资源输入候选索引中的 bruns 标签](../resource-candidates.md#tag-bruns)

## 提取内容

```text
// SPDX-License-Identifier: GPL-3.0-or-later
'use strict';
const kit=require('./kit.cjs');/* E577 shared engine kit */
/* Bruns system (Belisama ダストマニア・グロテスク～解体挿入新書～): scene/*.bso are "EENC"/"EENZ" files, as in GARbro (MIT,
   ArcFormats/Bruns/ImageEENC.cs): key = (u32 at 4) ^ 0xDEADBEEF, bytes from 8 XOR-ed with the key's bytes in turn, then
   zlib for "EENZ". The scene is Lisp-like Shift-JIS: (a3:send-string "[$B千春$K]台詞$N" n) puts text up, wait-w waits
   for a click. [$X名前$K] names the speaker; $N ends a line, other $X codes are colours/styles. */
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const sj=kit.SJIS;
function decode(b,options){const tag=b.toString('latin1',0,4);if(tag!=='EENC'&&tag!=='EENZ')return b;const key=(b.readUInt32LE(4)^0xDEADBEEF)>>>0,d=Buffer.from(b.subarray(8));
 for(let i=0;i<d.length;i++)d[i]^=(key>>>((i&3)*8))&255;return tag==='EENZ'?zlib.inflateSync(d,options):d;}
function parse(data){const t=sj.decode(decode(data)),lines=[];let name='',text='';
 const flush=()=>{const s=text.replace(/^[　\s]+|[　\s]+$/g,'');if(s&&/[ぁ-ゖァ-ヺ一-龯]/.test(s)){if(name)lines.push(name);lines.push(s);}name='';text='';};
 for(const m of t.matchAll(/\(a3:send-string\s+(?:"((?:[^"\\]|\\.)*)"|([\w-]+))/g)){
  if(m[2]){if(m[2]==='wait-w'||m[2]==='clear')flush();continue;}
  let s=m[1];const who=s.match(/^\[\$[A-Z]([^$\]]*)\$[A-Z]\]/);if(who){flush();name=who[1];s=s.slice(who[0].length);}
  text+=s.replace(/\$[A-Za-z]/g,'');}
 flush();return {lines,anchors:[]};}
/* E577 kit.engine: loose scene\*.bso */
const engine=kit.engine({id:'bruns',hint:'scene\\*.bso',overlay:false,loose:{name:/\.bso$/i,subs:['scene']},parse,test:n=>/\.bso$/i.test(n),extra:{_internal:{decode}}});
const rows=require('./bruns-rows.cjs');
function semanticScenes(dir){
 const models=[];
 for(const file of engine.sources(dir)){
  if(kit.size(file)>16<<20)continue;
  try{
   const model=rows.parse(decode(fs.readFileSync(file),{maxOutputLength:16<<20}),path.basename(file));
   if(model?.records.length)models.push(model);
  }catch{} // Incomplete encryption, CP932 or BSO forms.
 }
 return models;
}
module.exports={decode,parse,engine,semanticScenes,semanticSources:engine.sources};

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

