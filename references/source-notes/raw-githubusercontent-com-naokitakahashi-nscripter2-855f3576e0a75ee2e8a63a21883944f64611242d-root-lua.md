# -------------

## 资料卡片

- 原始网址：https://raw.githubusercontent.com/NaokiTakahashi/NScripter2/855f3576e0a75ee2e8a63a21883944f64611242d/%E3%82%A8%E3%83%B3%E3%82%B8%E3%83%B3%E6%9C%AC%E4%BD%93/root.lua
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T07:43:43.238580+00:00
- 内容校验：7000c073d9aff378545f5f4eb03e792a38bb2d45dc07dacd62e347ecc44a93b6

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/nscripter2.md](../implementation-notes/nscripter2.md)
- [references/sources.md](../sources.md)

## 提取内容

```text
-------------
--root.lua
--------------
lock.singleton() -- 二重起動の禁止

-------------------------------
-- システムのロード
-------------------------------
archive.dofile("system.lua")

-------------------------------
-- 動作設定
-------------------------------
gui.create(1024,768)      -- 画面の大きさを変えたい場合はこの数字を弄る。コンソールアプリを作る場合はこの行を削除。
basic.utf8_flag=0         -- これを1にすれば、BASICスクリプトをUTF-8で書けます。
basic.textautopauseflag=1 -- これを0にすれば、表示文の文末に自動で\pが補われなくなります。
basic.pad_enable=0        -- 1にするとXBOXパッド入力が有効になります（ボタン機能等の実装は自前で行う必要があります） nscr2pad.dllが必要です。
basic.backlogsize=50      -- バックログのサイズ。行単位。

-------------------------------
-- メインルーチン
-------------------------------
function main ()
	--BASICのソースファイルのロード
	for i=0,99 do
		local fname=string.format("%02d.txt",i)
		if archive.seek(fname) then
			local str=archive.read("\n")
			if basic.utf8_flag==0 then
				str=encoding.ansi_to_utf8(str)
			end
			basic.loadscript(fname,str)
		end
	end

	--BASICの実行
	basic.run() -- 無限ループ
end



--プログラム実行(このファイルの最後にすること。無限ループのため、ここより下は実行されないことになるので）
main()


```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

