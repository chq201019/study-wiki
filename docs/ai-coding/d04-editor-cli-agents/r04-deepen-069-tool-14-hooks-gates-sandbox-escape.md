---
title: "深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-069-tool-14-hooks-gates.md"
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查

这是一页可以照着执行的「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-deepen-069：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：在上电时序与低功耗唤醒任务中核…（D04-deepen-069）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-deepen-069 |
| 主题焦点 | 沙箱逃逸检查：对象 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-069 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-deepen-069 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-deepen-069 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-069 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-069） · 记录 D04-deepen-069 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-069 |

## 数据与来源事实（D04-deepen-069）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：在上电时序与低功耗唤醒任务中核…（D04-deepen-069）

「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness)…」的讨论对象是 dsh (DeepSeek Harness)（终端 / Web /…，验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

从风险控制看，按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 必须前置检查；同时要防止 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。

对 tool-14-hooks-gates-sandbox-escape 的后续维护：关注 DeepSeek 开放平台文档的版本更新与条款变化，定期检查按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-069）。

## 方法要点（8 条）（D04-deepen-069）

1. **范围与完成定义。** 「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness)…」的第一项约束是写清目标与禁止项：只围绕沙箱逃逸检查：对象 dsh (DeepSeek Harness) 的hooks… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-deepen-069 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战与…。
2. **输入证据与上下文。** 为「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness)…」准备证据索引时，先列 DeepSeek 开放平台文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-14-hooks-gates-sandbox-escape，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 核对复位值与写后读回（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。核验口径 D04-deepen-069：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`npm i -g @deepseek-ai/dsh（包名以官方为准）` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。步骤记录 D04-deepen-069：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness)…」的验收把在上电时序与低功耗唤醒项目运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 并保存版本… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-069）。通过标准（D04-deepen-069）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 最常见失误是把按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 当成小问题跳过，结果在 dsh (DeepSeek Harness)（终端 / Web / headless… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。反例记录（D04-deepen-069）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。边界记录（D04-deepen-069）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 dsh (DeepSeek Harness) 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。复查安排（D04-deepen-069）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。

### hooks 自定义命令与门禁实战实操示例：dsh (DeepSeek Harness)（D04-deepen-069）

```bash
# 记录 D04-deepen-069｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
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

### 选型判定矩阵（D04-deepen-069）

| 维度 | 「深化：在上电时序与低功耗唤醒任务中核验 dsh…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-deepen-069 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：在上电时序与低功耗唤醒任务中核验…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：深化：在上电时序与低功耗唤醒任务中核…（D04-deepen-069）

| 检查维度 | 「深化：在上电时序与低功耗唤醒任务中核验 dsh…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-069） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-069） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-069） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-deepen-069 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-069 |

## 常见误区（D04-deepen-069）

1. **误区（D04-deepen-069）：** 在「深化：在上电时序与低功耗唤醒任务中核验 dsh…」中把「沙箱逃逸检查：对象 dsh (DeepSeek Harness)…」当口号，没有写成可执行验收标准（D04-deepen-069）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-deepen-069）：** 处理「深化：在上电时序与低功耗唤醒任务中核验 dsh…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-deepen-069）；**纠正：** 为 D04-deepen-069 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-069）：** 撰写「深化：在上电时序与低功耗唤醒任务中核验 dsh…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-deepen-069）；**纠正：** 回到 D04-deepen-069 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-069）：** 推进「深化：在上电时序与低功耗唤醒任务中核验 dsh…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-069）；**纠正：** 对 D04-deepen-069 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-069）：** 交付「深化：在上电时序与低功耗唤醒任务中核验 dsh…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-069）；**纠正：** 为 D04-deepen-069 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-069）

- [ ] 已写明「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek…」的范围、禁止项与完成定义（D04-deepen-069）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

## 关联阅读（D04-deepen-069）

- 基础页：[r04-069-tool-14-hooks-gates.md](r04-069-tool-14-hooks-gates.md)
- 同模块关联：[r04-deepen-023-tool-05-noninteractive-multifile-upgrade-behavior.md](r04-deepen-023-tool-05-noninteractive-multifile-upgrade-behavior.md)（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-069）

以下来源用于「深化：在上电时序与低功耗唤醒任务中核验 dsh…」口径核对（记录 D04-deepen-069），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-069）（补充：见「深化：在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

---

**上一篇**：[dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC](./r04-deepen-068-tool-14-noninteractive-multifile-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采](./r04-deepen-070-tool-14-team-cost-migration-drill.md)
