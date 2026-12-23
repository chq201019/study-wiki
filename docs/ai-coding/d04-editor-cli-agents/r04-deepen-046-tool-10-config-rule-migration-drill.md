---
title: "深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练"
description: "迁移退出演练：对象 Kilo Code 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-046-tool-10-config-rule.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练

把「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D04-deepen-046：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：Kilo Code…（D04-deepen-046）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-deepen-046 |
| 主题焦点 | 迁移退出演练：对象 Kilo Code 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-046 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-deepen-046 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；上下文：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用… · 记录 D04-deepen-046 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-046 |
| 验收指标 | 逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-046） · 记录 D04-deepen-046 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-046 |

## 具体事实（10 项）（D04-deepen-046）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）…（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式`（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 9：** 补充配置事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）

## 场景拆解与适用边界：深化：Kilo Code…（D04-deepen-046）

围绕「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「迁移退出演练：对象 Kilo Code 的配置与规则文件实战，补权限实测、失败回退…」。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。对 Kilo Code（VS Code / JetBrains 编码代理扩展 ·… 而言，特别要检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。

对 tool-10-config-rule-migration-drill 的后续维护：关注 Kilo Code 文档的版本更新与条款变化，定期检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-046）。

## 关键要点（8 条）（D04-deepen-046）

1. **范围与完成定义。** 处理「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」时先把完成定义落成可执行条件：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Kilo Code 的配置与规则文件实战与 DAC 波形与滤波输出项目落地，不顺手重构无关模块。记录 D04-deepen-046 的对象为 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，范围为 Kilo Code 的配置与规则文件实战与 DAC 波形与滤波输出项目落地。
2. **输入证据与上下文。** 整理「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准…，按需层只给与版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除。本页输入标识 tool-10-config-rule-migration-drill，来源锚点 Kilo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；寄存器/配置项按许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。核验口径 D04-deepen-046：参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `VS Code 侧栏打开 Kilo Code` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现。步骤记录 D04-deepen-046：基线命令 VS Code 侧栏打开 Kilo Code，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Kilo Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D04-deepen-046）：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。
6. **失败模式与纠偏。** 反例排查从扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Kilo Code 文档核对版本（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。反例记录（D04-deepen-046）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-deepen-046）：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。复查安排（D04-deepen-046）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）。

### 配置与规则文件实战实操示例：Kilo Code（D04-deepen-046）

```bash
# 记录 D04-deepen-046｜工具：Kilo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
VS Code 侧栏打开 Kilo Code
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## DAC 波形与滤波输出 任务规则（D04-deepen-046）
- 先读规格与官方手册：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-046.log
# 官方来源：https://kilocode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-046）

| 维度 | 「深化：Kilo Code 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… | 适用版本 2026-12 当前版本；记录 D04-deepen-046 |
| 权限与审批 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Kilo Code 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 核对矩阵：深化：Kilo Code…（D04-deepen-046）

| 检查维度 | 「深化：Kilo Code 配置与规则文件实战：DAC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-046） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-046） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-046） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-deepen-046 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-046 |

## 反模式提醒（D04-deepen-046）

1. **误区（D04-deepen-046）：** 在「深化：Kilo Code 配置与规则文件实战：DAC…」中把「迁移退出演练：对象 Kilo Code 的配置与规则文件实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-046）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-046）：** 处理「深化：Kilo Code 配置与规则文件实战：DAC…」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-deepen-046）；**纠正：** 为 D04-deepen-046 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-046）：** 撰写「深化：Kilo Code 配置与规则文件实战：DAC…」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-deepen-046）；**纠正：** 回到 D04-deepen-046 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-046）：** 推进「深化：Kilo Code 配置与规则文件实战：DAC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-046）；**纠正：** 对 D04-deepen-046 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-046）：** 交付「深化：Kilo Code 配置与规则文件实战：DAC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-046）；**纠正：** 为 D04-deepen-046 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D04-deepen-046）

- [ ] 已写明「深化：Kilo Code 配置与规则文件实战：DAC…」的范围、禁止项与完成定义（D04-deepen-046）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）

## 延伸阅读（D04-deepen-046）

- 基础页：[r04-046-tool-10-config-rule.md](r04-046-tool-10-config-rule.md)
- 同模块关联：[r04-deepen-057-tool-12-permission-sandbox-sandbox-escape.md](r04-deepen-057-tool-12-permission-sandbox-sandbox-escape.md)（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）

## 来源与核验日期（D04-deepen-046）

以下来源用于「深化：Kilo Code 配置与规则文件实战：DAC…」口径核对（记录 D04-deepen-046），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-046）（补充：见「深化：Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练」）

---

**上一篇**：[Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查](./r04-deepen-045-tool-09-team-cost-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归](./r04-deepen-047-tool-10-permission-sandbox-upgrade-behavior.md)
