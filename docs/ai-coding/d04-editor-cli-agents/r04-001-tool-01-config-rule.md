---
title: "Claude Code 配置与规则文件实战：ADC 采样校准项目落地"
description: "围绕 Claude Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 ADC 采样与校准任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Claude Code 配置与规则文件实战：ADC 采样校准项目落地

这是一页可以照着执行的「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-new-001：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：Claude Code 配置与规则文…（D04-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-new-001 |
| 主题焦点 | 围绕 Claude Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 ADC 采样与校准任务 · 记录 D04-new-001 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D04-new-001 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D04-new-001 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-001 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-001） · 记录 D04-new-001 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-001 |

## 具体事实（10 项）（D04-new-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）

## 场景拆解与适用边界：Claude Code 配置与规则文…（D04-new-001）

把「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

若要把本页 tool-01-config-rule 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认默认逐次询问工具调用；--permission-mode plan 只读规划… 与订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 的检查仍然有效，再更新来源日期与适用版本（D04-new-001）。

页面 D04-new-001 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 37/4095、Vref 3300 mV → 29 mV；周期 1133 tick、占空比 228‰ → 比较值 258；4333 mA 经 43 mΩ 检流 → 1863 mV；输入 2433 token、输出 733 token 按 0.30/1.20 美元每百万 token 估算 \$0.001609。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。

## 关键要点（8 条）（D04-new-001）

1. **范围与完成定义。** 在「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」开始前固定范围：对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收以「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-001 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的配置与规则文件实战与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 整理「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用…，按需层只给与版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除。本页输入标识 tool-01-config-rule，来源锚点 Claude Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 核对复位值与写后读回（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。核验口径 D04-new-001：参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `claude --version` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。步骤记录 D04-new-001：基线命令 claude --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Claude Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。通过标准（D04-new-001）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对默认逐次询问工具调用；--permission-mode plan 只读规划… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。反例记录（D04-new-001）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。边界记录（D04-new-001）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。复查安排（D04-new-001）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）。

### 配置与规则文件实战实操示例：Claude Code（D04-new-001）

```bash
# 记录 D04-new-001｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本与配置生效层级
claude --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## ADC 采样与校准 任务规则（D04-new-001）
- 先读规格与官方手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-001.log
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-001）

| 维度 | 「Claude Code 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D04-new-001 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Claude Code 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 核对矩阵：Claude Code 配置与规则文…（D04-new-001）

| 检查维度 | 「Claude Code 配置与规则文件实战：ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-001） |
| 事实来源 | 是否标注 Claude Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-001） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-001） |
| 风险样例 | 是否覆盖默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-001 |

## 误区与纠正（D04-new-001）

1. **误区（D04-new-001）：** 在「Claude Code 配置与规则文件实战：ADC…」中把「围绕 Claude Code 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-001）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-new-001）：** 处理「Claude Code 配置与规则文件实战：ADC…」时忽略默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D04-new-001）；**纠正：** 为 D04-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-001）：** 撰写「Claude Code 配置与规则文件实战：ADC…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-new-001）；**纠正：** 回到 D04-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-001）：** 推进「Claude Code 配置与规则文件实战：ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-001）；**纠正：** 对 D04-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-001）：** 交付「Claude Code 配置与规则文件实战：ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-001）；**纠正：** 为 D04-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-001）

- [ ] 已写明「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」的范围、禁止项与完成定义（D04-new-001）
- [ ] 已核对 Claude Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已为默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）

## 延伸阅读（D04-new-001）

- 配套深化页：[r04-deepen-001-tool-01-config-rule-perm-audit.md](r04-deepen-001-tool-01-config-rule-perm-audit.md)
- 同模块关联：[r04-039-tool-08-hooks-gates.md](r04-039-tool-08-hooks-gates.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）

## 来源与核验日期（D04-new-001）

以下来源用于「Claude Code 配置与规则文件实战：ADC…」口径核对（记录 D04-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）（补充：见「Claude Code 配置与规则文件实战：ADC 采样校准项目落地」）

---

**上一篇**：[opencode 团队落地与选型——成本耗时对比](./r03-deepen-078-tool-04-rollout-cost-time.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出](./r04-002-tool-01-permission-sandbox.md)
