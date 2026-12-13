# Hverge 2.000

Hverge 是一套六边形展示字体。适合标题、海报、编号、价格和短句。先用 Regular 或 Medium 试排。Thin 的细线和 Black 的小间隙更适合大尺寸。

## 选择文件

- 桌面版含 18 个独立的 TTF。安装 Desktop 目录下的全部字体后，重新启动排版软件。在源码包中，相同的文件位于 fonts 目录，文件名以 Hverge- 开头。
- 网页版将 Web 目录整体复制到站点，引用 hverge.css。在 CSS 中设置 font-family 为 Hverge，font-weight 为 100 至 900 的整百数，font-style 为 normal 或 italic。建议设置 font-synthesis 为 none。仅需保留页面使用的字款和对应的 @font-face 声明。
- 安装包的 Hverge.html 内嵌全部 18 款网页字体。用浏览器打开，点「给瑞」就能用不同的字重试排那三句英文。试排无需安装或联网。
- 支持排版字族名称的应用会在 Hverge 下列出全部款式。传统四款式菜单会将 Regular、Italic、Bold、Bold Italic 归入 Hverge，其余字重以独立子族显示，各自配有斜体。

| 字重 | 正体 | 斜体 |
| --- | --- | --- |
| 100 | Thin | Thin Italic |
| 200 | ExtraLight | ExtraLight Italic |
| 300 | Light | Light Italic |
| 400 | Regular | Italic |
| 500 | Medium | Medium Italic |
| 600 | SemiBold | SemiBold Italic |
| 700 | Bold | Bold Italic |
| 800 | ExtraBold | ExtraBold Italic |
| 900 | Black | Black Italic |

## 字符与使用范围

每款含 1,188 个原生码位。英文大小写采用两种朝向的六边形。斜体主轴前倾 12°，六角内核换向 30°，前端略作延伸。小写 s 和 z 的腰线向右抬升。

数字等宽。输入 ￥（U+FFE5）获得全角双横人民币符号，输入 ¥（U+00A5）获得窄版。要保留全角符号请用 NFC，避免 NFKC。开启 kern 可应用金额字距，开启 case 可抬高适用的大写标点。中文等其他文字使用独立后备字体。

本项目沿用原始参考设计的授权范围，原参考图的商业使用权尚未核实。本包未附加商业授权。
