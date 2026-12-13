# Hverge 构建说明

九档静态字重，每档配有独立正体和斜体。安装与使用见 [INSTALL.md](INSTALL.md)。[对照样张](Hverge-Specimen.png) 由实际 TrueType 字体排印。

## 项目结构

- `design.py` 定义 62 个字母及数字的骨架与笔画接合方式。`optics/` 保存标点、视觉修正和 OpenType 定位逻辑。
- `family.py` 定义 100–900 字重、斜体、人民币、字距与字体命名。主字干设计值依次为 20、32、45、60、74、88、102、117、132 U。窄交接处减轻增重，字符在 1000 UPM 网格内保持原字宽。
- `unicode18/master.py` 负责预组合拉丁字母、全角字符、圈号等扩展。`unicode18/data/` 保存所需的第三方字体、数据及许可。
- `fonts/` 是构建产物。Hverge-Tester.html 可离线检查多语种混排和码位。网页仅使用 Hverge 时引用 hverge.css，需要配套字库时引用 unicode.css 并保留相对路径与 hverge 类名。
- 正体 Regular 与 1.210 基准的 glyf、loca、hmtx、GPOS、cmap 五表逐字节一致。回归测试固定了这五表的合并 SHA-256。斜体先调整骨架尖端和腰线再描边，并对内核单独换向与调整前缘。

## 构建与测试

使用 Python 3.12、Pillow、Brotli 和 Node.js。Brotli 可用 Python 包或命令行程序。HarfBuzz 测试使用本机动态库，必要时将 HVERGE_HB 指向库文件。字体已随项目提供，使用成品无需安装开发依赖。

```sh
python build.py
python specimen.py
python cover.py
python test_family.py --shape
python test_mcp.py
node test_web.cjs
node test_unicode_ui.cjs
python package_fonts.py download
```

不带 --shape 的测试可独立检查字款命名、轮廓、字宽、字重递增和全部可见字形的栅格化。网页测试对照每个 TTF 核对 WOFF2 解压后的表，并遍历 Unicode 标量验证覆盖分类。

## 本地 MCP

运行 `python configure.py` 可生成当前设备的客户端配置。入口为 `python server.py`，通过标准输入输出通讯。font_glyph、font_verify、font_preview 和 fontcreator_open 可用 tag 指定字体文件名中的款式，如 BoldItalic。默认款式是 Regular，Unicode 也指向 Regular。font_unicode_coverage 按码位报告映射，installed 设为 0 可排除本机字体。font_build 和 font_optical_build 用于单独试验基础骨架与光学参数，输出到 variants 下的新目录。编辑完整字族请修改源码后运行 build.py。

## Unicode 与第三方文件

Unicode 18.0 数据范围内有 172,808 个已编码字符。单列 439 个格式、换行或默认可忽略项后，核对 172,369 个码位。主字族与独立配套字体合计映射 97,962 个。逐区段数据见 fonts/Coverage.csv。码位映射无法保证连写、变体与表情组合的显示结果。可选的额外字库仅在用户点击相应按钮时联网下载。

- Unicode 18.0.0 数据取自 https://github.com/unicode-org/unicodetools/tree/main/unicodetools/data/ucd/18.0.0 ，随包保留经筛选的分类、区块、新增字符和默认可忽略字符数据，见 unicode-license.txt。
- Noto 字体来自 https://github.com/notofonts/noto-fonts 。简体中文为本机 Noto Sans SC 2.04 可变字体按 wght 400 固定生成的静态副本。分别附 ofl-noto.txt 和 ofl-adobe.txt。
- Atlas Pixel BMP、SMP 为 GNU Unifont 16.0.02 的部分字形按点阵独立转换，优先使用其他字体。输入见 https://github.com/cran/hexfont/tree/master/inst/font/precompiled ，附 ofl-unifont.txt。
- Alari Xuwasun Jurchen 取自 https://github.com/mkpoli/jurchen-input ，附 ofl-jurchen.txt。
- Jigmo3 为 2025-09-12 版字云字体的 WOFF2 版本，来自 https://github.com/gloomcheng/the-llm/tree/main/src/assets/fonts-full/jigmo ，CC0 1.0，见 Jigmo.txt 和 https://kamichikoichi.github.io/jigmo/ 。
- 可选补充见 https://github.com/leonsilicon/fontpkg-jigmo 和 https://github.com/thesaurus-linguae-aegyptiae/unihieroglyphica 。
