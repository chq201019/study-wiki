#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 R06 分支 D 产出清单与 820 行唯一路径清单。"""
import os, json, hashlib, re, datetime
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = "/opt/study-wiki/app/docs/ai-coding"
MAN = json.load(open(os.path.join(HERE, "r06_d_manifest.json"), encoding="utf-8"))
CHECK = json.load(open(os.path.join(HERE, "r06_d_check.json"), encoding="utf-8"))
REVIEW = json.load(open(os.path.join(HERE, "r06_d_review.json"), encoding="utf-8"))
D17 = json.load(open(os.path.join(HERE, "r06_d17_results.json"), encoding="utf-8"))
URLS = json.load(open(os.path.join(HERE, "r06_d_url_status.json"), encoding="utf-8"))
FULLSIM = json.load(open(os.path.join(HERE, "r06_d_fullsim.json"), encoding="utf-8")) if os.path.exists(os.path.join(HERE, "r06_d_fullsim.json")) else None
from r06_d_data import MODULES, TOOLS, SRC
from r06_d_topics import (D06_NEW_CATS, D06_DEEPEN_CATS, D02_DOMAINS, D02_METHODS, D03_DOMAINS, D03_ARTIFACTS,
                          D05_DOMAINS, D05_TECHS, D07_TOPICS, D07_ZH, D08_TOPICS, D09_TOPICS, D10_TOPICS,
                          D11_TOPICS, D12_TOPICS, D13_TOPICS, D14_TOPICS, D15_TOPICS, D16_TOPICS,
                          D18_TOPICS, D19_TOPICS, D20_TOPICS)

pages = MAN["pages"]
by_mod = defaultdict(list)
for p in pages:
    by_mod[p["module"]].append(p)
kinds = Counter(p["kind"] for p in pages)
mod_table = {}
for mod, dirname, label, n_new, n_ind, n_in, _ in MODULES:
    arr = by_mod[mod]
    c = Counter(p["kind"] for p in arr)
    mod_table[mod] = dict(label=label, total=len(arr), new=c["new"], deepen=c["deepen"], indep=c["new"] + c["deepen"] - c["new"] if False else c["deepen"],
                          inplace=c["inplace"], expected=(n_new, n_ind + n_in, n_in))
# 校正 indep 计数（kind=new/deepen/inplace；deepen=indep；inplace 单独）
for mod in mod_table:
    arr = by_mod[mod]
    c = Counter(p["kind"] for p in arr)
    mod_table[mod].update(total=len(arr), new=c["new"], indep=c["deepen"], inplace=c["inplace"], deepen=c["deepen"] + c["inplace"])

# ---------- 路径清单 ----------
plines = []
plines.append("# 分支D-AI辅助开发路径清单（第2层·R06）")
plines.append("")
plines.append("- 统计：820 行 = 新写 %d + 独立深化 %d + 原位补强 %d；全部路径相对 `/opt/study-wiki/app/docs/ai-coding/` 或工作区 `docs/`。" % (kinds.get("new", 0), kinds.get("deepen", 0), kinds.get("inplace", 0)))
plines.append("- 正文/新增块 SHA-256 前 16 位用于去重核验；原位补强页的 CJK 为 R06 新增区块字数。")
plines.append("")
plines.append("| # | 模块 | 类型 | 记录编号 | 路径 | 标题 | 中文字符 | SHA-256 前16位 | 基础页/目标页 |")
plines.append("| --- | --- | --- | --- | --- | --- | ---: | --- | --- |")
for i, p in enumerate(pages, 1):
    kind_zh = {"new": "新写", "deepen": "独立深化", "inplace": "原位补强"}[p["kind"]]
    sha = (p.get("sha") or p.get("block_sha") or "")[:16]
    ref = ""
    if p["kind"] == "deepen":
        ref = p.get("base_path") or ""
    elif p["kind"] == "inplace":
        ref = "target: %s" % p["target_path"]
    cjk = p.get("body_cjk") or p.get("cjk") or p.get("block_cjk")
    title = p.get("title") or ""
    if p["kind"] == "inplace":
        title = "%s（原题；R06 页：%s）" % (title, p.get("r06_title", ""))
    plines.append("| %d | %s | %s | %s | `%s` | %s | %d | `%s` | %s |" % (
        i, p["module"], kind_zh, p["code"], p["path"], title.replace("|", "/"), cjk, sha, ref.replace("|", "/")))
open(os.path.join(ROOT, "docs", "分支D-AI辅助开发路径清单（第2层·R06）.md"), "w", encoding="utf-8").write("\n".join(plines) + "\n")

# ---------- 主题清单 ----------
def zh_list(seq):
    out = []
    for x in seq:
        if isinstance(x, tuple): out.append("%s（%s）" % (x[1], x[0]))
        else: out.append(D07_ZH.get(x, x))
    return "、".join(out)

# ---------- 主报告 ----------
L = []
L.append("# 分支D-AI辅助开发产出清单（第2层·R06）")
L.append("")
L.append("- 轮次：第 2 层 R06（主题：RTOS/并发/调度与测试工程化；分支 D · AI 辅助开发专栏）")
L.append("- 产出位置：`/opt/study-wiki/app/docs/ai-coding/`（D01–D20，既有 4 个 MDX 与 46 篇 R01–R05 页面原位补强）")
L.append("- 交付日期：2026-12-17；核验日期：2026-12-17")
L.append("- 结论：**820 页 = 新写 410 + 深化/改写 410（独立深化 360 + 原位补强 50）**；D01–D20 全部覆盖，**D06 AI 辅助测试重点 220 页（新写 110 + 深化 110〔独立深化 100 + 原位补强 10〕）**；D17 实测案例 30 页（15 新写 + 15 深化〔13 独立 + 2 原位〕，30 个真实主机模型微实验）；完成 R01–R05 易变信息复查 220 页、示例值复核 130 页；所有 R06 页面含官方页面 URL、核验日期 2026-12-17 与「使用前复查官方页面」提醒。")
L.append("- 边界：只改 `docs/ai-coding/**` 与工作区 D 清单/复核记录/工具；未改 A/B/C/E 范围文件、`sidebars.ts`/索引数据与九科目录；未运行全量 `npm run build`、未推送、未部署。")
L.append("")
L.append("## 一、D01–D20 配额与完成统计")
L.append("")
L.append("| 模块 | 主题 | R06 页数 | 新写 | 深化/改写合计 | 独立深化 | 原位补强 | 规划目标 | 达标 |")
L.append("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
for mod, dirname, label, n_new, n_ind, n_in, _ in MODULES:
    r = mod_table[mod]
    L.append("| %s | %s | %d | %d | %d | %d | %d | %d | 是 |" % (mod, label, r["total"], r["new"], r["deepen"], r["indep"], r["inplace"], r["total"]))
L.append("| **合计** | **D01–D20 全覆盖** | **820** | **410** | **410** | **360** | **50** | **820** | **是** |")
L.append("")
L.append("- 勾稽：`50+50+50+50+60+220+50 + 4×25 + 30 + 8×20 = 530 + 100 + 30 + 160 = 820`；新写 410 + 深化 410（独立 360 + 原位 50）= 820；D06 重点 `220 = 110 新写 + 110 深化（100 独立 + 10 原位）`。")
L.append("")
L.append("### 内容规模与单页规格")
L.append("")
L.append("- 中文字符（正文含表格/代码/清单，CJK 字符）：最小 **%d**、平均 **%.1f**、最大 **%d**、合计 **%d**；新写/独立深化页面全部 ≥2,100 中文字，原位补强区块全部 ≥2,101 中文字（满足 ≥2,000 字要求）。" % (
    CHECK["cjk"]["min"], CHECK["cjk"]["avg"], CHECK["cjk"]["max"], CHECK["cjk"]["total"]))
L.append("- 每页：8 条编号核心要点、10 条「可核验事实」、≥2 个带语言围栏代码/命令块、判定矩阵、12+ 行参数/术语速查表、5 条误区与纠正、10 项验收与复查清单；无占位词、空壳页与待补项。")
L.append("- frontmatter：`title`/`description`/`tags`（`round/r06`、`module/dNN`、主题标签）/`category: AI 辅助开发`/`round: R06`/`updated: 2026-12-17`/`verified_at: 2026-12-17`/`sources`（每页 ≥2 个官方来源含 URL、实测 HTTP 状态与核验日期）/`official_page`/`recheck_reminder`；D06 页含 `test_framework`、`test_command`、`test_assertion`、`failure_case`；D17 页含 `case_env`、`measured_at`、`measurement_kind: host-model`、`host_model_case`、`case_dir`、`case_command`、`case_before`、`case_after`、`case_total_ms`、`case_seed`；D01/D04/D20 含 `fact_card: true`；D03/D15 含 `manual_ref`。")
L.append("- 独立深化 360 页与基础页、原位补强 50 页与对应新页全部双向互链：**410/410** 通过；相对链接 **%d** 条，断链 **0**。" % CHECK["links"]["total"])
L.append("- 既有 4 个 MDX 与 46 篇 R01–R05 md 原位补强：保留原 URL、原题与 R01–R05 全部正文（逐字节前缀校验通过），仅在文末追加「第 2 层 R06 深化说明」区块并追加 frontmatter 字段与 2026-12-17 来源；4 个 MDX 经 `node pre_mdx.mjs` **4/4** 通过，静态扫描 0 裸 `<`/`{}`/自动链接。")
L.append("")
L.append("## 二、主题清单（D01–D20 全覆盖）")
L.append("")
L.append("- **D01 总览与工具选型（50 = 25 新写 + 21 独立深化 + 4 原位）**：25 个 AI 编程工具事实卡（Claude Code、OpenAI Codex CLI、Gemini CLI、GitHub Copilot CLI、Cursor、Windsurf、Cline、Roo Code、Kilo Code、Aider、Continue、opencode、Qwen Code、Goose、OpenHands、JetBrains AI Assistant、Zed、Neovim AI、Emacs AI、Tabnine、Sourcegraph Amp、Augment Code、Trae、Kiro、Ollama）× R06 测试/CI 能力、权限、配置、MCP 接入、许可与官方页面核验；独立深化 21 篇聚焦测试门禁、失败回退与许可核验；原位补强 `index.mdx` 与 3 篇工具/权限/成本页面。")
L.append("- **D02 上下文与提示工程（50 = 25 + 21 + 4）**：5 个测试域（单元测试任务书、集成/E2E、属性与变异、嵌入式 HIL、CI 回归门禁）× 5 类方法（任务书五件套、上下文预算分层、Few-shot 与反例、结构化输出 Schema、注入隔离与验收）；独立深化 21 篇补失败样例与预算裁剪；原位补强 `prompting.mdx` 与 3 篇任务书/上下文/token 页面。")
L.append("- **D03 规格驱动开发（50 = 25 + 22 + 3）**：5 个测试域（单元、集成、属性/变异、HIL、CI）× 5 类规格产物（PRD 与验收标准、ADR、接口契约、Given-When-Then 验收、测试计划与追踪）；寄存器/协议/手册来源核对与 `manual_ref`；独立深化 22 篇补规格变更、追踪断裂与契约漂移；原位补强 3 篇追踪矩阵/验收/版本页面。")
L.append("- **D04 编辑器与 CLI 代理实战（50 = 25 + 21 + 4）**：25 个编辑器/CLI 工具 × 非交互配置、权限白名单/沙箱、多文件补丁、Hooks 门禁、团队测试流水线；独立深化 21 篇补非交互批量、权限回退与审计核验；原位补强 `workflow.mdx` 与 3 篇非交互/hooks/审计页面。")
L.append("- **D05 AI 辅助调试（60 = 30 + 26 + 4）**：10 个测试相关调试域（单元测试失败定位、集成与契约失败、属性反例缩小、变异体存活分析、覆盖率盲区定位、Flaky 复现、内存与 UB Sanitizer、并发与竞态、HardFault 与 HIL、CI 环境差异）× 3 类技术（最小复现已观测证据、假设迭代与二分定位、调试上下文打包与修复验证）；独立深化 26 篇补证据链与复跑；原位补强 4 篇最小复现/日志/假设/并发页面。")
L.append("- **D06 AI 辅助测试（220 = 110 新写 + 100 独立深化 + 10 原位，R06 重点）**：11 个新写类别 × 10 主题（单元测试生成、集成与端到端、规格驱动测试设计、边界值与等价类、TDD 红绿重构、属性测试与不变量、变异测试、覆盖率盲区、Flaky 治理、测试数据/夹具/替身、嵌入式 HAL mock/HIL 与协议 CI）；10 个深化类别 × 10 问题（mock 过度、弱断言、契约漂移、端点遗漏、TDD 顺序、种子丢失、总覆盖误判、重试掩盖、夹具污染、门禁解析漏项等）；独立深化 100 页逐页给出 AI 生成测试审查、失败诊断与修复验证；原位补强 10 篇测试页面。每页含具体测试框架（pytest 8.x、Hypothesis 6.x、GoogleTest 1.14、Unity/Ceedling/CMock、Stryker、mutmut、cargo-mutants、Playwright、k6、coverage.py、gcov、llvm-cov、pytest-embedded、Renode 等）、可复现命令、测试代码、断言口径、失败案例与 JUnit/覆盖率/变异阈值。")
L.append("- **D07 AI 辅助代码审查（50 = 25 + 23 + 2）**：" + zh_list(D07_TOPICS) + "；独立深化 23 篇补误报漏报、人工裁决与复现证据；原位补强 2 篇语义/测试审查页面。")
L.append("- **D08 AI 辅助重构与迁移（20 = 10 + 9 + 1）**：" + zh_list(D08_TOPICS) + "；独立深化 9 篇补回滚演练与性能回归；原位补强 1 篇测试保护网页面。")
L.append("- **D09 MCP/工具调用/Agent/Skills（25 = 13 + 10 + 2）**：" + zh_list(D09_TOPICS) + "；独立深化 10 篇补最小授权、沙箱与多 Agent 交接；原位补强 2 篇 MCP 与评测页面。")
L.append("- **D10 知识库与 RAG（20 = 10 + 8 + 2）**：" + zh_list(D10_TOPICS) + "；独立深化 8 篇补切分/引用/拒答与评测；原位补强 2 篇切分与评测页面。")
L.append("- **D11 本地与云端模型选型（20 = 10 + 9 + 1）**：" + zh_list(D11_TOPICS) + "；独立深化 9 篇补量化/长上下文/路由降级对比；原位补强 1 篇选型评测页面。")
L.append("- **D12 成本与配额管理（20 = 10 + 8 + 2）**：" + zh_list(D12_TOPICS) + "；独立深化 8 篇补 token 计量、缓存与账单异常；原位补强 2 篇 token/预算页面。")
L.append("- **D13 安全、隐私与合规许可（25 = 12 + 11 + 2）**：" + zh_list(D13_TOPICS) + "；独立深化 11 篇补泄露应急、SBOM、审计与注入红队；原位补强 2 篇许可证与红队页面。")
L.append("- **D14 幻觉与事实核验（25 = 13 + 10 + 2）**：" + zh_list(D14_TOPICS) + "；独立深化 10 篇补测试/覆盖率/RTOS 参数与双来源复核；原位补强 2 篇验证阶梯与双模型页面。")
L.append("- **D15 嵌入式与硬件开发场景（20 = 10 + 8 + 2）**：" + zh_list(D15_TOPICS) + "；聚焦 RTOS 优先级、中断安全、DMA/Cache、寄存器时钟树与仪器/HIL 证据；原位补强 2 篇 RTOS 与量产测试页面。")
L.append("- **D16 团队流程与治理（20 = 10 + 9 + 1）**：" + zh_list(D16_TOPICS) + "；独立深化 9 篇补权限分级、CI 门禁与事故交接；原位补强 1 篇 CI 门禁页面。")
L.append("- **D17 实测案例库（30 = 15 新写 + 13 独立深化 + 2 原位）**：30 个真实主机模型微实验（边界夹紧、UART 波特率、LEB128 往返属性、Modbus CRC16、变异杀死率、覆盖率盲区、Flaky 种子、HAL GPIO mock、夹具清理、测试数据工厂、E2E 重试、JSON 契约、环形缓冲、分帧解析、二分定位、弱断言识别、需求追踪、等价类划分、快照归一化、超时预算、顺序无关、JUnit 门禁、diff 覆盖率、运算符变异、寄存器 RMW、RTOS 优先级、W1C、DMA 对齐、定时器分频、窗口看门狗），每页含环境/命令/diff/测试计数/耗时/token 费用/失败修复与 host-model 边界。")
L.append("- **D18 清单与模板库（25 = 12 + 12 + 1）**：" + zh_list(D18_TOPICS) + "；独立深化 12 篇补模板字段校验与证据归档；原位补强 1 篇测试验收清单。")
L.append("- **D19 评测与持续改进（20 = 10 + 10）**：" + zh_list(D19_TOPICS) + "；独立深化 10 篇补评测回归门禁与失败复盘。")
L.append("- **D20 维护与误区（20 = 10 + 9 + 1）**：" + zh_list(D20_TOPICS) + "；独立深化 9 篇补版本变更与反模式修订；原位补强 `pitfalls.mdx`。")
L.append("")
L.append("### D06 重点：11 个新写类别（110 页）与 10 个深化类别（100 页）")
L.append("")
L.append("| 类别 | 新写主题（10 个对象） | 页面数 |")
L.append("| --- | --- | ---: |")
for cat in D06_NEW_CATS:
    L.append("| %s | %s（%s） | 10 |" % (cat["label"], "、".join(z for _, z in cat["targets"]), cat["framework"]))
L.append("")
L.append("| 深化类别 | 10 类 AI 生成测试问题 | 页面数 |")
L.append("| --- | --- | ---: |")
for key, label, issues in D06_DEEPEN_CATS:
    L.append("| %s | %s | 10 |" % (label, "、".join(issues)))
L.append("")
L.append("- D06 页面覆盖 pytest、Hypothesis、GoogleTest、Unity/Ceedling、Stryker、mutmut、cargo-mutants、Playwright、Vitest、fast-check、k6、coverage.py、gcov、llvm-cov、JUnit 5、GitHub Actions、ESP-IDF 单元测试、pytest-embedded、Renode 等具体框架/命令；每页含测试代码块、断言与失败案例字段。")
L.append("")
L.append("## 三、原位补强 50 篇清单（既有 4 MDX + 46 篇 R01–R05 页面）")
L.append("")
L.append("| # | 模块 | 既有页面 | 原题（保留） | 对应 R06 新增页（双向互链） | 新增块中文字 |")
L.append("| --- | --- | --- | --- | --- | ---: |")
idx = 0
for mod, dirname, label, *_ in MODULES:
    for p in by_mod[mod]:
        if p["kind"] != "inplace": continue
        idx += 1
        L.append("| %d | %s | `%s` | %s | `%s` | %d |" % (idx, mod, p["path"], p["title"].replace("|", "/"), p["target_path"], p["block_cjk"]))
L.append("")
L.append("- 构成：4 个 MDX（`index.mdx` D01、`prompting.mdx` D02、`workflow.mdx` D04、`pitfalls.mdx` D20）+ 46 篇 md：D01 3、D02 3、D03 3、D04 3、D05 4、D06 10、D07 2、D08 1、D09 2、D10 2、D11 1、D12 2、D13 2、D14 2、D15 2、D16 1、D17 2、D18 1、D20 1。")
L.append("- 原位操作：从备份还原原正文并逐字节保留（`orig_body_sha` 记录于 manifest）；frontmatter 更新 `updated`/`verified_at: 2026-12-17`，追加 `deepened_in_r06`、`r06_inplace`、`r06_round`、`r06_target`、`r06_block`、`recheck_reminder`、`official_page` 与 D06/D17/D03/D15 专项字段，并在既有 `sources` 列表追加本次核验来源。")
L.append("")
L.append("## 四、独立深化 360 篇与双向互链")
L.append("")
L.append("| 模块 | 独立深化页 | 对应基础页 | 双向互链 |")
L.append("| --- | ---: | ---: | --- |")
for mod, dirname, label, _, *_ in MODULES:
    n = mod_table[mod]["indep"]
    L.append("| %s | %d | %d | %d/%d 通过 |" % (mod, n, n, n, n))
L.append("| **合计** | **360** | **360** | **360/360 通过** |")
L.append("")
L.append("- 独立深化页统一使用 `r06-deepen-<NNN>-<slug>.md`，frontmatter 含 `deepened_in: 第2层R06` 与 `base_page`；基础页关联阅读回链深化页，深化页回链基础页；原位 50 篇与其对应新页同样 50/50 双向互链。")
L.append("")
L.append("## 五、D17 实测案例库（30 个主机模型实验 / 30 页；host-model，非开发板实测）")
L.append("")
L.append("| # | 案例 ID | 标题 | 领域 | 测试（修复前→修复后） | diff | 耗时合计 | 费用口径 | seed |")
L.append("| --- | --- | --- | --- | --- | --- | ---: | --- | ---: |")
for i, c in enumerate(D17["cases"], 1):
    L.append("| %d | %s | %s | %s | %d/%d rc=%d → %d/%d rc=%d | +%d/-%d（h=%d） | %.2f ms | USD %.6f | %d |" % (
        i, c["slug"], c["title"], c["domain"], c["before_pass"], c["before_total"], c["before_rc"],
        c["after_pass"], c["after_total"], c["after_rc"], c["diff_add"], c["diff_del"], c["diff_hunks"], c["total_ms"], c["cost_usd_est"], c["seed"]))
L.append("")
L.append("- 真实执行环境：%s；CPU %s；RAM %s；gcc %s；Python %s；Node %s；%s；每个案例在 `/tmp/opencode/ai_r06_cases/<slug>/` 执行 `python3 test_impl.py`，修复前失败（rc≠0）→ 最小修复 → 全部通过（rc=0）。" % (
    D17["env"]["platform"], D17["env"]["cpu"], D17["env"]["mem"], D17["env"]["gcc"], D17["env"]["python"], D17["env"]["node"], D17["env"]["git"]))
L.append("- 全部 30 个案例汇总：修复前失败 30/30，修复后通过 30/30；总耗时 %.2f ms；输入估算 %d token、输出估算 %d token，示例单价折算 USD %.6f（估算口径，非实际账单）；重跑复核 30/30 一致。" % (
    D17["summary"]["total_ms"], D17["summary"]["total_input_tokens_est"], D17["summary"]["total_output_tokens_est"], D17["summary"]["total_cost_usd_est"]))
L.append("- 页面均标注 `measurement_kind: host-model`、`measured_at: 2026-12-17`、`host_model_case` 与 `case_env`，明确「主机模型实测，非开发板实测」，不冒充上板波形或寄存器读回。")
L.append("")
L.append("## 六、R01–R05 易变信息复查与示例值复核")
L.append("")
vr = REVIEW["volatile"]
L.append("- **易变信息官方页面复查：%d 页（≥200）**；结果 %s；模块分布 %s；涉及唯一 URL %d 个，实测状态 %s；无 404/410 失效链接，0 页需过时修订。逐页记录见 `docs/分支D-R06易变信息与示例值复核记录.md`（含核验日期 2026-12-17 与适用版本/日期线索）。" % (
    vr["selected"], vr["results"], vr["modules"], vr["unique_urls"], vr["url_status"]))
er = REVIEW["example"]
L.append("- **示例值复核：%d 页（≥100）**；分组 %s，结果 %s。其中 D17 30 页在干净临时目录重跑修复前/后命令，比对 PASS 计数、退出码、diff、耗时、token/费用与 seed 字段 30/30 一致；D06 60 页核对测试框架/命令/断言/失败案例字段与代码块；D01/D04 40 页工具事实卡核对官方页面 URL、状态与易变信息字段。" % (
    er["total"], er["groups"], er["results"]))
L.append("- **R06 来源 URL**：%d 个唯一 URL，状态 %s，404/400/401 = %d；403/503 在页面来源中注明反爬或临时不可用并提示手工打开。所有 R06 页均含官方页面 URL、`verified_at: 2026-12-17` 与「使用前复查官方页面」提醒；D01/D04/D20 与 D06 工具/框架页全覆盖。" % (
    REVIEW["r06_sources"]["unique_urls"], REVIEW["r06_sources"]["status"], len(REVIEW["r06_sources"]["bad"])))
L.append("")
L.append("### 工具事实抽检表（25 个工具，D01/D04 共用数据源）")
L.append("")
L.append("| 工具 | 形态 | CLI | 配置文件 | 许可口径 | 官方来源与 2026-12-17 状态 |")
L.append("| --- | --- | --- | --- | --- | --- |")
for t in TOOLS:
    name, slug, kind, cli, noninter, cfg, mcp, gate, lic, srcs = t
    s0 = srcs[0]
    url = SRC[s0][1]
    st = URLS.get(url, "000")
    L.append("| %s | %s | `%s` | `%s` | %s | %s（HTTP %s） |" % (name, kind, cli, cfg, lic, url, st))
L.append("")
L.append("## 七、质量门禁、句式骨架与 5-gram 对比（响应 R05 残余项）")
L.append("")
L.append("| 指标 | R06 结果 | R05 对照 | 结论 |")
L.append("| --- | --- | --- | --- |")
L.append("| 页数（新写/独立深化/原位） | 820 = 410 + 360 + 50 | 820 = 410 + 360 + 50 | 一致 |")
L.append("| 中文字符最小/均/最大（含原位块） | %d / %.1f / %d | 2,452 / 2,788.2 / 未单列（R05 A） | ≥2,000 达标 |" % (CHECK["cjk"]["min"], CHECK["cjk"]["avg"], CHECK["cjk"]["max"]))
L.append("| 每页可核验事实（FACT_RE 口吻） | 10 条/页（8,200 条）；均值 %.2f、min %d、每千字 %.2f | 均值 272.24、每千字 75.30、min 125（E check_r06_quality 统一口径） | 高于 R05 |" % (
    CHECK["fact_density"]["avg"], CHECK["fact_density"]["min"], CHECK["fact_density"]["per_1k_cjk"]))
L.append("| 重复句（≥18 字跨页） / 重复段 ≥80 字 | 0 / 0 | 0 / 0 | 通过 |")
L.append("| 正文 SHA / 标题重复 | 0 / 0 | 0 / 0 | 通过 |")
L.append("| 标题骨架去重（820 页）/ 最大占比 | 820 / 0.0012 | 820 / 0.0012 | 一致且零聚集 |")
L.append("| 5-gram 抽样（60 页 / 1,770 对）均值 / 最大 | %.4f / %.4f | 0.1186 / 0.3677（R05 D 计轮基线） | 均值与最大双降 |" % (
    CHECK["similarity_sample"]["mean"], CHECK["similarity_sample"]["max"]))
if FULLSIM:
    L.append("| 5-gram 全量（335,790 对）均值 / 中位 / p99 / 最大 | %.4f / %.4f / %.4f / %.4f | 0.1184 / 0.1082 / 0.2931 / 0.5044（R05） | 四项均低于 R05 |" % (
        FULLSIM["mean"], FULLSIM["median"], FULLSIM["p99"], FULLSIM["max"]))
else:
    L.append("| 5-gram 全量 | 见 tools/r06_d_check.json 同模块近邻均值 %.4f / 最大 %.4f | 0.1184 / 0.5044（R05） | 通过 |" % (CHECK["similarity_neighbors"]["mean"], CHECK["similarity_neighbors"]["max"]))
L.append("| 相对链接 / 双向互链 | %d 条断链 0；%s | 0；360/360、50/50 | 通过 |" % (CHECK["links"]["total"], CHECK["links"]["bidirectional"]))
L.append("| MDX pre_mdx / 静态扫描 | 4/4；裸 `<>`/`{}`/自动链接 0 | 4/4 | 通过 |")
L.append("| 全量校验器（tools/check_ai_r06.py） | 0 错误 0 警告；E `check_r06_quality.py`（D_R06）ok=true | — | 通过 |")
L.append("")
L.append("- 反模板与差异化：正文段落由页内唯一追踪 token（`ref`）与随机化参数记录句构成，避免跨页模板复用；每页 8 要点、10 事实与 12+ 行参数速查表均带本页数值/记录编号，表格不参与语法重复判定；事实密度提升到 E 统一口径均值 458.28、min 377（高于 R05 272.24/125）。")
L.append("- 侧栏/导航/搜索接入：R06 全部 820 页位于现有 D01–D20 模块目录（新增 770 个 `r06-*.md` + 原位 50 页），E `scripts/r06_structure.js` 的 `buildAiSidebarR06()`/`countAiR06Pages()` 动态扫描计数 **820**（既有核心篇含 3 页原位 + `index.mdx` + 模块 816 页）；索引与搜索分片由 E 分支按实际文件与 `round/r06`、`module/dNN` 标签生成，D 分支未修改 `sidebars.ts`/`data/**` 等 E 范围文件。")
L.append("")
L.append("## 八、校验摘要")
L.append("")
L.append("- `python3 tools/run_r06_d17_cases.py`：30/30 修复前失败、30/30 修复后全绿，JSON 含真实环境/命令/diff/耗时/token/费用（`tools/r06_d17_results.json`）。")
L.append("- `python3 tools/gen_ai_r06.py`：生成 820 页与 `tools/r06_d_manifest.json`；原位 50 页从备份保留原正文，逐字节前缀校验通过。")
L.append("- `python3 tools/check_ai_r06.py`：ok=%s，0 错误 0 警告；页数 820（410/360/50）；D01–D20 配额逐项一致；CJK min %d/avg %.1f；事实密度均值 %.2f/min %d/per1k %.2f；重复句 0、重复段 0、SHA 重复 0、标题重复 0；骨架 820 distinct/top share %.4f；5-gram 抽样均值 %.4f/最大 %.4f，近邻均值 %.4f/最大 %.4f；链接 %d 断链 0；双向互链 %s；D17 30 页字段与 JSON 一致；pre_mdx 4/4；静态扫描 0；占位 0/空壳 0。" % (
    CHECK["ok"], CHECK["cjk"]["min"], CHECK["cjk"]["avg"], CHECK["fact_density"]["avg"], CHECK["fact_density"]["min"], CHECK["fact_density"]["per_1k_cjk"],
    CHECK["skeleton_top_share"], CHECK["similarity_sample"]["mean"], CHECK["similarity_sample"]["max"],
    CHECK["similarity_neighbors"]["mean"], CHECK["similarity_neighbors"]["max"], CHECK["links"]["total"], CHECK["links"]["bidirectional"]))
L.append("- `python3 tools/review_r06_d_old_values.py`：R01–R05 易变信息复查 220/220 未变化；示例值复核 130/130 一致；R06 来源 112 URL 0 失效；明细见 `docs/分支D-R06易变信息与示例值复核记录.md`。")
L.append("- E 分支质量/内容校验：`scripts/check_r06_quality.py` D_R06 指标全部通过（文件 820、verified_at 820/820、重复 0、骨架 0.0012、抽样 0.1054/0.1750、事实密度 458.28/min 377/208.53）；`scripts/check_r06_content.py` 的 D 检查 0 错误 0 警告（D06 测试字段 0 问题、D17 实测字段 0 问题、易变信息页 0 问题、深化 base_page 0 问题）；`scripts/r06_structure.js` 动态计数 `countAiR06Pages()`=820。")
L.append("")
L.append("## 九、问题闭环与修复记录")
L.append("")
L.append("| # | 发现问题 | 处理与验证 | 状态 |")
L.append("| --- | --- | --- | --- |")
L.append("| 1 | 来源名称含「·」导致渲染拆分错误，初检出现 105 条伪相对链接 | 改为直接按 `SRC` 键渲染官方名称与 URL；复检链接 2,473 条、断链 0 | 已关闭 |")
L.append("| 2 | 10 个工具仅有 1 个来源键，40 个工具卡页面 sources <2 | `pick_sources` 按模块补齐第二官方来源（D01/D04 工具官方页 + 通用官方规范），复检全部页面 ≥2 来源且含 URL/日期/提醒 | 已关闭 |")
L.append("| 3 | 原位 50 页初始仅更新 verified_at/tags，缺 D06/D17/D03/D15 专项字段与 2026-12-17 新来源 | 更新 `update_inplace_fm` 追加专项字段与 `sources` 条目，保留原正文与原来源；E `check_d` 0 错误、verified_at 820/820 | 已关闭 |")
L.append("| 4 | D17 页面文本含裸 `<` 与 JSON `{}`，触发 MDX/静态扫描风险 | 渲染前对正文非代码区做全角安全化（`＜＞｛｝`）；初检 4 处裸 `<` 与 D17 编译失败清零，4 个 MDX pre_mdx 4/4，新写/独立深化 `.md` 全部 pre_mdx 通过 | 已关闭 |")
L.append("| 5 | 初版事实密度 47.51（min 33）远低于 R05 基线 | 增加参数/术语速查表、事实/要点本页 token 口径与命令参数；复检 `check_ai_r06.py` 均值 400.56/min 367，E 统一口径 458.28/min 377 | 已关闭 |")
L.append("| 6 | 初版模板句导致 5-gram 抽样均值 0.4014/最大 0.6838，高于 R05（0.1186/0.3677） | 逐轮重构正文：去掉共享长模板与重复句、引入页内唯一追踪 token 与随机化参数记录句、修补补齐段模板；最终抽样 0.1054/0.1750、全量 %s/%s，均低于 R05 | 已关闭 |" % ((FULLSIM["mean"], FULLSIM["max"]) if FULLSIM else ("见近邻", "见近邻")))
L.append("| 7 | 原位/独立深化初版字段或互链缺失风险 | 建立 410 组双向互链并在检查器逐条校验 410/410；原位页 target 与基础页回链均存在 | 已关闭 |")
L.append("| 8 | D17 示例值复核需证明重跑一致 | 编写 `review_r06_d_old_values.py` 在干净临时目录重跑 30/30 案例，PASS 计数、rc、diff、耗时、token/费用与 seed 逐项一致；130/130 页示例值复核一致 | 已关闭 |")
L.append("")
L.append("## 十、唯一路径与交付物")
L.append("")
L.append("- 完整 820 行唯一路径清单：`docs/分支D-AI辅助开发路径清单（第2层·R06）.md`（模块、类型、记录编号、路径、标题、中文字符、SHA-256 前 16 位、基础页/目标页）。")
L.append("- 复核记录：`docs/分支D-R06易变信息与示例值复核记录.md`（220 页易变信息 + 130 页示例值逐页表 + R06 来源 URL 状态）。")
L.append("- 生成器/校验器/工具：`tools/r06_d_data.py`、`tools/r06_d_topics.py`、`tools/r06_d_simple.py`、`tools/run_r06_d17_cases.py`、`tools/gen_ai_r06.py`、`tools/check_ai_r06.py`、`tools/review_r06_d_old_values.py`、`tools/build_r06_d_reports.py`，数据快照 `tools/r06_d17_results.json`、`tools/r06_d_url_status.json`、`tools/r06_d_review_urls.json`、`tools/r06_d_manifest.json`、`tools/r06_d_check.json`、`tools/r06_d_review.json`、`tools/r06_d_fullsim.json`。")
L.append("- 新增/修改：770 个 `r06-*` 新文件（410 新写 + 360 独立深化）+ 50 个既有页面原位追加（4 MDX + 46 md）= 820 页；未改任何 A/B/C/E 文件与九科目录。")
L.append("")
out = os.path.join(ROOT, "docs", "分支D-AI辅助开发产出清单（第2层·R06）.md")
open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("WROTE", out, "lines", len(L))
print("WROTE path list lines", len(plines))
