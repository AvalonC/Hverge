![Hverge · 赫瓦格。汝若将降世，切戒罪行恶果，唯使光明降临。](Hverge.svg)

# Hverge · 赫瓦格

**[下载字体 2.000](https://github.com/AvalonC/Hverge/raw/refs/heads/main/download/Hverge-2.000.zip)**　 ·　 [下载离线试排页](https://github.com/AvalonC/Hverge/raw/refs/heads/main/download/Hverge.html)　 ·　 [看全套字重](Hverge-Specimen.png)　 ·　 [安装说明](INSTALL.md)

我想试一下，如果在元星的终端上敲下 `GA-17`，屏幕上会出现什么？

后来又想到一个比较现实的问题。假如我在商都买了一杯咖啡，拿到小票，上面那个「￥」应该长什么样？

于是连人民币符号也画了。

Hverge 的名字取自《纳米核心》里的赫瓦格机关。这是一套爱好者做的展示字体，九个字重，每个字重都有一款斜体。下载包里有桌面用的 TTF、网页用的 WOFF2，还有一个双击就能打开的试排页。

## 留给瑞的三句话

> 汝若将降世<br>
> 切戒罪行恶果<br>
> 唯使光明降临

> Should you come into this world,<br>
> beware the bitter fruit of sin.<br>
> Bring only light.

原文出自[《纳米核心》](https://mt.sohu.com/20171121/n523084723.shtml)。英文是我给这张字样做的译文。

我在最后一句上停了一下。翻成英文，三个词就够了。

## 先打一个 O，再打一个 0

两个字的外框是一样的。中间多了一颗六边形，就成了数字 0。

再切到斜体。外框往前倾了 12°，里面那颗六边形转了 30°。小写的 `s` 和 `z` 也跟着抬了一下腰。把 `O0o` 放在一起看，比看这段说明直观得多。

[![九档字重的正斜体对照，底部为全角人民币金额样张](Hverge-Specimen.png)](Hverge-Specimen.png)

想试试别的，可以敲 `N.S.P.`、`Baldur`、`Fenrir`，或者你自己的名字。小票上的金额我先填了 `￥17.00`。

## 如果你也想改几个字

字母和数字的骨架在 [design.py](design.py)，斜体和字重在 [family.py](family.py)。改完以后怎么把它变成一套能安装的字体，写在[构建说明](BUILD.md)里。

每款 Hverge 收录 1,188 个码位。样张里的英文用 Hverge 排印，中文由配套字体或系统字体显示。

这是《纳米核心》的非官方同人项目。原作及相关设计归各自权利人所有。原参考图的商业使用权尚未核实，本项目未授予商业使用许可。第三方字库与数据的来源、许可见[这里](BUILD.md#unicode-与第三方文件)。
