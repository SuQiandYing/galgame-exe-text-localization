# Localization tables • Translations • 6000.7 • Unity Editor

## 资料卡片

- 原始网址：https://docs.unity.com/en-us/engine/6000.7/manual/localization/translations/tables
- 来源类型：web-page
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:36.258945+00:00
- 内容校验：b44b1fd7e62f690031a610613219e6e70d12c6b50ac155f8a503a37655fb35e5

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/engine-routes/supplemental/unity.md](../engine-routes/supplemental/unity.md)
- [references/sources.md](../sources.md)

## 提取内容

Understand table collections, keys, entries, and metadata.
Tables store translations. Each locale has its own table, and each key has its own entry. A table collection groups the tables for every locale with the shared key registry, so you author everything in one place.
Collection anatomy
A table collection groups shared key data with one table per locale.
A table collection groups three underlying types:
SharedTableData
is the key registry. It contains every key with its stable ID, its Smart flag, and any shared metadata. All locales share it.
ResourceTable
holds one locale's entries. The Player loads only the tables it needs.
ResourceTableCollection
is the Editor-only asset that ties them together and records which content source serves them.
You can create a collection from the Assets menu or from the Resource Tables window. Refer to Create and edit table collections for more information. Unity keeps the sibling assets in sync when you move, rename, or delete the collection.
Keys and IDs
Every key has a stable numeric ID, assigned by a
DistributedUIDGenerator
so IDs stay unique across machines. A rename keeps the key's ID, so references and shipped data keep working.
Scripts refer to an entry through a
TableReference
and a
TableEntryReference
. A
TableReference
selects the collection by name or globally unique identifier (GUID). A
TableEntryReference
selects the entry by key name or ID. Names read better in code, but GUIDs and IDs survive renames.
Entry types
A key holds one of the following entry types.
Entry type
Description
String
A text value. The most common type, and supports Smart Strings.
Asset
A reference to an asset, one per locale. Common examples are localized textures, audio clips, and fonts.
Each Asset entry also has a per-locale storage mode (Direct or Resources) that decides whether the asset loads with the table or on demand. Refer to Localize assets.
Smart Strings
Each key has a Smart string toggle in the table editor. A smart entry's value is a Smart String format, evaluated at resolve time with the arguments and variables you pass. The flag lives on the key, so a key uses Smart Strings in every locale or in none. To enable Smart Strings on a key, refer to Make an entry dynamic.
Variants
You can add variant rows to a key, so one entry holds several values chosen at runtime by a selector. A selector inspects the runtime environment, for example the current platform or a value your code supplies, and picks one variant row. A typical use is one value per platform.
Variants are an authoring feature of the Resource Tables window; no public scripting API exposes them. To create variants, refer to Add variants.
Metadata
Entries, keys, tables, and the collection's shared data can carry metadata: serializable objects implementing
IMetadata
. The built-in types are:
Metadata
Description
Comment
A note for translators or teammates.
Exclude entry from player export
Unity doesn't write the entry to generated data files; it ships inside the table asset instead.
Exclude entry from editor export
Unity leaves the entry out of files exported for translators.
A variant key is a key with a Variant Selector metadata item attached, and the Add Entry > Variant menu attaches it for you. You don't normally add this metadata manually. Refer to Variants.
To define your own, implement
IMetadata
on a serializable class and mark it with
MetadataAttribute
to control where it can attach.
Additional resources
Create and edit table collections
Import and export table collections
Resource Tables window reference
Generate dynamic text with Smart Strings

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

