---
title: "Gemini CLI 配置与规则文件实战：电量计均衡项目落地"
description: "围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电量计与电池均衡任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "bms-gauge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Gemini CLI 配置与规则文件实战：电量计均衡项目落地

「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」面向需要交付结果的读者：读完应能说清对象 Gemini CLI（终端编码代理 · Google）、关键参数版本：2026-12 当前稳定版；命令：gemini --version；gemini -p… 与如何证明结果正确。本页记录 D04-new-011：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：Gemini CLI 配置与规则文件…（D04-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D04-new-011 |
| 主题焦点 | 围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电量计与电池均衡任务 · 记录 D04-new-011 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；…；计费口径：开源 CLI 免费… · 记录 D04-new-011 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；上下文：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token… · 记录 D04-new-011 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-011 |
| 验收指标 | 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-011） · 记录 D04-new-011 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-011 |

## 可核验事实清单（D04-new-011）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress`（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md…（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 9：** 补充配置事实：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行；场景电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）

## 场景拆解与适用边界：Gemini CLI 配置与规则文件…（D04-new-011）

围绕「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…」。

记录 D04-new-011 的成本与权限边界：计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D04-new-011 的复核提示：把 Gemini CLI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-03-config-rule。

## 核心操作要点（D04-new-011）

1. **范围与完成定义。** 处理「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」时先把完成定义落成可执行条件：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Gemini CLI 的配置与规则文件实战与电量计与电池均衡项目落地，不顺手重构无关模块。记录 D04-new-011 的对象为 Gemini CLI（终端编码代理 · Google），范围为 Gemini CLI 的配置与规则文件实战与电量计与电池均衡项目落地。
2. **输入证据与上下文。** 把 Gemini CLI 文档的官方章节与本地命令输出放在同一证据目录，按 Gemini CLI（终端编码代理 · Google） 的版本过滤；与围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-03-config-rule，来源锚点 Gemini CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-011：参数版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」时先把围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-new-011：基线命令 gemini --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 Gemini CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-011…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D04-new-011）：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）。
6. **失败模式与纠偏。** 最常见失误是把 approval-mode 含 default/auto_edit/yolo/plan… 当成小问题跳过，结果在 Gemini CLI（终端编码代理 · Google） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）。反例记录（D04-new-011）：approval-mode 含 default/auto_edit/yolo/plan…；次级风险免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按……（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-011）：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google……；成本口径计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时…（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定版；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）。复查安排（D04-new-011）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）。

### 配置与规则文件实战实操示例：Gemini CLI（D04-new-011）

```bash
# 记录 D04-new-011｜工具：Gemini CLI｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与配置生效层级
gemini --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## 电量计与电池均衡 任务规则（D04-new-011）
- 先读规格与官方手册：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-011.log
# 官方来源：https://google-gemini.github.io/gemini-cli/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-011）

| 维度 | 「Gemini CLI 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Gemini CLI（终端编码代理 · Google） | 适用版本 2026-12 当前稳定版；记录 D04-new-011 |
| 权限与审批 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器… | 审批/配置/日志证据 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Gemini CLI 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：Gemini CLI 配置与规则文件…（D04-new-011）

| 检查维度 | 「Gemini CLI 配置与规则文件实战…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-011） |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-011） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-011） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D04-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-011 |

## 常见误区（D04-new-011）

1. **误区（D04-new-011）：** 在「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」中把「围绕 Gemini CLI 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-011）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-new-011）：** 处理「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」时忽略 approval-mode 含 default… 的触发条件，只按顺利路径测试（D04-new-011）；**纠正：** 为 D04-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-011）：** 撰写「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D04-new-011）；**纠正：** 回到 D04-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-011）：** 推进「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-011）；**纠正：** 对 D04-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-011）：** 交付「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-011）；**纠正：** 为 D04-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-011）

- [ ] 已写明「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」的范围、禁止项与完成定义（D04-new-011）
- [ ] 已核对 Gemini CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：gemini --version… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已为 approval-mode 含 default… 准备失败注入或反例检查（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）

## 关联页面（D04-new-011）

- 配套深化页：[r04-deepen-011-tool-03-config-rule-upgrade-behavior.md](r04-deepen-011-tool-03-config-rule-upgrade-behavior.md)
- 同模块关联：[r04-069-tool-14-hooks-gates.md](r04-069-tool-14-hooks-gates.md)（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）

## 来源与核验日期（D04-new-011）

以下来源用于「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」口径核对（记录 D04-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）（补充：见「Gemini CLI 配置与规则文件实战：电量计均衡项目落地」）

---

**上一篇**：[OpenAI Codex CLI 团队策略成本与退出实战拆分与验收：模拟前端案例](./r04-010-tool-02-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环](./r04-012-tool-03-permission-sandbox.md)
