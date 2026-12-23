---
title: "在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战"
description: "围绕 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战

面对「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战（工具调用前后检查…」展开。本页记录 D04-new-069：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 场景锚点与输入事实：在上电时序与低功耗唤醒任务中核验…（D04-new-069）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-new-069 |
| 主题焦点 | 围绕 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务… · 记录 D04-new-069 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-new-069 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-new-069 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-069 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-069） · 记录 D04-new-069 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-069 |

## 具体事实（10 项）（D04-new-069）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在上电时序与低功耗唤醒任务中核验…（D04-new-069）

「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks…」面向需要交付结果的读者：读完应能说清对象 dsh (DeepSeek Harness)（终端 / Web /…、关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 与如何证明结果正确。

团队复用时，把 tool-14-hooks-gates 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……、DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 与成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…，避免同类问题在 dsh (DeepSeek Harness)（终端 / Web /… 上重复出现。

记录 D04-new-069 的复核提示：把 DeepSeek 开放平台文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-14-hooks-gates。

## 关键要点（8 条）（D04-new-069）

1. **范围与完成定义。** 在「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks…」开始前固定范围：对象是 dsh (DeepSeek Harness)（终端 / Web / headless…，验收以「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-069 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战与…。
2. **输入证据与上下文。** 把 DeepSeek 开放平台文档的官方章节与本地命令输出放在同一证据目录，按 dsh (DeepSeek Harness)（终端 / Web / headless… 的版本过滤；与围绕 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-14-hooks-gates，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 与版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-069：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks…」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`npm i -g @deepseek-ai/dsh（包名以官方为准）` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-new-069：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 dsh (DeepSeek Harness) 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。通过标准（D04-new-069）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 反例排查从 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 DeepSeek 开放平台文档核对版本（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-069）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-069）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-069）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：dsh (DeepSeek Harness)（D04-new-069）

```bash
# 记录 D04-new-069｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 核对版本与 hooks/自定义命令入口
npm i -g @deepseek-ai/dsh（包名以官方为准）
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
# 3) 记录角色/权限事实：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。
# 官方来源：https://api-docs.deepseek.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-069）

| 维度 | 「在上电时序与低功耗唤醒任务中核验 dsh…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-new-069 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在上电时序与低功耗唤醒任务中核验 dsh…） | 迁移清单与回滚提交 |

## 核对矩阵：在上电时序与低功耗唤醒任务中核验…（D04-new-069）

| 检查维度 | 「在上电时序与低功耗唤醒任务中核验 dsh…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-069） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-069） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-069） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-new-069 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-069 |

## 反例与修正（D04-new-069）

1. **误区（D04-new-069）：** 在「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」中把「围绕 dsh (DeepSeek Harness) 的hooks…」当口号，没有写成可执行验收标准（D04-new-069）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-069）：** 处理「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-new-069）；**纠正：** 为 D04-new-069 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-069）：** 撰写「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-new-069）；**纠正：** 回到 D04-new-069 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-069）：** 推进「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-069）；**纠正：** 对 D04-new-069 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-069）：** 交付「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-069）；**纠正：** 为 D04-new-069 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-069）

- [ ] 已写明「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness…」的范围、禁止项与完成定义（D04-new-069）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）

## 延伸阅读（D04-new-069）

- 配套深化页：[r04-deepen-069-tool-14-hooks-gates-sandbox-escape.md](r04-deepen-069-tool-14-hooks-gates-sandbox-escape.md)
- 同模块关联：[r04-014-tool-03-hooks-gates.md](r04-014-tool-03-hooks-gates.md)（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-069）

以下来源用于「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」口径核对（记录 D04-new-069），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-069）（补充：见「在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形](./r04-068-tool-14-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准](./r04-070-tool-14-team-cost.md)
