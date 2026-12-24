---
title: "JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地"
description: "围绕 JetBrains AI Assistant 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地

「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」面向需要交付结果的读者：读完应能说清对象 JetBrains AI Assistant（IDE 内置 AI 助手 ·…、关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI… 与如何证明结果正确。本页记录 D04-new-096：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：JetBrains AI…（D04-new-096）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） · 记录 D04-new-096 |
| 主题焦点 | 围绕 JetBrains AI Assistant 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务 · 记录 D04-new-096 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置…；计费口径：随 IDE 订阅提供 AI Free 档与… · 记录 D04-new-096 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；上下文：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。· 记录 D04-new-096 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-096 |
| 验收指标 | 逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-096） · 记录 D04-new-096 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-096 |

## 数据与来源事实（D04-new-096）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models…`（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 9：** 补充配置事实：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）

## 场景拆解与适用边界：JetBrains AI…（D04-new-096）

围绕「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 JetBrains AI Assistant 的配置与规则文件实战（安装、项目规则文件…」。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理围绕 JetBrains AI Assistant 的配置与规则文件实战（安装、项目规则文件…。若出现本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-20-config-rule）。

页面 D04-new-096 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3375/4095、Vref 3300 mV → 2719 mV；周期 4375 tick、占空比 271‰ → 比较值 1186；3575 mA 经 35 mΩ 检流 → 1251 mV；输入 1675 token、输出 875 token 按 0.30/1.20 美元每百万 token 估算 \$0.001553。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。

## 方法要点（8 条）（D04-new-096）

1. **范围与完成定义。** 在「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」开始前固定范围：对象是 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，验收以「逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-096 的对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，范围为 JetBrains AI Assistant 的配置与规则文件实战与 DAC 波形与滤波输出…。
2. **输入证据与上下文。** 为「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」准备证据索引时，先列 JetBrains AI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-20-config-rule，来源锚点 JetBrains AI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains… 与版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。核验口径 D04-new-096：参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」时先把围绕 JetBrains AI Assistant 的配置与规则文件实战（安装、项目规则文件… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-new-096：基线命令 Alt+Enter 触发 AI Actions，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」的通过标准不是“能跑”，而是逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-096）：逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户… 做一次故障注入，确认失败可复现且修复真实生效。反例记录（D04-new-096）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。
7. **权限数据与成本边界。** 成本口径按计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。边界记录（D04-new-096）：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…；固件镜像…；成本口径计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时…（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。
8. **归档复查与迁移。** 交付后写清「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」的适用边界、围绕 JetBrains AI Assistant 的配置与规则文件实战（安装、项目规则文件… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-096）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。

### 配置与规则文件实战实操示例：JetBrains AI Assistant（D04-new-096）

```bash
# 记录 D04-new-096｜工具：JetBrains AI Assistant｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
Alt+Enter 触发 AI Actions
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## DAC 波形与滤波输出 任务规则（D04-new-096）
- 先读规格与官方手册：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-096.log
# 官方来源：https://www.jetbrains.com/help/ai-assistant/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-096）

| 维度 | 「JetBrains AI Assistant…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） | 适用版本 2026-12 当前版本；记录 D04-new-096 |
| 权限与审批 | 本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能… | 审批/配置/日志证据 |
| 成本与配额 | 随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（JetBrains AI Assistant…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：JetBrains AI…（D04-new-096）

| 检查维度 | 「JetBrains AI Assistant…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-096） |
| 事实来源 | 是否标注 JetBrains AI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-096） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-096） |
| 风险样例 | 是否覆盖本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… | 反例、日志或测试用例 | 记录 D04-new-096 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-096 |

## 误区与纠正（D04-new-096）

1. **误区（D04-new-096）：** 在「JetBrains AI Assistant 配置与规则文件实战…」中把「围绕 JetBrains AI Assistant 的配置与规则文件实战…」当口号，没有写成可执行验收标准（D04-new-096）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-096）：** 处理「JetBrains AI Assistant 配置与规则文件实战…」时忽略本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 的触发条件，只按顺利路径测试（D04-new-096）；**纠正：** 为 D04-new-096 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-096）：** 撰写「JetBrains AI Assistant 配置与规则文件实战…」时引用未标版本的二手资料或模型自造参数，替代 JetBrains AI 文档（D04-new-096）；**纠正：** 回到 D04-new-096 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-096）：** 推进「JetBrains AI Assistant 配置与规则文件实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-096）；**纠正：** 对 D04-new-096 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-096）：** 交付「JetBrains AI Assistant 配置与规则文件实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-096）；**纠正：** 为 D04-new-096 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-096）

- [ ] 已写明「JetBrains AI Assistant 配置与规则文件实战：DAC…」的范围、禁止项与完成定义（D04-new-096）
- [ ] 已核对 JetBrains AI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions… 与 JetBrains AI Assistant（IDE 内置… 实际版本一致（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已为本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 准备失败注入或反例检查（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）

## 关联阅读（D04-new-096）

- 配套深化页：[r04-deepen-096-tool-20-config-rule-data-terms-recheck.md](r04-deepen-096-tool-20-config-rule-data-terms-recheck.md)
- 同模块关联：[r04-095-tool-19-team-cost.md](r04-095-tool-19-team-cost.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）

## 来源与核验日期（D04-new-096）

以下来源用于「JetBrains AI Assistant…」口径核对（记录 D04-new-096），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-096）（补充：见「JetBrains AI Assistant 配置与规则文件实战：DAC 波形项目落地」）

---

**上一篇**：[Replit Agent 团队策略成本与退出实战拆分与验收：ADC 采样校准案例](./r04-095-tool-19-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：JetBrains AI Assistant × 上电时序与低功耗唤醒](./r04-097-tool-20-permission-sandbox.md)
