---
title: "Continue 配置与规则文件实战：Buck 电源树项目落地"
description: "围绕 Continue 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 Buck/LDO 电源树与纹波任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 配置与规则文件实战：Buck 电源树项目落地

这是一页可以照着执行的「Continue 配置与规则文件实战：Buck 电源树项目落地」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-new-056：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 输入与约束锚点：Continue 配置与规则文件实战…（D04-new-056）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D04-new-056 |
| 主题焦点 | 围绕 Continue 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 Buck/LDO 电源树与纹波任务 · 记录 D04-new-056 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目…；计费口径：开源免费（Apache-2.0）… · 记录 D04-new-056 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（continuedev/continue 仓库为准）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。；上下文：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat… · 记录 D04-new-056 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-056 |
| 验收指标 | 逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-056） · 记录 D04-new-056 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-056 |

## 事实与参数记录（D04-new-056）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI…（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/`（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 9：** 补充配置事实：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）

## 场景拆解与适用边界：Continue 配置与规则文件实战…（D04-new-056）

把「Continue 配置与规则文件实战：Buck 电源树项目落地」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

本页 tool-12-config-rule 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Continue 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的寄存器、时序或电气参数必须回到 Continue 文档核对并标注验证方式（D04-new-056）。

场景补充（tool-12-config-rule）：对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量… 记录（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。

## 操作要点（8 条）（D04-new-056）

1. **范围与完成定义。** 在「Continue 配置与规则文件实战：Buck 电源树项目落地」开始前固定范围：对象是 Continue（IDE 插件与 CLI 配置框架 · Continue），验收以「逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-056 的对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），范围为 Continue 的配置与规则文件实战与 Buck/LDO 电源树与纹波项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Continue 文档，并附许可：Apache-2.0 开源（continuedev/continue 仓库为准）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。本页输入标识 tool-12-config-rule，来源锚点 Continue 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；寄存器/配置项按许可：Apache-2.0 开源（continuedev/continue 仓库为准）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。核验口径 D04-new-056：参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「Continue 配置与规则文件实战：Buck 电源树项目落地」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`侧栏打开 Continue` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-new-056：基线命令侧栏打开 Continue，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 Continue 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-056），并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。通过标准（D04-new-056）：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。
6. **失败模式与纠偏。** 反例排查从配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Continue 文档核对版本（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。反例记录（D04-new-056）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。边界记录（D04-new-056）：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub……；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量…（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。复查安排（D04-new-056）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）。

### 配置与规则文件实战实操示例：Continue（D04-new-056）

```bash
# 记录 D04-new-056｜工具：Continue｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
侧栏打开 Continue
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## Buck/LDO 电源树与纹波 任务规则（D04-new-056）
- 先读规格与官方手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-056.log
# 官方来源：https://docs.continue.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-056）

| 维度 | 「Continue 配置与规则文件实战：Buck…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Continue（IDE 插件与 CLI 配置框架 · Continue） | 适用版本 2026-12 当前版本；记录 D04-new-056 |
| 权限与审批 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Continue 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 记录与判定表：Continue 配置与规则文件实战…（D04-new-056）

| 检查维度 | 「Continue 配置与规则文件实战：Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-056） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-056） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-056） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… | 反例、日志或测试用例 | 记录 D04-new-056 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-056 |

## 失败样例（D04-new-056）

1. **误区（D04-new-056）：** 在「Continue 配置与规则文件实战：Buck 电源树项目落地」中把「围绕 Continue 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-056）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-056）：** 处理「Continue 配置与规则文件实战：Buck 电源树项目落地」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D04-new-056）；**纠正：** 为 D04-new-056 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-056）：** 撰写「Continue 配置与规则文件实战：Buck 电源树项目落地」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D04-new-056）；**纠正：** 回到 D04-new-056 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-056）：** 推进「Continue 配置与规则文件实战：Buck 电源树项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-056）；**纠正：** 对 D04-new-056 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-056）：** 交付「Continue 配置与规则文件实战：Buck 电源树项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-056）；**纠正：** 为 D04-new-056 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-new-056）

- [ ] 已写明「Continue 配置与规则文件实战：Buck 电源树项目落地」的范围、禁止项与完成定义（D04-new-056）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）

## 相关条目（D04-new-056）

- 配套深化页：[r04-deepen-056-tool-12-config-rule-multifile-conflict.md](r04-deepen-056-tool-12-config-rule-multifile-conflict.md)
- 同模块关联：[r04-090-tool-18-team-cost.md](r04-090-tool-18-team-cost.md)（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）

## 来源与核验日期（D04-new-056）

以下来源用于「Continue 配置与规则文件实战：Buck…」口径核对（记录 D04-new-056），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-056）（补充：见「Continue 配置与规则文件实战：Buck 电源树项目落地」）

---

**上一篇**：[Aider 团队策略成本与退出实战拆分与验收：电量计均衡案例](./r04-055-tool-11-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Continue × 锂电池充电与保护](./r04-057-tool-12-permission-sandbox.md)
