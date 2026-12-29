# chennet 的学习站 · 软件 / 硬件 / 多平台速查

一个开源的**中文编程与嵌入式教程站**源码，使用 [Hugo](https://gohugo.io/) 构建，配套 Node 脚本完成内容预处理、导航生成、链接重写与 Pagefind 分片搜索索引，纯静态、无后端依赖。

> **线上站点**：<https://study.chennet.dpdns.org>  
> **内容后台**：<https://study.chennet.dpdns.org/admin/>  
> **GitHub 仓库**：<https://github.com/chq201019/study-wiki>

## 这个站有什么

| 板块 | 内容 | 入口 |
| --- | --- | --- |
| **软件编程** | Python / C / C++ / Rust 四门语言主线（含零基础教程，章节合并为完整长文）＋ 算法、系统网络（含 MCU TLS、RTOS 内存与崩溃调试）、测试（含静态分析/模糊测试/故障注入）、安全（含安全 OTA/设备身份 mTLS、SBOM 与 CVE 管理）、边缘 AI、嵌入式 Rust/DSP/架构、Matter/Thread、BLE Mesh | `docs/software/` |
| **硬件开发** | ESP32（S3 主线 + ESP32 零基础）、STM32（零基础）、Linux 嵌入式（含设备树实战）；25 个硬件专题（含叠层阻抗、USB Host、编码器测速、运放信号链、死机现场分析、CAN-FD、EtherCAT、BLE GATT 吞吐等）；开发板图鉴（36 块板卡） | `docs/hardware/` |
| **完整教程** | ESP32-S3 完整教程 L0～L7（预备知识 → 工程化与毕业项目） | `docs/course/` |
| **其他芯片** | STM32 深讲专栏、AVR/8051/MSP430/国产 MCU 等 | `docs/chips/` |
| **AI 辅助开发** | 终端 agent 上手指南、任务书模板与常用提示词、ESP32-S3 实战流程、验收清单与排错、只读 Code Review、质量评测与回归、批量迁移与重构 | `docs/ai-coding/` |
| **多平台速查表** | 引脚映射（36 块开发板，每块一页）、错误码、模块接线、API 对照、库与版本、跨平台移植、参考示例、现场排障速查 | `docs/reference/` |

### 多平台覆盖

ESP32 家族（S3 / C3 / C6 / S2 / classic / CAM / WROOM）、STM32（F103 Blue Pill / F4 / G4 / H7 / L4 / NUCLEO / 最小系统板）、RP2040/RP2350（Pico / Pico 2）、nRF52/nRF52840 DK、AVR/ATmega328P（Arduino UNO）、8051/STC（STC89C52RC / STC8H）、MSP430G2553、Linux 开发板（树莓派 4B/5/Zero、香橙派、RK3568、ROCK Pi、全志 H 系列）。

## 内容组织与统一风格

- 全站 **684 篇**文档统一 frontmatter：`title` / `description` / `tags`（按板块统一为软件编程、硬件开发、完整教程、其他芯片、速查表、AI 辅助开发）。
- 所有页面标题层级统一：H1 与 `title` 一致，章节用 H2/H3，页面不再保留轮次批注、生成尾注或「分页版」中间页。
- 语言主线原先拆成多页的小节已合并为完整章节页（Python / C / C++ / 嵌入式 Linux / L0 C 语言核心），减少跳转。
- Rust 教程重写为 24 章完整章节 + 5 个专题（每章一页），删除冗长重复的生成页。

## 内容原则

- 代码示例尽量**本机实测**，输出贴原文；无法实测处注明依据来源。
- 每页统一结构：目标 → 原理 → 接线/配置 → 代码 → 验证 → 常见坑 → 下一步。
- 速查表按“引脚/错误码/接线/API/移植”组织，所有平台口径统一、可互相跳转。

## 本地开发

```bash
npm install
npm run build        # 内容预处理 → 导航生成 → Hugo → 链接重写 → Pagefind 分片索引，产出 build/
npm run check:links  # 检查站内链接与静态资源引用
```

Hugo 可执行文件默认使用 PATH 中的 `hugo`（或通过 `HUGO_BIN` 指定），需要 Hugo v0.172.x。Pagefind 会按 24MB/4000 页自动分片索引。

## 目录结构

```text
docs/
├── software/            Python / C / C++ / Rust 主线、零基础教程与横向专题
├── hardware/
│   ├── esp/             ESP 系列导览
│   ├── esp-basics/      ESP32 零基础完整教程
│   ├── stm/             硬件 STM32 系列导览
│   ├── stm-basics/      STM32 零基础完整教程
│   ├── linux/           Linux 嵌入式深入
│   ├── linux-basics/    Linux 零基础完整教程
│   ├── boards/          开发板图鉴（36 块板卡）
│   └── ...              25 个硬件专题（电源、PCB、射频、电机、BMS 等）
├── course/              ESP32 完整教程 L0～L7
├── chips/               STM32 深讲 + 其他芯片
├── ai-coding/           AI 辅助开发（总览 + 提示词 + 工作流 + 排错 + 评审 + 评测 + 迁移）
└── reference/           多平台速查表
    ├── pinout/          每块开发板一页引脚映射（36 页）
    ├── error-codes/     多平台错误码
    ├── module-wiring/   多平台模块接线
    ├── api-map/         跨平台 API 对照
    ├── porting/         跨型号 / 跨平台移植
    ├── libraries/       多平台库与版本清单
    └── examples/        多平台官方示例入口

layouts/                 Hugo 模板
static/css/site.css      站点样式（字体：霞鹜文楷 / 霞鹜文楷 Mono，自托管于 static/fonts/）
static/js/site.js        主题、侧栏、KaTeX、Mermaid、搜索交互
scripts/                 构建与校验脚本
  build-site.mjs         prepare-content → build-nav → Hugo → rewrite-links → Pagefind
  build-nav.mjs          生成导航与侧边栏数据（scripts/sidebars.cjs 定义侧栏结构）
  check-links.mjs        站内链接与静态资源检查
```

## 字体

全站正文与标题使用 **霞鹜文楷（LXGW WenKai）**，代码使用 **霞鹜文楷 Mono（LXGW WenKai Mono）**；字体文件已自托管在 `static/fonts/lxgw-wenkai/`，许可证见同目录 `OFL.txt`。字体按 unicode-range 分片，不依赖外部 CDN。

## 部署

线上服务器 `/opt/study-wiki/` 的目录约定：

```text
workspace/   站点源码（Hugo + Node 构建脚本），内容后台读写这里
www/         构建产物，nginx 指向这里
publish.sh   发布脚本：替换 www + 预压缩 + reload nginx
admin/       内容后台服务（零依赖 Node）
```

构建并发布：

```bash
cd /opt/study-wiki/workspace
npm run build
sh /opt/study-wiki/publish.sh build
```

后台每次保存只接受 `docs/**/*.md|mdx`；改模板、样式、脚本或 `hugo.toml` 需要走本地/服务器源码构建。

### 回滚

```bash
ls -t /opt/study-wiki/backups/ | head
cp /opt/study-wiki/backups/<文件名>.bak /opt/study-wiki/workspace/docs/<原路径>
cd /opt/study-wiki/workspace && npm run build && sh /opt/study-wiki/publish.sh build
```

## 约定

- 每页 frontmatter 必须有 `title` / `description`（可选 `sidebar_position`）。
- 站内链接指向目录首页写 `../xxx/` 或 `../xxx/index.mdx`，不需要写旧 Docusaurus 的 `id:`。
- 提示块使用 `:::tip[标题]`、`:::warning[...]`、`:::danger[...]`、`:::info[...]` 等语法。
- 数学公式用 KaTeX：`$...$` / `$$...$$`；正文中的字面美元符号写成 `\$`。
- 一页建议不超过约 2000 行，超了就拆页。

## 许可

本仓库**全部内容**（教程文字、图片、脚本、站点代码）统一采用 [MIT License](./LICENSE)。
