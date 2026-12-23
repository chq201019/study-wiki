---
title: "深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 Continue 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-057-tool-12-permission-sandbox.md"
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查

面对「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「沙箱逃逸检查：对象 Continue 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单」展开。本页记录 D04-deepen-057：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景事实卡：深化：权限审批与沙箱实战手册…（D04-deepen-057）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D04-deepen-057 |
| 主题焦点 | 沙箱逃逸检查：对象 Continue 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-057 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目…；计费口径：开源免费（Apache-2.0）… · 记录 D04-deepen-057 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（continuedev/continue 仓库为准）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。；上下文：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat… · 记录 D04-deepen-057 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-057 |
| 验收指标 | 逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-057） · 记录 D04-deepen-057 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-057 |

## 10 条具体事实（D04-deepen-057）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI…（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/`（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-057）

「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」的讨论对象是 Continue（IDE 插件与 CLI 配置框架 · Continue），验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

若要把本页 tool-12-permission-sandbox-sandbox-escape 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…… 与配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue…… 的检查仍然有效，再更新来源日期与适用版本（D04-deepen-057）。

记录 D04-deepen-057 的复核提示：把 Continue 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及沙箱逃逸检查：对象 Continue 的权限审批与沙箱实战，补权限实测、失败回退… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-12-permission-sandbox-sandbox-escape。

## 落地步骤要点（D04-deepen-057）

1. **范围与完成定义。** 处理「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」时先把完成定义落成可执行条件：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Continue 的权限审批与沙箱实战与锂电池充电与保护项目落地，不顺手重构无关模块。记录 D04-deepen-057 的对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），范围为 Continue 的权限审批与沙箱实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 为「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」准备证据索引时，先列 Continue 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-12-permission-sandbox-sandbox-escape，来源锚点 Continue 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：Apache-2.0 开源（continuedev/continue 仓库为准）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 与版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。核验口径 D04-deepen-057：参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`侧栏打开 Continue` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-deepen-057：基线命令侧栏打开 Continue，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」的通过标准不是“能跑”，而是逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-057）：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 反例排查从配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Continue 文档核对版本（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。反例记录（D04-deepen-057）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。边界记录（D04-deepen-057）：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub……；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。复查安排（D04-deepen-057）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）。

### 权限审批与沙箱实战实操示例：Continue（D04-deepen-057）

```bash
# 记录 D04-deepen-057｜工具：Continue｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
侧栏打开 Continue
# 2) 记录权限/沙箱事实：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-057-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-057.log
# 官方来源：https://docs.continue.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-057）

| 维度 | 「深化：权限审批与沙箱实战手册：Continue…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Continue（IDE 插件与 CLI 配置框架 · Continue） | 适用版本 2026-12 当前版本；记录 D04-deepen-057 |
| 权限与审批 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册…） | 迁移清单与回滚提交 |

## 验收判定表：深化：权限审批与沙箱实战手册…（D04-deepen-057）

| 检查维度 | 「深化：权限审批与沙箱实战手册：Continue ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-057） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-057） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-057） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… | 反例、日志或测试用例 | 记录 D04-deepen-057 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-057 |

## 常见误区（D04-deepen-057）

1. **误区（D04-deepen-057）：** 在「深化：权限审批与沙箱实战手册：Continue ×…」中把「沙箱逃逸检查：对象 Continue 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-057）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-057）：** 处理「深化：权限审批与沙箱实战手册：Continue ×…」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D04-deepen-057）；**纠正：** 为 D04-deepen-057 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-057）：** 撰写「深化：权限审批与沙箱实战手册：Continue ×…」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D04-deepen-057）；**纠正：** 回到 D04-deepen-057 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-057）：** 推进「深化：权限审批与沙箱实战手册：Continue ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-057）；**纠正：** 对 D04-deepen-057 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-057）：** 交付「深化：权限审批与沙箱实战手册：Continue ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-057）；**纠正：** 为 D04-deepen-057 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-057）

- [ ] 已写明「深化：权限审批与沙箱实战手册：Continue ×…」的范围、禁止项与完成定义（D04-deepen-057）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）

## 延伸页面（D04-deepen-057）

- 基础页：[r04-057-tool-12-permission-sandbox.md](r04-057-tool-12-permission-sandbox.md)
- 同模块关联：[r04-deepen-090-tool-18-team-cost-config-conflict.md](r04-deepen-090-tool-18-team-cost-config-conflict.md)（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-057）

以下来源用于「深化：权限审批与沙箱实战手册：Continue ×…」口径核对（记录 D04-deepen-057），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-057）（补充：见「深化：权限审批与沙箱实战手册：Continue × 锂电池充电与保护——沙箱逃逸检查」）

---

**上一篇**：[Continue 配置与规则文件实战：Buck 电源树项目落地——多文件冲突复盘](./r04-deepen-056-tool-12-config-rule-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 配置实录：非交互批量与多文件补丁实战（电量计均衡）——迁移退出演练](./r04-deepen-058-tool-12-noninteractive-multifile-migration-drill.md)
