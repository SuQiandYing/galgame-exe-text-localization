# CrossChannel MultiTool

## 资料卡片

- 原始网址：https://github.com/Yamato6/VNTools/blob/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/fs-engine/README.md
- 实际读取地址：https://raw.githubusercontent.com/Yamato6/VNTools/36493a72d0f4872ededc3a3c4aeef2db289ad2c3/fs-engine/README.md
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:20:49.940922+00:00
- 内容校验：3c2614d77ef73d72461e2b35183d26e8b632151041923b03d40c56f6458b8771

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/vntools-multi-engine.md](../implementation-notes/vntools-multi-engine.md)

## 提取内容

````markdown
# CrossChannel MultiTool

A Python tool for extracting and repacking `.PD` archive files used by the **FS Engine** in the visual novel **CROSS†CHANNEL**.

## Features

- **Graphical interface** (CustomTkinter) and command line
- **List** the contents of a `.PD` archive and extract all files or only a selection
- **Repack** files into new `.PD` archives, keeping the original mode and file order
- Supports both `PackOnly` and `PackPlus` formats, with automatic mode detection
- Automatic XOR decryption/encryption for `PackPlus` archives
- Preserves original file structure, including subfolders

## Files

| File | Description |
|------|-------------|
| `pd_core.py` | `.PD` format logic (shared by the CLI and the GUI) |
| `crosschannel_tool.py` | Command line tool (opens the GUI when run without arguments) |
| `crosschannel_gui.py` | Graphical interface |
| `build_exe.bat` | Builds a standalone `.exe` with PyInstaller |

## Requirements

- Python 3.8 or higher
- Command line: no external dependencies
- GUI: `customtkinter` and Pillow (`pip install -r requirements.txt`)

## Graphical Interface

```bash
python crosschannel_gui.py
```

- **PD Files**: open a `.PD` and filter its file list. Selecting an image shows a preview.
  - **Extract selected** / **Extract all**: save the selected files or the whole archive.
  - **Pack**: pick a folder and an output `.PD`. In `Auto` mode the archive mode is taken from `_pdinfo.json`.
- Progress bar with a **Cancel** button; cancelling never leaves a half-written `.PD` behind (an existing file is kept intact).

### Standalone executable

```bash
pip install -r requirements.txt
build_exe.bat
```

The result is `dist\CrossChannel_MultiTool_GUI.exe`, which runs without Python installed.

## Usage

### List Files

```bash
python crosschannel_tool.py list <archive.PD>
```

### Extract Files

```bash
python crosschannel_tool.py extract <archive.PD> <output_directory>
```

**Example:**
```bash
python crosschannel_tool.py extract cg.pd output_cg
```

This will extract all files from `cg.pd` into the `output_cg` folder, plus a `_pdinfo.json` file that records the archive mode and original file order.

### Repack Files

```bash
python crosschannel_tool.py pack <input_directory> <output.PD> [PackOnly|PackPlus]
```

**Example:**
```bash
python crosschannel_tool.py pack output_cg new_cg.pd
```

This will create a new `new_cg.pd` archive from all files in the `output_cg` folder (subfolders included). If the mode is omitted, it is read from `_pdinfo.json`, falling back to `PackPlus`. Files listed in `_pdinfo.json` keep their original order; new files are appended alphabetically. `_pdinfo.json` itself is never packed.

## Archive Modes

| Mode | Description |
|------|-------------|
| `PackOnly` | No encryption - files are stored as-is |
| `PackPlus` | XOR encryption with `0xFF` - all bytes are inverted |

Most game archives use `PackPlus` mode.

## PD Archive Format

The `.PD` format structure:

| Offset | Size | Description |
|--------|------|-------------|
| 0x00 | 8 bytes | Mode string (`PackOnly` or `PackPlus`) |
| 0x08 | 56 bytes | Padding (zeros) |
| 0x40 | 8 bytes | File count (uint64, little-endian) |
| 0x48 | 144 × N | File directory entries |
| ... | variable | File data |

**Directory Entry (144 bytes per file):**

| Offset | Size | Description |
|--------|------|-------------|
| 0x00 | 128 bytes | Filename (null-terminated, Latin-1) |
| 0x80 | 8 bytes | File offset (uint64, little-endian) |
| 0x88 | 8 bytes | File size (uint64, little-endian) |

## Known Archive Files

| File | Contents |
|------|----------|
| `cg.pd` | CG images, backgrounds, sprites (PNG) |
| `gx.pd` | Additional graphics (PNG) |
| `bgm.pd` | Background music (OGG) |
| `se.pd` | Sound effects (OGG) |
| `voice.pd` | Character voices (OGG) |
| `script.pd` | Game scripts - Japanese (DSF/DEF) |
| `engscr.pd` | Game scripts - English (DSF/DEF) |
| `tofscr.pd` | Additional scripts (DSF/DEF) |

## Examples

**Extract all game assets:**
```bash
python crosschannel_tool.py extract cg.pd extracted/cg
python crosschannel_tool.py extract bgm.pd extracted/bgm
python crosschannel_tool.py extract voice.pd extracted/voice
python crosschannel_tool.py extract script.pd extracted/script
```

**Modify and repack CG:**
```bash
# 1. Extract
python crosschannel_tool.py extract cg.pd mod_cg

# 2. Edit PNG files in mod_cg folder...

# 3. Repack
python crosschannel_tool.py pack mod_cg cg.pd PackPlus
```

## License

Released under the [MIT License](../LICENSE). No game data is included; you need your own copy of the game. Please respect the original game developers and publishers.

## Credits

- Developed for extracting assets from CROSS†CHANNEL (FS Engine)
- Original game by FlyingShine / Amaterasu Translations

````

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

