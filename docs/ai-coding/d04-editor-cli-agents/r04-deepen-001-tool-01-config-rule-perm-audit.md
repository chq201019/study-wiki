---
title: "深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘"
description: "权限边界实测复盘：对象 Claude Code 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-001-tool-01-config-rule.md"
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘

本页从工程落地角度拆解「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」，把「权限边界实测复盘：对象 Claude Code 的配置与规则文件实战，补权限实测、失败回退…」转成可执行的输入、动作、产物与证据，覆盖 Claude Code（终端编码代理 / IDE 插件 · Anthropic）。本页记录 D04-deepen-001：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：深化：Claude Code…（D04-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-deepen-001 |
| 主题焦点 | 权限边界实测复盘：对象 Claude Code 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-001 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D04-deepen-001 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D04-deepen-001 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-001 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-001） · 记录 D04-deepen-001 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-001 |

## 可核验事实清单（D04-deepen-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）

## 场景拆解与适用边界：深化：Claude Code…（D04-deepen-001）

把「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复…」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

本页 tool-01-config-rule-perm-audit 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及权限边界实测复盘：对象 Claude Code 的配置与规则文件实战，补权限实测、失败回退… 的寄存器、时序或电气参数必须回到 Claude Code 文档核对并标注验证方式（D04-deepen-001）。

场景补充（tool-01-config-rule-perm-audit）：对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），当前核验版本与日期是 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时… 记录（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。

## 核心操作要点（D04-deepen-001）

1. **范围与完成定义。** 在「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复…」开始前固定范围：对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收以「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-001 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的配置与规则文件实战与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 上下文从 Claude Code 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与权限边界实测复盘：对象 Claude Code 的配置与规则文件实战，补权限实测、失败回退… 直接相关的行号窗口。本页输入标识 tool-01-config-rule-perm-audit，来源锚点 Claude Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；寄存器/配置项按许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。核验口径 D04-deepen-001：参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `claude --version` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。步骤记录 D04-deepen-001：基线命令 claude --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-001），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。通过标准（D04-deepen-001）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。
6. **失败模式与纠偏。** 反例排查从订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Claude Code 文档核对版本（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。反例记录（D04-deepen-001）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。边界记录（D04-deepen-001）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。复查安排（D04-deepen-001）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）。

### 配置与规则文件实战实操示例：Claude Code（D04-deepen-001）

```bash
# 记录 D04-deepen-001｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本与配置生效层级
claude --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## ADC 采样与校准 任务规则（D04-deepen-001）
- 先读规格与官方手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-001.log
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-001）

| 维度 | 「深化：Claude Code 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D04-deepen-001 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Claude Code…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：Claude Code…（D04-deepen-001）

| 检查维度 | 「深化：Claude Code 配置与规则文件实战：ADC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-001） |
| 事实来源 | 是否标注 Claude Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-001） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-001） |
| 风险样例 | 是否覆盖默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-001 |

## 误区与纠正（D04-deepen-001）

1. **误区（D04-deepen-001）：** 在「深化：Claude Code 配置与规则文件实战：ADC…」中把「权限边界实测复盘：对象 Claude Code 的配置与规则文件实战…」当口号，没有写成可执行验收标准（D04-deepen-001）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-deepen-001）：** 处理「深化：Claude Code 配置与规则文件实战：ADC…」时忽略默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D04-deepen-001）；**纠正：** 为 D04-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-001）：** 撰写「深化：Claude Code 配置与规则文件实战：ADC…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-deepen-001）；**纠正：** 回到 D04-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-001）：** 推进「深化：Claude Code 配置与规则文件实战：ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-001）；**纠正：** 对 D04-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-001）：** 交付「深化：Claude Code 配置与规则文件实战：ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-001）；**纠正：** 为 D04-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-001）

- [ ] 已写明「深化：Claude Code 配置与规则文件实战：ADC…」的范围、禁止项与完成定义（D04-deepen-001）
- [ ] 已核对 Claude Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- [ ] 已为默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）

## 关联页面（D04-deepen-001）

- 基础页：[r04-001-tool-01-config-rule.md](r04-001-tool-01-config-rule.md)
- 同模块关联：[r04-deepen-024-tool-05-hooks-gates-data-terms-recheck.md](r04-deepen-024-tool-05-hooks-gates-data-terms-recheck.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）

## 来源与核验日期（D04-deepen-001）

以下来源用于「深化：Claude Code 配置与规则文件实战：ADC…」口径核对（记录 D04-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-001）（补充：见「深化：Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘」）

---

**上一篇**：[Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本](./r04-115-tool-23-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越](./r04-deepen-002-tool-01-permission-sandbox-fail-rollback.md)
