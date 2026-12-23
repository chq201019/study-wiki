---
title: "深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡"
description: "团队准入评分卡：对象 GitHub Copilot 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-017-tool-04-permission-sandbox.md"
fact_card: true
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡

「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」面向需要交付结果的读者：读完应能说清对象 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /…、关键参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat… 与如何证明结果正确。本页记录 D04-deepen-017：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景事实卡：深化：权限审批与沙箱实战手册…（D04-deepen-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub / Microsoft） · 记录 D04-deepen-017 |
| 主题焦点 | 团队准入评分卡：对象 GitHub Copilot 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-017 |
| 关键参数/锚点 | 版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest…；计费口径：Free… · 记录 D04-deepen-017 |
| 寄存器/事实/环境 | 许可：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认…；上下文：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持… · 记录 D04-deepen-017 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-017 |
| 验收指标 | 逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-017） · 记录 D04-deepen-017 |
| 适用版本/核验日期 | 2026-12 当前订阅与插件版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-017 |

## 10 条具体事实（D04-deepen-017）

- **事实 1：** 工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 2：** 计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 3：** 许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 4：** 数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 5：** 上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 6：** 平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google…（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 7：** 命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 8：** 权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 9：** 补充配置事实：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- **事实 10：** 官方来源：GitHub Copilot 文档 https://docs.github.com/en/copilot；核验日期 2026-12-16（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-017）

把「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流…」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理团队准入评分卡：对象 GitHub Copilot 的权限审批与沙箱实战，补权限实测…。若出现企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-04-permission-sandbox-team-admission）。

对 tool-04-permission-sandbox-team-admission 的后续维护：关注 GitHub Copilot 文档的版本更新与条款变化，定期检查企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-017）。

## 落地步骤要点（D04-deepen-017）

1. **范围与完成定义。** 面向「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流…」，先签任务卡再动手：完成条件为逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…，禁止修改与 GitHub Copilot 的权限审批与沙箱实战与过流/过温保护状态机项目落地无关的文件、配置与依赖。记录 D04-deepen-017 的对象为 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /…，范围为 GitHub Copilot 的权限审批与沙箱实战与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 为「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流…」准备证据索引时，先列 GitHub Copilot 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-04-permission-sandbox-team-admission，来源锚点 GitHub Copilot 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联…；寄存器/配置项按许可：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。核验口径 D04-deepen-017：参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联…；手册依据 2026-12 当前订阅与插件版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 记录基线，再实施与团队准入评分卡：对象 GitHub Copilot 的权限审批与沙箱实战，补权限实测… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-deepen-017：基线命令 VS Code 中 Ctrl+Alt+I 打开 Chat，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 GitHub Copilot 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D04-deepen-017）：逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。
6. **失败模式与纠偏。** 反例排查从代码片段与提示按 GitHub Copilot 信任中心条款处理；Business…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 GitHub Copilot 文档核对版本（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。反例记录（D04-deepen-017）：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令…；次级风险代码片段与提示按 GitHub Copilot 信任中心条款处理；Business……（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。
7. **权限数据与成本边界。** 成本口径按计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。边界记录（D04-deepen-017）：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise……；成本口径计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前订阅与插件版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。复查安排（D04-deepen-017）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前订阅与插件版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。

### 权限审批与沙箱实战实操示例：GitHub Copilot（D04-deepen-017）

```bash
# 记录 D04-deepen-017｜工具：GitHub Copilot｜适用版本：2026-12 当前订阅与插件版本
# 1) 只读确认版本与当前生效配置层级
VS Code 中 Ctrl+Alt+I 打开 Chat
# 2) 记录权限/沙箱事实：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-017-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-017.log
# 官方来源：https://docs.github.com/en/copilot（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-017）

| 维度 | 「深化：权限审批与沙箱实战手册：GitHub…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /… | 适用版本 2026-12 当前订阅与插件版本；记录 D04-deepen-017 |
| 权限与审批 | 企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认… | 审批/配置/日志证据 |
| 成本与配额 | Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：GitHub…） | 迁移清单与回滚提交 |

## 验收判定表：深化：权限审批与沙箱实战手册…（D04-deepen-017）

| 检查维度 | 「深化：权限审批与沙箱实战手册：GitHub…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-017） |
| 事实来源 | 是否标注 GitHub Copilot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-017） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-017） |
| 风险样例 | 是否覆盖企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除… | 反例、日志或测试用例 | 记录 D04-deepen-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-017 |

## 失败样例（D04-deepen-017）

1. **误区（D04-deepen-017）：** 在「深化：权限审批与沙箱实战手册：GitHub Copilot ×…」中把「团队准入评分卡：对象 GitHub Copilot 的权限审批与沙箱实战…」当口号，没有写成可执行验收标准（D04-deepen-017）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-deepen-017）：** 处理「深化：权限审批与沙箱实战手册：GitHub Copilot ×…」时忽略企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 的触发条件，只按顺利路径测试（D04-deepen-017）；**纠正：** 为 D04-deepen-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-017）：** 撰写「深化：权限审批与沙箱实战手册：GitHub Copilot ×…」时引用未标版本的二手资料或模型自造参数，替代 GitHub Copilot 文档（D04-deepen-017）；**纠正：** 回到 D04-deepen-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-017）：** 推进「深化：权限审批与沙箱实战手册：GitHub Copilot ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-017）；**纠正：** 对 D04-deepen-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-017）：** 交付「深化：权限审批与沙箱实战手册：GitHub Copilot ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-017）；**纠正：** 为 D04-deepen-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-017）

- [ ] 已写明「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流…」的范围、禁止项与完成定义（D04-deepen-017）
- [ ] 已核对 GitHub Copilot 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- [ ] 已确认关键参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中… 与 GitHub Copilot（IDE 编码助手 / 订阅服务… 实际版本一致（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- [ ] 已为企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 准备失败注入或反例检查（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）

## 延伸页面（D04-deepen-017）

- 基础页：[r04-017-tool-04-permission-sandbox.md](r04-017-tool-04-permission-sandbox.md)
- 同模块关联：[r04-deepen-072-tool-15-permission-sandbox-data-terms-recheck.md](r04-deepen-072-tool-15-permission-sandbox-data-terms-recheck.md)（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）

## 来源与核验日期（D04-deepen-017）

以下来源用于「深化：权限审批与沙箱实战手册：GitHub Copilot…」口径核对（记录 D04-deepen-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）（补充：见「深化：权限审批与沙箱实战手册：GitHub Copilot × 过流/过温保护状态机——团队准入评分卡」）

---

**上一篇**：[GitHub Copilot 配置与规则文件实战：模拟前端项目落地——跨工具同任务对照](./r04-deepen-016-tool-04-config-rule-same-task-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 配置实录：非交互批量与多文件补丁实战（DAC 波形）——配置](./r04-deepen-018-tool-04-noninteractive-multifile-config-conflict.md)
