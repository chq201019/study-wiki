---
title: "在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战"
description: "围绕 GitHub Copilot 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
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

# 在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战

面对「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 GitHub Copilot 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截…」展开。本页记录 D04-new-019：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：在上电时序与低功耗唤醒任务中核验…（D04-new-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub / Microsoft） · 记录 D04-new-019 |
| 主题焦点 | 围绕 GitHub Copilot 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务 · 记录 D04-new-019 |
| 关键参数/锚点 | 版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest…；计费口径：Free… · 记录 D04-new-019 |
| 寄存器/事实/环境 | 许可：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。；权限：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认…；上下文：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持… · 记录 D04-new-019 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-019 |
| 验收指标 | 逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-019） · 记录 D04-new-019 |
| 适用版本/核验日期 | 2026-12 当前订阅与插件版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-019 |

## 数据与来源事实（D04-new-019）

- **事实 1：** 工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google…（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：GitHub Copilot 文档 https://docs.github.com/en/copilot；核验日期 2026-12-16（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在上电时序与低功耗唤醒任务中核验…（D04-new-019）

用「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks…」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 tool-04-hooks-gates 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 GitHub Copilot 的hooks 自定义命令与门禁实战（工具调用前后检查… 的寄存器、时序或电气参数必须回到 GitHub Copilot 文档核对并标注验证方式（D04-new-019）。

场景补充（tool-04-hooks-gates）：对象为 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub…，当前核验版本与日期是 2026-12 当前订阅与插件版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量… 记录（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。

## 方法要点（8 条）（D04-new-019）

1. **范围与完成定义。** 把「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks…」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D04-new-019 的对象为 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /…，范围为 GitHub Copilot 的hooks 自定义命令与门禁实战与上电时序与低功耗唤醒…。
2. **输入证据与上下文。** 把 GitHub Copilot 文档的官方章节与本地命令输出放在同一证据目录，按 GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /… 的版本过滤；与围绕 GitHub Copilot 的hooks 自定义命令与门禁实战（工具调用前后检查… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-04-hooks-gates，来源锚点 GitHub Copilot 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks…」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-019：参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联…；手册依据 2026-12 当前订阅与插件版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 记录基线，再实施与围绕 GitHub Copilot 的hooks 自定义命令与门禁实战（工具调用前后检查… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-019：基线命令 VS Code 中 Ctrl+Alt+I 打开 Chat，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-019），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。通过标准（D04-new-019）：逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-019）：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令…；次级风险代码片段与提示按 GitHub Copilot 信任中心条款处理；Business……（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 成本口径按计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-019）：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise……；成本口径计费口径：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约…；按任务记录调用量…（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-019） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-019）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前订阅与插件版本；核验日期：2026-12-16（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：GitHub Copilot（D04-new-019）

```bash
# 记录 D04-new-019｜工具：GitHub Copilot｜适用版本：2026-12 当前订阅与插件版本
# 1) 核对版本与 hooks/自定义命令入口
VS Code 中 Ctrl+Alt+I 打开 Chat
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
# 3) 记录角色/权限事实：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。
# 官方来源：https://docs.github.com/en/copilot（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-019）

| 维度 | 「在上电时序与低功耗唤醒任务中核验 GitHub…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | GitHub Copilot（IDE 编码助手 / 订阅服务 · GitHub /… | 适用版本 2026-12 当前订阅与插件版本；记录 D04-new-019 |
| 权限与审批 | 企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认… | 审批/配置/日志证据 |
| 成本与配额 | Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在上电时序与低功耗唤醒任务中核验…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：在上电时序与低功耗唤醒任务中核验…（D04-new-019）

| 检查维度 | 「在上电时序与低功耗唤醒任务中核验 GitHub…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-019） |
| 事实来源 | 是否标注 GitHub Copilot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-019） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-019） |
| 风险样例 | 是否覆盖企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除… | 反例、日志或测试用例 | 记录 D04-new-019 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-019 |

## 失败样例（D04-new-019）

1. **误区（D04-new-019）：** 在「在上电时序与低功耗唤醒任务中核验 GitHub Copilot…」中把「围绕 GitHub Copilot 的hooks 自定义命令与门禁实战…」当口号，没有写成可执行验收标准（D04-new-019）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 GitHub Copilot 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-019）：** 处理「在上电时序与低功耗唤醒任务中核验 GitHub Copilot…」时忽略企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 的触发条件，只按顺利路径测试（D04-new-019）；**纠正：** 为 D04-new-019 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-019）：** 撰写「在上电时序与低功耗唤醒任务中核验 GitHub Copilot…」时引用未标版本的二手资料或模型自造参数，替代 GitHub Copilot 文档（D04-new-019）；**纠正：** 回到 D04-new-019 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-019）：** 推进「在上电时序与低功耗唤醒任务中核验 GitHub Copilot…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-019）；**纠正：** 对 D04-new-019 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-019）：** 交付「在上电时序与低功耗唤醒任务中核验 GitHub Copilot…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-019）；**纠正：** 为 D04-new-019 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-019）

- [ ] 已写明「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks…」的范围、禁止项与完成定义（D04-new-019）
- [ ] 已核对 GitHub Copilot 文档的版本/章节并记录核验日期 2026-12-16（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前订阅与插件版本；命令：VS Code 中… 与 GitHub Copilot（IDE 编码助手 / 订阅服务… 实际版本一致（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- [ ] 已为企业可关闭公开代码匹配建议、限制模型与 MCP 服务器… 准备失败注入或反例检查（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）

## 关联阅读（D04-new-019）

- 配套深化页：[r04-deepen-019-tool-04-hooks-gates-hooks-fault.md](r04-deepen-019-tool-04-hooks-gates-hooks-fault.md)
- 同模块关联：[r04-093-tool-19-noninteractive-multifile.md](r04-093-tool-19-noninteractive-multifile.md)（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-019）

以下来源用于「在上电时序与低功耗唤醒任务中核验 GitHub…」口径核对（记录 D04-new-019），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-019）（补充：见「在上电时序与低功耗唤醒任务中核验 GitHub Copilot 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[GitHub Copilot 配置实录：非交互批量与多文件补丁实战（DAC 波形）](./r04-018-tool-04-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 团队策略成本与退出实战拆分与验收：ADC 采样校准案例](./r04-020-tool-04-team-cost.md)
