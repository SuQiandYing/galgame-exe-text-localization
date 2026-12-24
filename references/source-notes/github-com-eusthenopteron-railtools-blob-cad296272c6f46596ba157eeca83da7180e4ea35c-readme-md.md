# RaiLTools

## 资料卡片

- 原始网址：https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/README.md
- 实际读取地址：https://raw.githubusercontent.com/EusthEnoptEron/RaiLTools/cad296272c6f46596ba157eeca83da7180e4ea35c/README.md
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:50.789564+00:00
- 内容校验：97b499b2050dd7af13c58ccedb22ff2d91f9c0581c1e15cbaf64aaa26cba18f7

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/codex-rscript-liar-soft.md](../implementation-notes/codex-rscript-liar-soft.md)
- [references/sources.md](../sources.md)

## 提取内容

````markdown
# RaiLTools

Quick 'n dirty .NET library for working with Liar-soft's and raiL-soft's projects. Mainly tested with Albatross Log.

![Saya meets Albatross](https://raw.githubusercontent.com/EusthEnoptEron/RaiLTools/master/Examples/albatross_edited.jpg "You can do cool stuff.")

## Usage

A few notes for using the library.

### Archive Files (.xfl)

```csharp
var archive = XflArchive.FromFile("archive.xfl");
archive.CreateEntry("newFile.wcg", File.ReadAllBytes("my.wcg"));
archive.Save("archive2.xfl");
archive.ExtractToDirectory("archive_extracted");)
```

### Scenario Files (.gsc)

Scenario files can be loaded like so:

```csharp
var transFile = TransFile.FromGSC("my_text.gsc");
transFile.Save("my_text.txt");
```

Edit the stuff and load it back using:

```csharp
var gscFile = TransFile.FromFile("my_text.txt").ToGSC("my_text.gsc");
gscFile.Save("my_new_text.gsc");
```

#### Reading from Scenario Files

It is possible to a certain degree to read the commands in a scenario file using the `CommandTranslator` or the `CommandTokenizer`.

```csharp
var scenario = GscFile.FromFile("my_text.gsc");
var translator = new CommandTranslator(scenario);

foreach(var command in translator.GetCommands()) {
  Console.WriteLine(command);
}
```

The `CommandTranslator` will try to map the tokens emitted by the tokenizer to subclasses of `ICommand`. If it fails, it will simply create `UnknownCommand` instances. Currently mapped:

- Sprite images
- Background images
- Text
- Goto, AND, Assign and some more operations
- Transitions


### Image Files (.wcg)

Only 32-Bit files are supported.

To turn WCG files into any sort of file you want:

```csharp
using (var wcg = WcgImage.FromFile("my_image.wcg"))
using (var img = wcg.ToImage())
{
    img.Save("my_image.png");
}
```

The images can be turned back in a similar manner:

```csharp
using (var img = Image.FromFile("my_image.png"))
using (var wcg = WcgImage.FromImage(img))
{
    wcg.Save("my_image.wcg");
}
```

Note that the generated WCG files are anything but optimized.


### Canvas Files (.lwg)

Putting aside whether or not they can be called "canvas" files, they store a list of images (WCG) with a position (x, y).

You can load them like so:

```csharp
var canvas = LwgCanvas.FromFile("my_canvas.lwg");
foreach(var image in canvas.Entries)
{
    Console.WriteLine("IMG: {0} [x={1}, y={2}]", item.Path, item.X, item.Y);
}
```

You can also populate a (new) LWG file.

```csharp
var canvas = new LwgCanvas("my_canvas.lwg");
canvas.ReplaceImage("content_wcg", WcgFile.FromFile("content_wcg.wcg"), 0, 0);
canvas.Save("my_new_canvas.lwg");
```

The class also has a few helper methods that make it easy to extract and import entire folders.

````

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

