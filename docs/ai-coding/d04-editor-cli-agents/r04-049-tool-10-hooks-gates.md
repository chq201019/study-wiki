---
title: "在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战"
description: "围绕 Kilo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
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

# 在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战

本页处理「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」中的具体环节——「围绕 Kilo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-new-049：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景事实卡：在PWM 死区与互补输出任务中核验…（D04-new-049）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-new-049 |
| 主题焦点 | 围绕 Kilo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务 · 记录 D04-new-049 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-new-049 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；上下文：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用… · 记录 D04-new-049 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-049 |
| 验收指标 | 逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-049） · 记录 D04-new-049 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-049 |

## 10 条具体事实（D04-new-049）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）…（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式`（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在PWM 死区与互补输出任务中核验…（D04-new-049）

用「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。对 Kilo Code（VS Code / JetBrains 编码代理扩展 ·… 而言，特别要检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。

对 tool-10-hooks-gates 的后续维护：关注 Kilo Code 文档的版本更新与条款变化，定期检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-049）。

## 落地步骤要点（D04-new-049）

1. **范围与完成定义。** 面向「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」，先签任务卡再动手：完成条件为逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Kilo Code 的hooks 自定义命令与门禁实战与 PWM 死区与互补输出项目落地无关的文件、配置与依赖。记录 D04-new-049 的对象为 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，范围为 Kilo Code 的hooks 自定义命令与门禁实战与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 上下文从 Kilo Code 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 Kilo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 直接相关的行号窗口。本页输入标识 tool-10-hooks-gates，来源锚点 Kilo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 与版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-049：参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`VS Code 侧栏打开 Kilo Code` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-new-049：基线命令 VS Code 侧栏打开 Kilo Code，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」的通过标准不是“能跑”，而是逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-049）：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 重点检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-049）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 成本口径按计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-049）：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-049）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：Kilo Code（D04-new-049）

```bash
# 记录 D04-new-049｜工具：Kilo Code｜适用版本：2026-12 当前版本
# 1) 核对版本与 hooks/自定义命令入口
VS Code 侧栏打开 Kilo Code
# 2) 在 hooks 脚本中阻止密钥与越界写入，并运行验收命令
cat > .githooks/pre-commit <<'EOF'
#!/bin/sh
set -eu
git diff --cached --check
git diff --cached -U0 | grep -E '^\+.*(sk-|ghp_|AKIA)' && exit 1 || true
git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
# 3) 记录角色/权限事实：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。
# 官方来源：https://kilocode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-049）

| 维度 | 「在PWM 死区与互补输出任务中核验 Kilo…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… | 适用版本 2026-12 当前版本；记录 D04-new-049 |
| 权限与审批 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在PWM 死区与互补输出任务中核验 Kilo…） | 迁移清单与回滚提交 |

## 验收判定表：在PWM 死区与互补输出任务中核验…（D04-new-049）

| 检查维度 | 「在PWM 死区与互补输出任务中核验 Kilo Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-049） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-049） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-049） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-new-049 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-049 |

## 常见误区（D04-new-049）

1. **误区（D04-new-049）：** 在「在PWM 死区与互补输出任务中核验 Kilo Code…」中把「围绕 Kilo Code 的hooks 自定义命令与门禁实战…」当口号，没有写成可执行验收标准（D04-new-049）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-049）：** 处理「在PWM 死区与互补输出任务中核验 Kilo Code…」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-new-049）；**纠正：** 为 D04-new-049 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-049）：** 撰写「在PWM 死区与互补输出任务中核验 Kilo Code…」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-new-049）；**纠正：** 回到 D04-new-049 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-049）：** 推进「在PWM 死区与互补输出任务中核验 Kilo Code…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-049）；**纠正：** 对 D04-new-049 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-049）：** 交付「在PWM 死区与互补输出任务中核验 Kilo Code…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-049）；**纠正：** 为 D04-new-049 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-049）

- [ ] 已写明「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks…」的范围、禁止项与完成定义（D04-new-049）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）

## 延伸页面（D04-new-049）

- 配套深化页：[r04-deepen-049-tool-10-hooks-gates-perm-audit.md](r04-deepen-049-tool-10-hooks-gates-perm-audit.md)
- 同模块关联：[r04-069-tool-14-hooks-gates.md](r04-069-tool-14-hooks-gates.md)（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-049）

以下来源用于「在PWM 死区与互补输出任务中核验 Kilo Code…」口径核对（记录 D04-new-049），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-049）（补充：见「在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）](./r04-048-tool-10-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 团队策略成本与退出实战拆分与验收：Buck 电源树案例](./r04-050-tool-10-team-cost.md)
