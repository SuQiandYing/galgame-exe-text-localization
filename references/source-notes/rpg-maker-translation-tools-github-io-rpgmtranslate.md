# RPGMTranslate Documentation

## 资料卡片

- 原始网址：https://rpg-maker-translation-tools.github.io/rpgmtranslate/
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:55.594735+00:00
- 内容校验：3c040cf349ce88f224946b3b83b814f3bef03f700fcd55fd3526a18936383ac0

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/rpg-maker-mv-mz.md](../engine-routes/supplemental/rpg-maker-mv-mz.md)
- [references/sources.md](../sources.md)

## 提取内容

First Launch
RPGMTranslate is an open source and simple translation tool for RPG Maker games. Its main strength lies in maintaining a simple file structure and using plain text translation files.
For advanced usage, refer to:
Text Editing
Batch Processing
Settings
Read
Purge
Also, help us improve the docs!
Installation
Download the latest release from GitHub. The program is available as:
Windows: .msi (preferable) or .exe installer
Linux: .deb package or .AppImage
Other platforms: Build from source
On first launch, the program creates:
Settings file: ROOT_DIR/resources/settings.json
Themes file: ROOT_DIR/resources/themes.json
Note: If the interface doesn't load, press F12 to open the console for error messages.
Interface Layout
The screenshot shows the program layout with opened project and tab.
Quick run over it:
Menu bar. Contains File, Help and Language menus.
Utilities panel buttons. Buttons in order: Tab panel, Save, Write, Open, Settings, Themes, Bookmarks, Search, Batch processing, Read, Purge.
Machine translation language inputs.
Right-top section of utilities panel. Contains current tab name display, global progress meter, editable game title and game engine.
Tab content area. That's were all translation is done. It includes row column, source column, and translation columns, where each additional translation column can be created with + button. Translation columns names are changeable.
Important terms:
"Read" refers to parsing text from the game. Read also can be used in append mode, to extend the current translation with new text.
"Write" refers to writing translation to the initial game files, and producing translated RPG Maker compatible files.
"Project" is a directory containing an RPG Maker game, that can be opened in RPGMTranslate.
"Tab" is an entry from the tab panel that opens a specific file.
Hotkeys:
Ctrl and +: Zoom in
Ctrl and -: Zoom out
Opening a Project
Click the Open directory button
Select your RPG Maker game directory (the program handles encrypted .rgss archives)
The program creates an .rpgmtranslate directory containing:
Translation files in plain text format at .rpgmtranslate/translation
Backup directory at .rpgmtranslate/backups
Output files when writing at .rpgmtranslate/output
Optional, but recommended: Initialize git repository and periodically commit changes.
If the game directory already has translation directory, its contents will be copied to .rpgmtranslate/translation, but not vice versa. To bring the translation back to GAME_FOLDER/translation you'll have to manually copy it. This is implemented that way to be as secure as possible, and not accidentally overwrite any translation.
The game's title, engine, current opened tab and translation progress will be displayed in the top-right corner of the UI.
Title is editable, it will be saved and written correctly.
Note: The program, by default, creates backups every 60 seconds and stores up to 99 backups.

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

