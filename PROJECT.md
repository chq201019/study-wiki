# 项目说明 · chennet 的学习站

> 一句话：**软件 + 硬件双主线的中文教程与多平台速查站**，Hugo 构建，源码以 GitHub `chq201019/study-wiki` 的 `main` 为准。

## 一、当前内容结构

| 板块 | 路径 | 说明 |
| --- | --- | --- |
| 软件编程 | `docs/software/` | Python / C / C++ / Rust 四条主线 + 三套零基础教程 + 算法、系统网络（含 RTOS 内存与崩溃调试）、测试、安全（含 SBOM/CVE 管理）、边缘 AI、嵌入式 Rust/DSP/架构、Matter/Thread、BLE Mesh、模块实战 |
| 硬件开发 | `docs/hardware/` | ESP / STM / Linux 三条主线（含三套零基础教程与设备树实战）、25 个硬件专题（含 CAN-FD、EtherCAT、BLE GATT 吞吐）、开发板图鉴（36 块板卡） |
| 完整教程 | `docs/course/` | ESP32-S3 L0～L7 串行课程 + 5 个毕业项目 |
| 其他芯片 | `docs/chips/` | STM32 深讲（29 篇）+ 其他主流芯片地图（经典 MCU、国产与特色芯片） |
| AI 辅助开发 | `docs/ai-coding/` | 终端 agent 上手指南、任务书模板与常用提示词、开发流程与实战示例、验收清单与排错、只读评审、质量评测与批量迁移 |
| 多平台速查表 | `docs/reference/` | 引脚映射（36 块开发板每块一页）、错误码、模块接线、跨平台 API、跨平台移植、库与版本、示例库 |

## 二、本轮整理完成的事项

- 从 GitHub 最新 `main`（`9e7240f1`，Hugo 迁移版）出发整理，不再基于旧九科仓库。
- **删除快速上手**：删除 `docs/quickstart/` 全部 4,543 篇，同步清理首页卡片/链接、导航/页脚/侧栏、README/PROJECT 与正文中所有 quickstart 链接和「快速上手」引用。
- **删除九科与旧速查表**：删除 `docs/subjects/`、`docs/cheatsheets/`（九科、跨科专题、模板化平台速查表）。
- **大幅精简轮次生成内容**：删除所有 `r01-…` / `r08-…` / `*-deepen` 轮次目录、AI 辅助开发 `d01–d20` 生成模块目录；保留 Rust 教程 24 章 + 5 专题；清理 656 篇正文后被追加的「知识点 / 交叉链接 / 延伸阅读」生成块及 3 篇 AI 长文生成尾部。
- **清理批注/注释**：清除全部 `<!-- -->` / `<!-- D20-... -->` 注释标记与 `_交接文档.md`。
- **修复 Mermaid 报错**：修正 `docs/course/l6-system/llm-voice.mdx` 与 `docs/reference/error-codes.mdx` 中的非法 Mermaid 语法，并在 `static/js/site.js` 中先 parse 再 render、拦截错误 SVG，避免出现「Syntax error in text / mermaid version」与炸弹图标。
- **多平台速查表**：
  - `docs/reference/pinout/`：1 个总入口 + 36 块开发板独立引脚映射页（ESP32 家族 10、STM32 系列 8、MCU 与其他芯片 10、Linux 开发板 8）。
  - `error-codes` / `module-wiring` / `api-map` / `libraries` / `examples` / `porting` 均补齐多平台内容（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux）。
- **导航与首页**：重写 `scripts/sidebars.cjs` 与 `scripts/build-nav.mjs`，侧栏按实际目录生成；首页移除快速上手卡片并加入速查表卡片；桌面导航、移动抽屉、页脚、首页加入 GitHub 链接。
- **字体**：自托管霞鹜文楷与霞鹜文楷 Mono（`static/fonts/lxgw-wenkai/`，OFL 许可），在 `layouts/partials/head.html` 引入、`static/css/site.css` 设为全站正文字体与代码字体。
- **仓库清理**：移除旧 Docusaurus 配置/源码/国际化文件、旧 `_ops` 流水线记录与过时生成/校验脚本；保留 Hugo 构建脚本、`scripts/check-links.mjs` 与必要配置。

## 三、构建与部署

```bash
cd /opt/study-wiki/workspace
npm install
npm run check:links
npm run build
sh /opt/study-wiki/publish.sh build
```

- 线上源码：`/opt/study-wiki/workspace`
- 线上产物：`/opt/study-wiki/www`（nginx root）
- 构建耗时：内容精简后约 1 分钟（Hugo ~17s + Pagefind ~32s）。
- 构建失败不影响线上：`publish.sh` 只在成功后原子替换 `www`。

## 四、远端

- GitHub：<https://github.com/chq201019/study-wiki>（`main` 为准）
- 线上站点：<https://study.chennet.dpdns.org>
- 后台：<https://study.chennet.dpdns.org/admin/>
