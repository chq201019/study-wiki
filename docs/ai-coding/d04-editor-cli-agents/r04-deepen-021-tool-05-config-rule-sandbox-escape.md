---
title: "深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 GitHub Copilot CLI 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-021-tool-05-config-rule.md"
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查

「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」的讨论对象是 GitHub Copilot CLI（终端编码代理 · GitHub），验收锚点为 `git diff --check && idf.py set-target esp32s3 &&…`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D04-deepen-021：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」，核验日期 2026-12-16。

## 场景事实卡：深化：GitHub Copilot…（D04-deepen-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-deepen-021 |
| 主题焦点 | 沙箱逃逸检查：对象 GitHub Copilot CLI 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-021 |
| 关键参数/锚点 | 版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。；计费口径：随 Copilot Pro… · 记录 D04-deepen-021 |
| 寄存器/事实/环境 | 许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；上下文：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用… · 记录 D04-deepen-021 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-021 |
| 验收指标 | 逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-021） · 记录 D04-deepen-021 |
| 适用版本/核验日期 | 2026-12 当前公开版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-021 |

## 10 条具体事实（D04-deepen-021）

- **事实 1：** 工具身份：GitHub Copilot CLI 属于终端编码代理，厂商 GitHub，适用版本 2026-12 当前公开版（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 2：** 计费事实：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 3：** 许可事实：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 4：** 数据条款：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 5：** 上下文限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 7：** 命令示例：`copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录`（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制…（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- **事实 10：** 官方来源：Copilot CLI 文档 https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli；核验日期 2026-12-16（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：GitHub Copilot…（D04-deepen-021）

围绕「深化：GitHub Copilot CLI 配置与规则文件实战：DAC…」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「沙箱逃逸检查：对象 GitHub Copilot CLI 的配置与规则文件实战，补权限实测…」。

本页 tool-05-config-rule-sandbox-escape 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及沙箱逃逸检查：对象 GitHub Copilot CLI 的配置与规则文件实战，补权限实测… 的寄存器、时序或电气参数必须回到 Copilot CLI 文档核对并标注验证方式（D04-deepen-021）。

记录 D04-deepen-021 的复核提示：把 Copilot CLI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及沙箱逃逸检查：对象 GitHub Copilot CLI 的配置与规则文件实战，补权限实测… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-05-config-rule-sandbox-escape。

## 落地步骤要点（D04-deepen-021）

1. **范围与完成定义。** 处理「深化：GitHub Copilot CLI 配置与规则文件实战：DAC…」时先把完成定义落成可执行条件：逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；改动范围限定在 GitHub Copilot CLI 的配置与规则文件实战与 DAC 波形与滤波输出…，不顺手重构无关模块。记录 D04-deepen-021 的对象为 GitHub Copilot CLI（终端编码代理 · GitHub），范围为 GitHub Copilot CLI 的配置与规则文件实战与 DAC 波形与滤波输出…。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Copilot CLI 文档，并附许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。；权限：默认对写文件与执行命令请求确认… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。本页输入标识 tool-05-config-rule-sandbox-escape，来源锚点 Copilot CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。；权限：默认对写文件与执行命令请求确认… 核对复位值与写后读回（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。核验口径 D04-deepen-021：参数版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；…；手册依据 2026-12 当前公开版；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`copilot --version` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点。步骤记录 D04-deepen-021：基线命令 copilot --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：GitHub Copilot CLI 配置与规则文件实战：DAC…」的通过标准不是“能跑”，而是逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-021）：逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 重点检查默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）… 与遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。反例记录（D04-deepen-021）：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…；次级风险遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 成本口径按计费口径：随 Copilot Pro/Pro+/Business…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。边界记录（D04-deepen-021）：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…；固件镜像…；成本口径计费口径：随 Copilot Pro/Pro+/Business…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 GitHub Copilot CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。复查安排（D04-deepen-021）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前公开版；核验日期：2026-12-16（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。

### 配置与规则文件实战实操示例：GitHub Copilot CLI（D04-deepen-021）

```bash
# 记录 D04-deepen-021｜工具：GitHub Copilot CLI｜适用版本：2026-12 当前公开版
# 1) 只读确认版本与配置生效层级
copilot --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## DAC 波形与滤波输出 任务规则（D04-deepen-021）
- 先读规格与官方手册：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-021.log
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-021）

| 维度 | 「深化：GitHub Copilot CLI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | GitHub Copilot CLI（终端编码代理 · GitHub） | 适用版本 2026-12 当前公开版；记录 D04-deepen-021 |
| 权限与审批 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用… | 审批/配置/日志证据 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：GitHub Copilot CLI…） | 迁移清单与回滚提交 |

## 验收判定表：深化：GitHub Copilot…（D04-deepen-021）

| 检查维度 | 「深化：GitHub Copilot CLI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-021） |
| 事实来源 | 是否标注 Copilot CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-021） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-021） |
| 风险样例 | 是否覆盖默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-deepen-021 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-021 |

## 反例与修正（D04-deepen-021）

1. **误区（D04-deepen-021）：** 在「深化：GitHub Copilot CLI 配置与规则文件实战…」中把「沙箱逃逸检查：对象 GitHub Copilot CLI…」当口号，没有写成可执行验收标准（D04-deepen-021）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-deepen-021）：** 处理「深化：GitHub Copilot CLI 配置与规则文件实战…」时忽略默认对写文件与执行命令请求确认；--allow-all-tool… 的触发条件，只按顺利路径测试（D04-deepen-021）；**纠正：** 为 D04-deepen-021 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-021）：** 撰写「深化：GitHub Copilot CLI 配置与规则文件实战…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-deepen-021）；**纠正：** 回到 D04-deepen-021 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-021）：** 推进「深化：GitHub Copilot CLI 配置与规则文件实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-021）；**纠正：** 对 D04-deepen-021 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-021）：** 交付「深化：GitHub Copilot CLI 配置与规则文件实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-021）；**纠正：** 为 D04-deepen-021 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-021）

- [ ] 已写明「深化：GitHub Copilot CLI 配置与规则文件实战：DAC…」的范围、禁止项与完成定义（D04-deepen-021）
- [ ] 已核对 Copilot CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前公开版；命令：copilot --version… 与 GitHub Copilot CLI（终端编码代理 ·… 实际版本一致（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- [ ] 已为默认对写文件与执行命令请求确认；--allow-all-tool… 准备失败注入或反例检查（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）

## 延伸页面（D04-deepen-021）

- 基础页：[r04-021-tool-05-config-rule.md](r04-021-tool-05-config-rule.md)
- 同模块关联：[r04-deepen-084-tool-17-hooks-gates-data-terms-recheck.md](r04-deepen-084-tool-17-hooks-gates-data-terms-recheck.md)（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-021）

以下来源用于「深化：GitHub Copilot CLI…」口径核对（记录 D04-deepen-021），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-021）（补充：见「深化：GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地——沙箱逃逸检查」）

---

**上一篇**：[GitHub Copilot 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——多](./r04-deepen-020-tool-04-team-cost-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒—](./r04-deepen-022-tool-05-permission-sandbox-migration-drill.md)
