# CHOCOLATE020 Academic · v1.0

一个中文理科排版 Skill，支持独立目录、书籍、单题与多题、试卷与解析。所有模式共用一套 XeLaTeX 字体与公式设置。

[查看六页 PDF 样张](docs/sample.pdf) · [查看排版规则](SKILL.md)

![目录、书籍、题解与卷面预览](docs/preview.png)

## 调用示例

| 模式 | 示例指令 | 模板 |
| --- | --- | --- |
| 目录 | `$chocolate020-academic 按提纲单独排目录，保留给定页码。` | [contents.tex](assets/contents.tex) |
| 书籍 | `$chocolate020-academic 把讲义排成书，自动生成目录。` | [book.tex](assets/book.tex) |
| 单题或多题 | `$chocolate020-academic 逐题排版，只保留我标注的思考点。` | [problems.tex](assets/problems.tex) |
| 试卷 | `$chocolate020-academic 分别输出试题卷和解析卷。` | [试题](assets/exam.tex) · [解析](assets/answers.tex) |

## 安装

解压 `chocolate020-academic-v1.0.zip`，将其中的 `chocolate020-academic` 文件夹放到个人技能目录。Windows 默认配置示例：`%USERPROFILE%\.codex\skills\chocolate020-academic\SKILL.md`。下载仓库源码时，去掉目录名的分支后缀，避免重复嵌套。已有同名技能请先备份。

## 直接编译

需要 XeLaTeX、xeCJK、amsmath、amssymb、geometry、TikZ、fancyhdr、needspace，以及散题使用的 tcolorbox（skins、breakable）。字体为 Arial、Microsoft YaHei、Times New Roman。未附字体文件，替换字体请修改 [layout.tex](assets/layout.tex) 并检查分页。

在仓库根目录运行：

```sh
cd assets
xelatex -no-shell-escape -halt-on-error book.tex
xelatex -no-shell-escape -halt-on-error book.tex
```

书稿首次生成目录后继续编译，直到目录页码稳定，本示例共需三遍。其他入口替换文件名即可。样张依次合并独立目录、书稿自动目录与正文、散题、试卷和答案。各文档独立计页，第一页的示例页码不指向合并后的 PDF。
