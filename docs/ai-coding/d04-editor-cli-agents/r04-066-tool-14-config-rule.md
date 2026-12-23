---
title: "dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地"
description: "围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务运放/电桥模拟前端任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "analog-frontend"]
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

# dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地

本页处理「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」中的具体环节——「围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-new-066：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 场景锚点与输入事实：dsh (DeepSeek…（D04-new-066）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-new-066 |
| 主题焦点 | 围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务运放/电桥模拟前端任务 · 记录 D04-new-066 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-new-066 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-new-066 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-066 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-066） · 记录 D04-new-066 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-066 |

## 具体事实（10 项）（D04-new-066）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景运放/电桥模拟前端：STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）

## 场景拆解与适用边界：dsh (DeepSeek…（D04-new-066）

面对「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件…」展开。

若要把本页 tool-14-config-rule 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 与 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 的检查仍然有效，再更新来源日期与适用版本（D04-new-066）。

场景补充（tool-14-config-rule）：对象为 dsh (DeepSeek Harness)（终端 / Web /…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量… 记录（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。

## 关键要点（8 条）（D04-new-066）

1. **范围与完成定义。** 处理「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」时先把完成定义落成可执行条件：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；改动范围限定在 dsh (DeepSeek Harness) 的配置与规则文件实战与运放/电桥模拟前端…，不顺手重构无关模块。记录 D04-new-066 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的配置与规则文件实战与运放/电桥模拟前端…。
2. **输入证据与上下文。** 上下文从 DeepSeek 开放平台文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件… 直接相关的行号窗口。本页输入标识 tool-14-config-rule，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 核对复位值与写后读回（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。核验口径 D04-new-066：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」时先把围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-new-066：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」的验收把在运放/电桥模拟前端项目运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 并保存版本、配置… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-066）。通过标准（D04-new-066）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。
6. **失败模式与纠偏。** 反例排查从 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 DeepSeek 开放平台文档核对版本（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。反例记录（D04-new-066）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-066）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。
8. **归档复查与迁移。** 交付后写清「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」的适用边界、围绕 dsh (DeepSeek Harness) 的配置与规则文件实战（安装、项目规则文件… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-066）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。

### 配置与规则文件实战实操示例：dsh (DeepSeek Harness)（D04-new-066）

```bash
# 记录 D04-new-066｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
npm i -g @deepseek-ai/dsh（包名以官方为准）
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## 运放/电桥模拟前端 任务规则（D04-new-066）
- 先读规格与官方手册：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-066.log
# 官方来源：https://api-docs.deepseek.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-066）

| 维度 | 「dsh (DeepSeek Harness)…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-new-066 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（dsh (DeepSeek Harness)…） | 迁移清单与回滚提交 |

## 核对矩阵：dsh (DeepSeek…（D04-new-066）

| 检查维度 | 「dsh (DeepSeek Harness)…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-066） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-066） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-066） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-new-066 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-066 |

## 反模式提醒（D04-new-066）

1. **误区（D04-new-066）：** 在「dsh (DeepSeek Harness) 配置与规则文件实战…」中把「围绕 dsh (DeepSeek Harness) 的配置与规则文件实战…」当口号，没有写成可执行验收标准（D04-new-066）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-066）：** 处理「dsh (DeepSeek Harness) 配置与规则文件实战…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-new-066）；**纠正：** 为 D04-new-066 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-066）：** 撰写「dsh (DeepSeek Harness) 配置与规则文件实战…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-new-066）；**纠正：** 回到 D04-new-066 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-066）：** 推进「dsh (DeepSeek Harness) 配置与规则文件实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-066）；**纠正：** 对 D04-new-066 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-066）：** 交付「dsh (DeepSeek Harness) 配置与规则文件实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-066）；**纠正：** 为 D04-new-066 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-066）

- [ ] 已写明「dsh (DeepSeek Harness) 配置与规则文件实战…」的范围、禁止项与完成定义（D04-new-066）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）

## 延伸阅读（D04-new-066）

- 配套深化页：[r04-deepen-066-tool-14-config-rule-config-conflict.md](r04-deepen-066-tool-14-config-rule-config-conflict.md)
- 同模块关联：[r04-005-tool-01-team-cost.md](r04-005-tool-01-team-cost.md)（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）

## 来源与核验日期（D04-new-066）

以下来源用于「dsh (DeepSeek Harness)…」口径核对（记录 D04-new-066），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-066）（补充：见「dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地」）

---

**上一篇**：[opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例](./r04-065-tool-13-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机](./r04-067-tool-14-permission-sandbox.md)
