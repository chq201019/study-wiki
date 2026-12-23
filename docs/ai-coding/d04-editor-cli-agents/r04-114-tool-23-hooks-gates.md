---
title: "在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 （核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "avante.nvim · https://github.com/yetone/avante.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CodeCompanion.nvim · https://github.com/olimorris/codecompanion.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战

「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」面向需要交付结果的读者：读完应能说清对象 Neovim AI 插件（avante.nvim / CodeCompanion）…、关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk… 与如何证明结果正确。本页记录 D04-new-114：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位…」，核验日期 2026-12-16。

## 本页信息卡：在过流/过温保护状态机任务中核验…（D04-new-114）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源… · 记录 D04-new-114 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱… · 记录 D04-new-114 |
| 关键参数/锚点 | 版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；计费口径：插件开源免费（Apache-2.0/MIT… · 记录 D04-new-114 |
| 寄存器/事实/环境 | 许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；上下文：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算… · 记录 D04-new-114 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-114 |
| 验收指标 | 逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… · 记录 D04-new-114 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-114 |

## 可核验事实清单（10 项）（D04-new-114）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-new-114）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在过流/过温保护状态机任务中核验…（D04-new-114）

用「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim /…」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 tool-23-hooks-gates 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 的寄存器、时序或电气参数必须回到 avante.nvim 核对并标注验证方式（D04-new-114）。

若本页 tool-23-hooks-gates 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 avante.nvim 核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-new-114 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D04-new-114）

1. **范围与完成定义。** 面向「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim /…」，先签任务卡再动手：完成条件为逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…，禁止修改与 Neovim AI 插件（avante.nvim / CodeCompanion）… 无关的文件、配置与依赖。记录 D04-new-114 的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）…，范围为 Neovim AI 插件（avante.nvim / CodeCompanion）…。
2. **输入证据与上下文。** 整理「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim /…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…，按需层只给与版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。本页输入标识 tool-23-hooks-gates，来源锚点 avante.nvim，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：开源插件生态，许可证随插件仓库；无统一商业订阅（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 核对复位值与写后读回（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-114：参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；手册依据 2026-12 社区当前稳定提交；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。步骤记录 D04-new-114：基线命令 avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 Neovim AI 插件（avante.nvim / CodeCompanion） 事实卡九项字段（价格/许可/数据/限制/平台…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。通过标准（D04-new-114）：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim /…」的风险清单至少包含编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-new-114）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-114）：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API……；成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-114）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 社区当前稳定提交；核验日期：2026-12-16（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：Neovim AI 插件（avante.nvim…（D04-new-114）

```bash
# 记录 D04-new-114｜工具：Neovim AI 插件（avante.nvim / CodeCompanion）｜适用版本：2026-12 社区当前稳定提交
# 1) 核对版本与 hooks/自定义命令入口
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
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
# 3) 记录角色/权限事实：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。
# 官方来源：https://github.com/yetone/avante.nvim（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-114）

| 维度 | 「在过流/过温保护状态机任务中核验 Neovim…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… | 适用版本 2026-12 社区当前稳定提交；记录 D04-new-114 |
| 权限与审批 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| 审批/配置/日志证据 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在过流/过温保护状态机任务中核验…） | 迁移清单与回滚提交 |

## 检查维度对照：在过流/过温保护状态机任务中核验…（D04-new-114）

| 检查维度 | 「在过流/过温保护状态机任务中核验 Neovim AI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-114） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-114） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-114） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D04-new-114 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-114 |

## 常见误区（D04-new-114）

1. **误区（D04-new-114）：** 在「在过流/过温保护状态机任务中核验 Neovim AI 插件…」中把「围绕 Neovim AI 插件（avante.nvim /…」当口号，没有写成可执行验收标准（D04-new-114）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Neovim AI 插件（avante.nvim /…，留档输出与未覆盖边界。
2. **误区（D04-new-114）：** 处理「在过流/过温保护状态机任务中核验 Neovim AI 插件…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D04-new-114）；**纠正：** 为 D04-new-114 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-114）：** 撰写「在过流/过温保护状态机任务中核验 Neovim AI 插件…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D04-new-114）；**纠正：** 回到 D04-new-114 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-114）：** 推进「在过流/过温保护状态机任务中核验 Neovim AI 插件…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-114）；**纠正：** 对 D04-new-114 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-114）：** 交付「在过流/过温保护状态机任务中核验 Neovim AI 插件…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-114）；**纠正：** 为 D04-new-114 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-114）

- [ ] 已写明「在过流/过温保护状态机任务中核验 Neovim AI 插件…」的范围、禁止项与完成定义（D04-new-114）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）

## 深化与延伸（D04-new-114）

- 同模块关联：[r04-035-tool-07-team-cost.md](r04-035-tool-07-team-cost.md)（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-114）

以下来源用于「在过流/过温保护状态机任务中核验 Neovim AI 插件…」口径核对（记录 D04-new-114），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-114）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-114）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-114）（补充：见「在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / CodeCompanion） 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非](./r04-113-tool-23-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本](./r04-115-tool-23-team-cost.md)
