# 研究笔记

## 仓库定位

**中文研究文章公开阅读站：用 HTML 发布整理后的研究笔记，提供分类、搜索和文章目录；当前已有马泰观点与亲子情绪识别两篇文章。**

- **可见性：Public（公开）。** 这是面向阅读和分享的发布站。
- 核心入口：[在线阅读首页](https://zhangnenghui339.github.io/research-notes/)、[文章目录数据](catalog.json)、[首页模板](templates/index.template.html)。
- 只发布已经确认可公开的整理稿；私人上下文和原始记录不自动同步到本仓库。

**公开首页：** https://zhangnenghui339.github.io/research-notes/

首页集中展示全部文章，支持主题筛选、标题/简介/标签搜索。每篇文章有独立链接，并能返回首页。

## 五个大类

| 分类 | 内容范围 |
| --- | --- |
| AI 与技术 | AI 前沿、Codex、Agent、产品与技术 |
| 商业与事业 | 创业、SEO、增长、业务合作、CareerRadar |
| 思想与哲学 | 道德经、经典阅读、思维方法与决策 |
| 心理与家庭 | 心理学、脑科学、亲子、关系与家庭教育 |
| 学习与成长 | 学习方法、英语、知识整理与个人成长 |

这是公开阅读站。邮箱的处理状态、账单、凭证、账户资料不作为公开文章栏目；不会自动同步邮件或私人知识库。

## 已发布

- [马泰观点解读](https://zhangnenghui339.github.io/research-notes/gabor-mate.html)
- [父母与儿童的情绪识别能力](https://zhangnenghui339.github.io/research-notes/parent-child-emotion-recognition.html)

原情绪识别论文摘要已从首页移至独立页面；首页现为目录。原首页的章节锚点会跳转到对应文章。

## 添加文章

1. 将获准公开的 HTML 放到根目录，使用稳定的英文文件名。
2. 在 `catalog.json` 的 `articles` 中增加标题、路径、类别、简介、日期和标签。
3. 运行 `python3 scripts/build_index.py`。它生成首页，并更新各文章的返回首页与目录链接。
4. 提交源文件与生成文件至 `main`，验证 GitHub Pages 发布成功。

首页模板位于 `templates/index.template.html`，内容索引位于 `catalog.json`。无第三方依赖，文章及目录均可离线阅读，搜索和筛选使用原生 JavaScript。

GitHub Pages 来源：`main` 分支、仓库根目录；保留 `.nojekyll`。
