---
title: "Kilo Code 配置与规则文件实战：DAC 波形项目落地"
description: "围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 配置与规则文件实战：DAC 波形项目落地

面对「Kilo Code 配置与规则文件实战：DAC 波形项目落地」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置…」展开。本页记录 D04-new-046：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 工程锚点表：Kilo Code 配置与规则文件实…（D04-new-046）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-new-046 |
| 主题焦点 | 围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务 · 记录 D04-new-046 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-new-046 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；上下文：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用… · 记录 D04-new-046 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-046 |
| 验收指标 | 逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-046） · 记录 D04-new-046 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-046 |

## 核验事实列表（D04-new-046）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）…（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式`（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 9：** 补充配置事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）

## 场景拆解与适用边界：Kilo Code 配置与规则文件实…（D04-new-046）

「Kilo Code 配置与规则文件实战：DAC 波形项目落地」不假设读者已记住手册细节，因此把对象 Kilo Code（VS Code / JetBrains 编码代理扩展 ·… 的关键寄存器/命令、来源版本与失败样例都写在本页。

若要把本页 tool-10-config-rule 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…… 的检查仍然有效，再更新来源日期与适用版本（D04-new-046）。

记录 D04-new-046 的复核提示：把 Kilo Code 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-10-config-rule。

## 交付要点（8 条）（D04-new-046）

1. **范围与完成定义。** 「Kilo Code 配置与规则文件实战：DAC 波形项目落地」的第一项约束是写清目标与禁止项：只围绕围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-046 的对象为 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，范围为 Kilo Code 的配置与规则文件实战与 DAC 波形与滤波输出项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Kilo Code 文档，并附许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。本页输入标识 tool-10-config-rule，来源锚点 Kilo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「Kilo Code 配置与规则文件实战：DAC 波形项目落地」涉及的核心事实包括版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、… 与许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。核验口径 D04-new-046：参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`VS Code 侧栏打开 Kilo Code` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。步骤记录 D04-new-046：基线命令 VS Code 侧栏打开 Kilo Code，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「Kilo Code 配置与规则文件实战：DAC 波形项目落地」的通过标准不是“能跑”，而是逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-046）：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。
6. **失败模式与纠偏。** 「Kilo Code 配置与规则文件实战：DAC 波形项目落地」的风险清单至少包含按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-new-046）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「Kilo Code 配置与规则文件实战：DAC 波形项目落地」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-046）：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。
8. **归档复查与迁移。** 交付后写清「Kilo Code 配置与规则文件实战：DAC 波形项目落地」的适用边界、围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-046）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）。

### 配置与规则文件实战实操示例：Kilo Code（D04-new-046）

```bash
# 记录 D04-new-046｜工具：Kilo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
VS Code 侧栏打开 Kilo Code
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## DAC 波形与滤波输出 任务规则（D04-new-046）
- 先读规格与官方手册：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-046.log
# 官方来源：https://kilocode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-046）

| 维度 | 「Kilo Code 配置与规则文件实战：DAC…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… | 适用版本 2026-12 当前版本；记录 D04-new-046 |
| 权限与审批 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Kilo Code 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 风险矩阵：Kilo Code 配置与规则文件实…（D04-new-046）

| 检查维度 | 「Kilo Code 配置与规则文件实战：DAC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-046） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-046） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-046） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-new-046 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-046 |

## 反例与修正（D04-new-046）

1. **误区（D04-new-046）：** 在「Kilo Code 配置与规则文件实战：DAC 波形项目落地」中把「围绕 Kilo Code 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-046）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-046）：** 处理「Kilo Code 配置与规则文件实战：DAC 波形项目落地」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-new-046）；**纠正：** 为 D04-new-046 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-046）：** 撰写「Kilo Code 配置与规则文件实战：DAC 波形项目落地」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-new-046）；**纠正：** 回到 D04-new-046 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-046）：** 推进「Kilo Code 配置与规则文件实战：DAC 波形项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-046）；**纠正：** 对 D04-new-046 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-046）：** 交付「Kilo Code 配置与规则文件实战：DAC 波形项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-046）；**纠正：** 为 D04-new-046 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-046）

- [ ] 已写明「Kilo Code 配置与规则文件实战：DAC 波形项目落地」的范围、禁止项与完成定义（D04-new-046）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）

## 参考与互链（D04-new-046）

- 配套深化页：[r04-deepen-046-tool-10-config-rule-migration-drill.md](r04-deepen-046-tool-10-config-rule-migration-drill.md)
- 同模块关联：[r04-060-tool-12-team-cost.md](r04-060-tool-12-team-cost.md)（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）

## 来源与核验日期（D04-new-046）

以下来源用于「Kilo Code 配置与规则文件实战：DAC 波形项目落地」口径核对（记录 D04-new-046），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-046）（补充：见「Kilo Code 配置与规则文件实战：DAC 波形项目落地」）

---

**上一篇**：[Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例](./r04-045-tool-09-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒](./r04-047-tool-10-permission-sandbox.md)
