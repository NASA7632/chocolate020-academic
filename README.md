# CHOCOLATE020 Academic · v1.1

## 公众号 · 墨滴

[编辑规范与示例](docs/wechat.md) · [独立蓝紫 CSS](assets/mdnice.css)

```text
$chocolate020-academic 公众号换色，只提供蓝紫主题，不改原稿。
$chocolate020-academic 公众号编辑，保留我的语气，只润色文字，严格保留代码结构并校验。
$chocolate020-academic 公众号新稿，按附件的多解结构写，输出墨滴 Markdown。
```


统一采用 TutorCat 排版风的中文理科排版 Skill，支持独立目录、书籍、单题与多题、试卷与解析。PDF 模式共用一套 XeLaTeX 字体与公式设置。

[查看七页 PDF 样张](docs/sample.pdf) · [字体与颜色](docs/style.md) · [查看排版规则](SKILL.md)

![目录、书籍、题解与卷面预览](docs/preview.png)

## [调用示例](docs/prompts.md)

| 模式 | 示例指令 | 模板 |
| --- | --- | --- |
| 目录 | `$chocolate020-academic 按提纲单独排目录，保留给定页码。` | [contents.tex](assets/contents.tex) |
| 书籍 | `$chocolate020-academic 把讲义排成书，自动生成目录。` | [book.tex](assets/book.tex) |
| 物理 | `$chocolate020-academic 按物理讲义排版，标明受力和单位。` | [physics.tex](assets/physics.tex) |
| 单题或多题 | `$chocolate020-academic 逐题排版，只保留我标注的思考点。` | [problems.tex](assets/problems.tex) |
| 试卷 | `$chocolate020-academic 分别输出试题卷和解析卷。` | [试题](assets/exam.tex) · [解析](assets/answers.tex) |

## 安装

解压 `chocolate020-academic-v1.1.zip`，将其中的 `chocolate020-academic` 文件夹放到个人技能目录。Windows 默认配置示例：`%USERPROFILE%\.codex\skills\chocolate020-academic\SKILL.md`。已有同名技能请先备份。

## 直接编译

需要 XeLaTeX、xeCJK、amsmath、unicode-math、stix2-otf、geometry、TikZ、fancyhdr、needspace、tcolorbox（skins、breakable）。示例编译环境使用 PingFang SC Regular、Avenir Book、Helvetica Neue 和 STIX Two Math。字体匹配见 [fonts.tex](assets/fonts.tex)。不附字体文件。

在仓库根目录运行：

```sh
cd assets
xelatex -no-shell-escape -halt-on-error book.tex
xelatex -no-shell-escape -halt-on-error book.tex
```

书稿首次生成目录后继续编译，直到目录页码稳定，本示例共需三遍。其他入口替换文件名即可。样张依次为独立目录、书稿自动目录与数学正文、物理、散题、试卷和答案。各文档独立计页。

