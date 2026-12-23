---
title: "权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机"
description: "围绕 GitHub Copilot 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机

本页处理「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」中的具体环节——「围绕 GitHub Copilot 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-new-017：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：权限审批与沙箱实战手册：GitHub…（D04-new-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub / Microsoft） · 记录 D04-new-017 |
| 主题焦点 | 围绕 GitHub Copilot 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务 · 记录 D04-new-017 |
| 关键参数/锚点 | 版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest…；计费口径：Free… · 记录 D04-new-017 |
| 寄存器/事实/环境 | 许可：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认…；上下文：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持… · 记录 D04-new-017 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-017 |
| 验收指标 | 逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-017） · 记录 D04-new-017 |
| 适用版本/核验日期 | 2026-12 当前订阅与插件版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-017 |

## 数据与来源事实（D04-new-017）

- **事实 1：** 工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 2：** 计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 3：** 许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 4：** 数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 5：** 上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 6：** 平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google…（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 7：** 命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 8：** 权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 9：** 补充配置事实：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- **事实 10：** 官方来源：GitHub Copilot 文档 https://docs.github.com/en/copilot；核验日期 2026-12-16（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：GitHub…（D04-new-017）

「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」面向需要交付结果的读者：读完应能说清对象 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub…、关键参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联… 与如何证明结果正确。

记录 D04-new-017 的成本与权限边界：计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D04-new-017 的复核提示：把 GitHub Copilot 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 GitHub Copilot 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-04-permission-sandbox。

## 方法要点（8 条）（D04-new-017）

1. **范围与完成定义。** 在「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」开始前固定范围：对象是 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /…，验收以「逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-017 的对象为 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /…，范围为 GitHub Copilot 的权限审批与沙箱实战与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 整理「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除…，按需层只给与版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。本页输入标识 tool-04-permission-sandbox，来源锚点 GitHub Copilot 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前订阅与插件版本；核验日期：2026-12-16），再引用许可：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除… 与版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。核验口径 D04-new-017：参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联…；手册依据 2026-12 当前订阅与插件版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`VS Code 中 Ctrl+Alt+I 打开 Chat` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-new-017：基线命令 VS Code 中 Ctrl+Alt+I 打开 Chat，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」的验收把在过流/过温保护状态机项目运行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 并保存版本、配置、权限输出… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-017）。通过标准（D04-new-017）：逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。反例记录（D04-new-017）：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令…；次级风险代码片段与提示按 GitHub Copilot 信任中心条款处理；Business……（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。边界记录（D04-new-017）：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise……；成本口径计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量…（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-017） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。复查安排（D04-new-017）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前订阅与插件版本；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）。

### 权限审批与沙箱实战实操示例：GitHub Copilot（D04-new-017）

```bash
# 记录 D04-new-017｜工具：GitHub Copilot｜适用版本：2026-12 当前订阅与插件版本
# 1) 只读确认版本与当前生效配置层级
VS Code 中 Ctrl+Alt+I 打开 Chat
# 2) 记录权限/沙箱事实：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-017-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-017.log
# 官方来源：https://docs.github.com/en/copilot（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-017）

| 维度 | 「权限审批与沙箱实战手册：GitHub…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /… | 适用版本 2026-12 当前订阅与插件版本；记录 D04-new-017 |
| 权限与审批 | 企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认… | 审批/配置/日志证据 |
| 成本与配额 | Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：GitHub…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：权限审批与沙箱实战手册：GitHub…（D04-new-017）

| 检查维度 | 「权限审批与沙箱实战手册：GitHub Copilot ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-017） |
| 事实来源 | 是否标注 GitHub Copilot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-017） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-017） |
| 风险样例 | 是否覆盖企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除… | 反例、日志或测试用例 | 记录 D04-new-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-017 |

## 反例与修正（D04-new-017）

1. **误区（D04-new-017）：** 在「权限审批与沙箱实战手册：GitHub Copilot × 过流…」中把「围绕 GitHub Copilot 的权限审批与沙箱实战（审批档位、白名单…」当口号，没有写成可执行验收标准（D04-new-017）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-017）：** 处理「权限审批与沙箱实战手册：GitHub Copilot × 过流…」时忽略企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 的触发条件，只按顺利路径测试（D04-new-017）；**纠正：** 为 D04-new-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-017）：** 撰写「权限审批与沙箱实战手册：GitHub Copilot × 过流…」时引用未标版本的二手资料或模型自造参数，替代 GitHub Copilot 文档（D04-new-017）；**纠正：** 回到 D04-new-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-017）：** 推进「权限审批与沙箱实战手册：GitHub Copilot × 过流…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-017）；**纠正：** 对 D04-new-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-017）：** 交付「权限审批与沙箱实战手册：GitHub Copilot × 过流…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-017）；**纠正：** 为 D04-new-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-017）

- [ ] 已写明「权限审批与沙箱实战手册：GitHub Copilot × 过流…」的范围、禁止项与完成定义（D04-new-017）
- [ ] 已核对 GitHub Copilot 文档的版本/章节并记录核验日期 2026-12-16（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- [ ] 已确认关键参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中… 与 GitHub Copilot（IDE 编码助手 / 订阅服务… 实际版本一致（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- [ ] 已为企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 准备失败注入或反例检查（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）

## 关联阅读（D04-new-017）

- 配套深化页：[r04-deepen-017-tool-04-permission-sandbox-team-admission.md](r04-deepen-017-tool-04-permission-sandbox-team-admission.md)
- 同模块关联：[r04-087-tool-18-permission-sandbox.md](r04-087-tool-18-permission-sandbox.md)（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）

## 来源与核验日期（D04-new-017）

以下来源用于「权限审批与沙箱实战手册：GitHub Copilot ×…」口径核对（记录 D04-new-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-017）（补充：见「权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机」）

---

**上一篇**：[GitHub Copilot 配置与规则文件实战：模拟前端项目落地](./r04-016-tool-04-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 配置实录：非交互批量与多文件补丁实战（DAC 波形）](./r04-018-tool-04-noninteractive-multifile.md)
