# chennet 的学习站 · ESP32 / 编程中文教程

一个开源的**中文编程与嵌入式教程站**源码。用 [Hugo](https://gohugo.io/) 构建（配套 Node 脚本做内容预处理、导航生成、链接重写与 Pagefind 分片搜索索引），纯静态、无后端依赖。

> **线上站点**：<https://study.chennet.dpdns.org>
> **内容后台**：<https://study.chennet.dpdns.org/admin/>
> **仓库地址**：<https://github.com/chq201019/study-wiki>

## 这个站讲什么

两条主线，各自独立成篇：

| 主线 | 内容 | 入口 |
| --- | --- | --- |
| **软件编程** | Python · C · C++，从语法到内存模型、并发、工程化 | `docs/software/` |
| **硬件开发** | ESP32（S3 主线）· STM32 · Linux 嵌入式 | `docs/hardware/` |

外加：

- **快速上手**（`docs/quickstart/`）：全程米思齐拖积木，零基础做出能跑的东西，不讲原理
- **速查表**（`docs/reference/`）：引脚映射、常用模块接线、API 对照、错误码、示例库、库版本
- **实战项目**（`docs/course/l7-engineering/projects/`）：五个可直接动手的完整项目，接线 + 代码 + 验收标准
- **AI 辅助开发**（`docs/ai-coding/`）：怎么让 agent 真正干活，而不是产出一堆看起来对的代码
- **学科专区**（`docs/subjects/`）：高中数学 / 物理 / 化学复习专题，考点、公式、例题与易错点

## 内容原则

这个站的代码示例尽量**在本机实测**过，输出直接贴原文；凡是无法实测的地方会明确标注依据来源。勘误时优先修「读者照着做会出错」的问题——比如错误的引脚号、编译不过的分区表、说反的机制。

每页统一结构：目标 → 原理 → 接线/配置 → 代码 → 验证 → 常见坑 → 下一步。

## 本地开发

```bash
npm install          # 安装 KaTeX / Mermaid / Pagefind
npm run build        # 内容预处理 → Hugo → 链接重写 → Pagefind 分片索引，产出 build/
```

Hugo 可执行文件默认放在 `tools/bin/hugo.exe`（Windows）或 `tools/bin/hugo`（Linux），也可用环境变量 `HUGO_BIN` 指定；需要 Hugo v0.172.x。
构建脚本会按 24MB/4000 页把文档切成多个分片分别建立 Pagefind 索引，避免整站索引内存占用过高。

技术栈：Hugo 0.172 + Goldmark + Node 构建脚本 + Pagefind 分片搜索 + KaTeX + Mermaid。

## 目录结构

```text
docs/
├── software/            Python / C / C++（每条线有「零基础」与「进阶」两档）
├── hardware/
│   ├── esp-basics/      ESP32 零基础
│   ├── stm-basics/      STM32 零基础
│   └── linux/           Linux 进阶（含 linux-basics/）
├── course/              ESP32 完整教程 L0~L7（l7-engineering/projects/ 为五个实战项目）
├── chips/               STM32 深讲 + 其他芯片
├── quickstart/          米思齐快速上手
├── reference/           速查表
├── subjects/            学科专区（数学 / 物理 / 化学）
└── ai-coding/           AI 辅助开发

static/img/diagrams/     示意图（由 scripts/gen_diagrams*.py 生成，可重跑）
scripts/                 示意图生成器 + 内容校验脚本
```

## 部署

站点已从 Docusaurus 迁移到 Hugo（2026-12-24）。线上服务器 `/opt/study-wiki/` 的目录约定：

```text
workspace/   站点源码（Hugo + Node 构建脚本），内容后台读写这里
www/         构建产物，nginx 指向这里
publish.sh   发布脚本：替换 www + 预压缩 + reload nginx
admin/       内容后台服务（零依赖 Node）
```

本地或服务器构建都需要 Node.js >= 20，以及 Hugo v0.172.x（Windows 放 `tools/bin/hugo.exe`，Linux 放 `/usr/local/bin/hugo`）。

### 方式一：内容后台（只改 `docs/` 时最快）

打开 <https://study.chennet.dpdns.org/admin/> → 输密码 → 点页面 → 改 → **保存并发布**。

后台自动完成：备份旧版到 `backups/` → `npm run build`（Hugo + Pagefind）→ `publish.sh build` 替换 `www/` 并重载 nginx。**构建失败不会影响线上**，仍是上一个可用版本。编辑框上方有「选择图片」，上传后自动插入 `![说明](路径)`。

> ⚠️ 后台只接受 `docs/**/*.md` / `.mdx`。改模板、脚本或配置（`layouts/`、`scripts/`、`hugo.toml` 等）要走方式二。

### 方式二：本地改完推送

```bash
npm install
npm run build                          # 本地确认构建通过
```

同步源码到服务器 `/opt/study-wiki/workspace`，然后在服务器构建并发布：

```bash
cd /opt/study-wiki/workspace
npm run build
sh /opt/study-wiki/publish.sh build
```

服务器重建前请留意磁盘空间：`build/` 约 7GB，`www/` 约 8GB，`publish.sh` 采用同盘替换，不额外复制整份产物。

### 回滚

后台每次保存都在 `backups/` 留了旧版，覆盖回 `workspace/docs/` 后重新构建发布即可：

```bash
ls -t /opt/study-wiki/backups/ | head
cp /opt/study-wiki/backups/<文件名>.bak /opt/study-wiki/workspace/docs/<原路径>
cd /opt/study-wiki/workspace && npm run build && sh /opt/study-wiki/publish.sh build
```

### 常见故障

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 发布后页面没变化 | 只改了 `docs/` 之外的文件 | 配置类改动走方式二，后台不处理 |
| 构建内存不足 | Pagefind 分片并发过高 | 加 `PAGEFIND_SHARDS_CONCURRENCY=1` 重跑 |
| 后台打不开 | `study-admin` 服务挂了 | `systemctl status study-admin` / `journalctl -u study-admin -f` |
| 站点 502 | nginx 或 cloudflared 异常 | `nginx -t && systemctl reload nginx` |

### 部署前自检

本地 `npm run build` 必须通过——确认 `build/index.html`、`build/docs/*/index.html`、`build/pagefind/shards.json` 均生成。

## 内容校验

提交前跑这几个脚本（本地几秒钟，能拦下绝大多数构建失败）：

```bash
node scripts/check_sidebar.js         # sidebars.ts 语法
python scripts/check_docid.py         # doc id 与文件名一致
python scripts/check_jsx_safe.py      # 正文裸 < 会被当 JSX
python scripts/check_links.py         # 相对链接是否指向真实页面
python scripts/check_mdx_all.py       # admonition ::: 配对
python scripts/check_frontmatter.py   # frontmatter 合法性
```

示意图可重跑生成：

```bash
python scripts/gen_diagrams.py        # 输出到 static/img/diagrams/
```

## 约定

- 每页 frontmatter 必须有 `title` / `sidebar_position` / `description`
- `index.mdx` 不要写 `id:`（会整体替换路径 id，多个 index 会撞车）
- 站内链接指向目录首页写 `../xxx/`，不写 `../xxx/index`
- admonition 用方括号标题语法 `:::tip[标题]`；MDX 不支持 `<!-- -->` 注释
- 数学公式用 KaTeX：行内 `$...$`，块级 `$$...$$`（`remark-math` + `rehype-katex`，CSS 在 `src/client/katex-css.ts` 引入，字体随构建自托管）
- 正文里要写**字面美元符号**必须转义成 `\$`（否则会被当成公式起始）
- 一页不超过约 2000 行，超了就拆

## 许可

本仓库**全部内容**（教程文字、图片、脚本、站点代码）统一采用 [MIT License](./LICENSE)。

这意味着你可以自由地：**使用、复制、修改、合并、发布、分发、再许可、销售** —— 包括商业用途，
无需通知作者、无需分成。唯一要求是保留版权声明与许可声明。

> 本项目此前对教程内容使用 CC BY-NC-SA 4.0（禁止商业使用）。
> 自本次提交起统一改为 MIT，**此前的非商业限制不再适用于后续版本**。

