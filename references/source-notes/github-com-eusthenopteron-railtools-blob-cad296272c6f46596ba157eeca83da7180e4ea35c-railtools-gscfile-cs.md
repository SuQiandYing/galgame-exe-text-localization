# RailTools/GscFile.cs

## 资料卡片

- 原始网址：https://github.com/EusthEnoptEron/RaiLTools/blob/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/GscFile.cs
- 实际读取地址：https://raw.githubusercontent.com/EusthEnoptEron/RaiLTools/cad296272c6f46596ba157eeca83da7180e4ea35c/RailTools/GscFile.cs
- 来源类型：github-fixed-file
- 资料状态：archived
- 抓取时间：2026-12-24T05:19:50.688124+00:00
- 内容校验：19230e25f2546b50d9efa6c8b9872d45a957383cad338c423a764dd6a9f9c803

## 本地使用范围

本页是该来源的本地资料卡片。网页只提取可读正文，固定提交只保留可读文本或源码内容。页面导航、脚本、样式和原始 HTML 没有进入本地资料层。

本项目中引用它的文档：

- [references/implementation-notes/codex-rscript-liar-soft.md](../implementation-notes/codex-rscript-liar-soft.md)
- [references/sources.md](../sources.md)

## 提取内容

```csharp
﻿using RaiLTools.Tools;
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace RaiLTools
{
    //abstract class CommandType
    //{
    // Text: [x51 x00 x00 x00] [int32 (Voice?)] [int32] [int32] [int32] [int16 (line number)] [int16] [x01 00 00 00]
    // ????: [xC8 00] [int32 ???] [int32 x 10]
    // Event: 1A 00 14 00 [int16 ev num] [int16]
    // Sprite: 1A 00 FF 00 [int32 (on/off? 0 = on, 1 = 0ff)] [int32 (pos?)] [int16 evbu number]
    // Cutin: 1A 00 1E 00 [int32] 0A 00 00 00 [int16 (evcut number)]
    // SFX: 3E 00 ... (e.g. 3E 00 36 0C 00 00 3F 00 00 00 00 00 00 00 00 00 00 00 00 00 )
    // Shake: 17 00 ... (e.g. 17 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 )
    // Fade?: C8 00 ... (e.g. C8 00 40 16 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 )
    // 
    //}


    public class GscFile
    {
        private Encoding JIS = Encoding.GetEncoding("shift_jis");

        public int FileLength;
        public int HeaderLength;
        public int CommandLength;
        public int StringDeclarationLength;
        public int StringDefinitionLength;
        public int Unknown1;
        public int Unknown2;
        public int Unknown3;
        public int Unknown4;

        public byte[] CommandSection;
        int[] StringLengths;
        public string[] Strings;

        byte[] EndSequence;

        private GscFile() { }
        private GscFile(Stream inputStream)
        {
            using (var reader = new BigEndianBinaryReader(inputStream))
            {
                // -- HEADER
                FileLength = reader.ReadInt32();
                HeaderLength = reader.ReadInt32();
                CommandLength = reader.ReadInt32();
                StringDeclarationLength = reader.ReadInt32();
                StringDefinitionLength = reader.ReadInt32();
                Unknown1 = reader.ReadInt32();
                Unknown2 = reader.ReadInt32();
                Unknown3 = reader.ReadInt32();
                Unknown4 = reader.ReadInt32();

                // -- COMMANDSECTION
                CommandSection = reader.ReadBytes(CommandLength);

                // -- STRING DECLARATION
                reader.ReadBytes(8); // Skip first 8 bytes
                StringLengths = new int[StringDeclarationLength / 4 - 2 + 1];
                Strings = new string[StringLengths.Length];

                for (int i = 0; i < StringLengths.Length - 1; i++)
                {
                    StringLengths[i] = reader.ReadInt32();
                }

                // We need to determine the last one ourselves
                if (StringLengths.Length > 0)
                {
                    StringLengths[StringLengths.Length - 1] = StringDefinitionLength;
                }

                reader.ReadByte(); // Skip 0 byte

                int toread, read = 1;

                for (int i = 0; i < Strings.Length; i++)
                {
                    toread = StringLengths[i];
                    byte[] bytes = reader.ReadBytes(toread - read - 1);

                    Strings[i] = JIS.GetString(bytes);
                    reader.ReadByte(); // Trailing 0


                    read = toread;
                }



                List<byte> endSequence = new List<byte>();
                byte[] buffer = new byte[0xFF];
                while ((read = reader.Read(buffer, 0, buffer.Length)) > 0)
                {
                    byte[] readBytes = new byte[read];
                    Array.Copy(buffer, readBytes, read);
                    endSequence.AddRange(readBytes);
                }

                EndSequence = endSequence.ToArray();
            }
        }

        public static GscFile FromStream(Stream inputStream)
        {
            return new GscFile(inputStream);
        }

        public void Save(string path)
        {
            if (File.Exists(path)) File.Delete(path);
            using (var stream = File.OpenWrite(path))
            {
                Save(stream);
            }
        }
        public void Save(Stream outputStream)
        {
            using (var writer = new BigEndianBinaryWriter(outputStream))
            {
                // -- WRITE HEADER
                writer.Write(FileLength);
                writer.Write(HeaderLength);
                writer.Write(CommandLength);
                writer.Write(StringDeclarationLength);
                writer.Write(CalculatedStringDefinitionLength);
                writer.Write(Unknown1);
                writer.Write(Unknown2);
                writer.Write(Unknown3);
                writer.Write(Unknown4);

                // -- WRITE COMMAND SECTION
                writer.Write(CommandSection);

                // -- WRITE STRING LENGTHS
                writer.Write(0);
                writer.Write(1);

                int bytes = 1;
                for (int i = 0; i < Strings.Length - 1; i++)
                {
                    bytes += JIS.GetByteCount(Strings[i]) + 1;
                    writer.Write(bytes);
                }

                writer.Write((byte)0);

                foreach (String str in Strings)
                {
                    writer.Write(JIS.GetBytes(str));
                    writer.Write((byte)0);
                }

                writer.Write(EndSequence);

                long length = writer.BaseStream.Position;
                writer.Seek(0, SeekOrigin.Begin);
                writer.Write((int)length);
            }
        }

        private int CalculatedStringDefinitionLength
        {
            get
            {
                int l = 1;
                foreach (string str in Strings)
                {
                    l += JIS.GetByteCount(str) + 1;
                }

                return l;
            }
        }

        public static GscFile FromFile(string path)
        {
            using (var stream = File.OpenRead(path))
            {
                return GscFile.FromStream(stream);
            }
        }

        public static GscFile FromBytes(byte[] bytes)
        {
            using (var stream = new MemoryStream(bytes))
            {
                return GscFile.FromStream(stream);
            }
        }
    }
}

```

## 证据边界

这份资料只支持来源页面或固定提交实际写出的内容。它不自动证明其它游戏版本、其它引擎分支或目标商业 EXE 具有相同的运行时路径。

