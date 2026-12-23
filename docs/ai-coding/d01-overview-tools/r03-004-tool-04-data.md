---
title: "「Gemini CLI」数据留存与训练条款核验：工具事实卡"
description: "围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「Gemini CLI」数据留存与训练条款核验：工具事实卡

「「Gemini CLI」数据留存与训练条款核验：工具事实卡」面向需要交付结果的读者：读完应能说清对象 Gemini CLI（终端编码代理 · Google）、关键参数与如何证明结果正确。本页锚点：价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制…；验收以 `gemini --version` 与「Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D01-new-004）。

## 本页事实速查（D01-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D01-new-004 |
| 主题焦点 | 围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单 · 记录 D01-new-004 |
| 关键参数/锚点 | 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token…；记录… · 记录 D01-new-004 |
| 寄存器/事实/环境 | 命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；视角：数据留存与训练条款 · 记录 D01-new-004 |
| 主验证命令 | `gemini --version` · 记录 D01-new-004 |
| 验收指标 | Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D01-new-004） · 记录 D01-new-004 |
| 适用版本/核验日期 | 2026-12 当前稳定版；视角数据留存与训练条款；核验日期：2026-12-16 · 记录 D01-new-004 |

## 场景拆解与适用边界（D01-new-004）

在标识 tool-04-data 的记录中，我们围绕「「Gemini CLI」数据留存与训练条款核验：工具事实卡」给出一条可复跑路径：先固定 Gemini CLI（终端编码代理 · Google） 的版本，再把围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令… 拆成最小步骤，最后用证据表判断通过还是驳回。

实施时先记录基线：运行 gemini --version 保存退出码、输出摘要与时间；再按单变量原则执行围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令…。若出现 approval-mode 含 default/auto_edit/yolo/plan…，停止叠加补丁，回到最小复现并对照官方来源修正（编号 tool-04-data）。

记录 D01-new-004 的复核提示：把 Gemini CLI 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 tool-04-data。

## 关键要点与操作口径（D01-new-004）

1. **目标与边界。** 「「Gemini CLI」数据留存与训练条款核验：工具事实卡」的目标不是堆叠术语，而是把「围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令…」变成可复跑的动作、参数与证据，默认只改允许目录。在 Gemini CLI（终端编码代理 · Google） 上执行前先固定版本与基线：价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D01-new-004）。在 D01-new-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-004）。
2. **输入与上下文。** 上下文从 Gemini CLI 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D01-new-004）。长材料只保留与「围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D01-new-004） 不进入主提示词。本页记录 D01-new-004 要求把「「Gemini CLI」数据留存与训练条款核验：工具事实卡」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D01-new-004）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D01-new-004。对于 D01-new-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-004）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令…」→ 运行 `gemini --version` → 归档证据；`gemini --version` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「Gemini CLI」数据留存与训练条款核验：工具事实卡」的结果。在 D01-new-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-004）。
5. **验证与证据。** 对「「Gemini CLI」数据留存与训练条款核验：工具事实卡」的验收要把核对其官方来源并运行 `gemini --version` 或按工具说明干跑，记录输出版本与权限行为转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D01-new-004）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D01-new-004）。在 D01-new-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-004）。
6. **风险与反例。** 在「「Gemini CLI」数据留存与训练条款核验：工具事实卡」中最容易踩的坑是 approval-mode 含 default/auto_edit/yolo/plan，默认询问……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令…」补一条回归用例。在 D01-new-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-004）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「「Gemini CLI」数据留存与训练条款核验：工具事实卡」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D01-new-004）。在 D01-new-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-004）。
8. **复盘与迁移。** 复盘「围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款、上下文限制、命令…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `gemini --version` 与关键样例，对比 Gemini CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D01-new-004） 是否退化，再决定是否迁移并更新来源日期。对于 D01-new-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-004）。

## 工具事实核验表（D01-new-004）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Gemini CLI · 终端编码代理 · Google · 记录 D01-new-004 |
| 定价档位与计费单位 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或 Vertex AI 计费。（记录 D01-new-004） |
| 许可与分发 | Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（记录 D01-new-004） |
| 数据留存/训练条款 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（记录 D01-new-004） |
| 上下文窗口与限制 | 上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（记录 D01-new-004） |
| 可用平台与模型 | macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（记录 D01-new-004） |
| CLI/配置命令实例 | `gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（记录 D01-new-004） |
| 权限/沙箱能力 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（记录 D01-new-004） |
| 补充事实与适用版本 | 支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。适用版本：2026-12 当前稳定版（记录 D01-new-004） |
| 官方来源与核验日期 | [Gemini CLI 文档](https://google-gemini.github.io/gemini-cli/)；[Gemini API 定价](https://ai.google.dev/gemini-api/docs/pricing)；核验日期：2026-12-16（记录 D01-new-004） |

## 实战示例与命令（D01-new-004）

```bash
#  D01 事实核验与门禁示例（记录 D01-new-004）
# 工具：Gemini CLI（终端编码代理 / Google）
# 适用版本：2026-12 当前稳定版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
gemini --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与…
gemini --version | tee /tmp/r03_D01-new-004.log
# 4) 记录价格/许可/数据条款核对：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini…
# 官方来源：https://google-gemini.github.io/gemini-cli/
```

- 针对「「Gemini CLI」数据留存与训练条款核验：工具事实卡」的落地顺序：先核对 Gemini CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D01-new-004）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D01-new-004）。

## 核验维度与判定表（D01-new-004）

| 维度 | 「「Gemini CLI」数据留存与训练条款核验…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Gemini CLI 处理 Gemini CLI（终端编码代理 · Google） 的数据留存与训练条款 | 官方文档：Gemini CLI 文档 | 适用版本 2026-12 当前稳定版 |
| 权限与沙箱 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS… | settings/规则文件/审批记录 | 记录 D01-new-004 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认… | 隐私条款/DPA/脱敏清单 | 记录 D01-new-004 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 「Gemini CLI」数据留存与训练条款核验…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 检查维度对照表（D01-new-004）

| 检查维度 | 「「Gemini CLI」数据留存与训练条款核验：…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-004） |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-004） |
| 执行复现 | `gemini --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-004） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D01-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-004 |

## 反模式与修正（D01-new-004）

1. **误区（D01-new-004）：** 在「「Gemini CLI」数据留存与训练条款核验：工具事实卡」中把「围绕 Gemini CLI 核验数据留存与训练条款：定价档位、许可、数据条款…」当成口号，没有写成可执行验收标准（D01-new-004）；**纠正：** 改写为运行 `gemini --version` 并通过 Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-new-004）：** 处理「「Gemini CLI」数据留存与训练条款核验：工具事实卡」时忽略 approval-mode 含 default/auto_edit… 的触发条件，只按顺利路径测试（D01-new-004）；**纠正：** 为 D01-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-004）：** 撰写「「Gemini CLI」数据留存与训练条款核验：工具事实卡」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D01-new-004）；**纠正：** 回到 D01-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D01-new-004）：** 推进「「Gemini CLI」数据留存与训练条款核验：工具事实卡」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-004）；**纠正：** 对 D01-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-004）：** 交付「「Gemini CLI」数据留存与训练条款核验：工具事实卡」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-004）；**纠正：** 为 D01-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D01-new-004）

- [ ] 已写明「「Gemini CLI」数据留存与训练条款核验：工具事实卡」的范围、禁止项与完成定义（D01-new-004）
- [ ] 已核对 Gemini CLI 文档的版本/章节并记录核验日期 2026-12-16（D01-new-004）
- [ ] 已确认关键参数价格口径：开源 CLI 免费（Apache-2.0）；使用 Google… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D01-new-004）
- [ ] 已运行 `gemini --version` 并保存输出、退出码或波形/日志证据（D01-new-004）
- [ ] 已为 approval-mode 含 default/auto_edit… 准备失败注入或反例检查（D01-new-004）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-004）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-004）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-004）

## 相关页面与深化（D01-new-004）

- 配套深化页：[r03-deepen-004-tool-04-sbom.md](r03-deepen-004-tool-04-sbom.md)
- 同模块关联：[r03-012-tool-12-hooks.md](r03-012-tool-12-hooks.md)（记录 D01-new-004）
- 跨模块阅读 D04：[r03-001-tool-01-config.md](../d04-editor-cli-agents/r03-001-tool-01-config.md)（记录 D01-new-004）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-004）

## 来源核验（D01-new-004）

以下来源用于「「Gemini CLI」数据留存与训练条款核验：…」口径核对（记录 D01-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）

---

**上一篇**：[「OpenAI Codex Cloud」权限审批与沙箱边界核验：工具事实卡](./r03-003-tool-03-permission.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「GitHub Copilot」上下文窗口与压缩上限核验：工具事实卡](./r03-005-tool-05-context.md)
