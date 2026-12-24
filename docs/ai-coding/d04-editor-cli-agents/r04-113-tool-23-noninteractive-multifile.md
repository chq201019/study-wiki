---
title: "Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一 diff、多文件冲突与回滚）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "analog-frontend"]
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

# Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）

这是一页可以照着执行的「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-new-113：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位…」，核验日期 2026-12-16。

## 本页事实锚点：Neovim AI 插件…（D04-new-113）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源… · 记录 D04-new-113 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的非交互批量与多文件补丁实战（命令行参数、超时预算、统一 diff、多文件冲突与回滚）：真实版本配置、命令、权限边界、沙箱… · 记录 D04-new-113 |
| 关键参数/锚点 | 版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；计费口径：插件开源免费（Apache-2.0/MIT… · 记录 D04-new-113 |
| 寄存器/事实/环境 | 许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；上下文：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算… · 记录 D04-new-113 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-113 |
| 验收指标 | 逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… · 记录 D04-new-113 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-113 |

## 可核验事实清单（D04-new-113）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- **事实 9：** 补充配置事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理；场景运放/电桥模拟前端：STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准（D04-new-113）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）

## 场景拆解与适用边界：Neovim AI 插件…（D04-new-113）

「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录…」不假设读者已记住手册细节，因此把对象 Neovim AI 插件（avante.nvim / CodeCompanion… 的关键寄存器/命令、来源版本与失败样例都写在本页。

本页 tool-23-noninteractive-multifile 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 的寄存器、时序或电气参数必须回到 avante.nvim 核对并标注验证方式（D04-new-113）。

页面 D04-new-113 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 928/4095、Vref 3300 mV → 747 mV；周期 2024 tick、占空比 318‰ → 比较值 644；424 mA 经 34 mΩ 检流 → 144 mV；输入 3324 token、输出 724 token 按 0.30/1.20 美元每百万 token 估算 \$0.001866。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。

## 核心操作要点（D04-new-113）

1. **范围与完成定义。** 处理「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录…」时先把完成定义落成可执行条件：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；改动范围限定在 Neovim AI 插件（avante.nvim / CodeCompanion）…，不顺手重构无关模块。记录 D04-new-113 的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）…，范围为 Neovim AI 插件（avante.nvim / CodeCompanion）…。
2. **输入证据与上下文。** 整理「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…，按需层只给与版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。本页输入标识 tool-23-noninteractive-multifile，来源锚点 avante.nvim，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录…」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-113：参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；手册依据 2026-12 社区当前稳定提交；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。步骤记录 D04-new-113：基线命令 avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 Neovim AI 插件（avante.nvim / CodeCompanion） 事实卡九项字段（价格/许可/数据/限制/平台…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。通过标准（D04-new-113）：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。
6. **失败模式与纠偏。** 「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录…」的风险清单至少包含编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-new-113）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。边界记录（D04-new-113）：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API……；成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。复查安排（D04-new-113）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 社区当前稳定提交；核验日期：2026-12-16（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。

### 非交互批量与多文件补丁实战实操示例：Neovim AI 插件（avante.nvim…（D04-new-113）

```bash
# 记录 D04-new-113｜工具：Neovim AI 插件（avante.nvim / CodeCompanion）｜适用版本：2026-12 社区当前稳定提交
# 1) 核对版本与非交互命令行入口
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
# 2) 限定任务目录与超时，生成补丁后由人工审查
mkdir -p /tmp/r04_D04-new-113 && cp -a . /tmp/r04_D04-new-113/work
# 工具命令示例：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat、:CodeCompanionActions；配置用…
# 3) 仅接受显式文件范围的 diff，检查空白与越界文件
git diff --stat && git diff --check
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-113.log
# 4) 失败时回滚到基线提交，保留失败日志与退出码
# git reset --hard HEAD
# 官方来源：https://github.com/yetone/avante.nvim（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-113）

| 维度 | 「Neovim AI 插件（avante.nvim…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… | 适用版本 2026-12 社区当前稳定提交；记录 D04-new-113 |
| 权限与审批 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| 审批/配置/日志证据 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Neovim AI 插件（avante.nv…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：Neovim AI 插件…（D04-new-113）

| 检查维度 | 「Neovim AI 插件（avante.nvim /…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-113） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-113） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-113） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D04-new-113 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-113 |

## 误区与纠正（D04-new-113）

1. **误区（D04-new-113）：** 在「Neovim AI 插件（avante.nvim /…」中把「围绕 Neovim AI 插件（avante.nvim /…」当口号，没有写成可执行验收标准（D04-new-113）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Neovim AI 插件（avante.nvim /…，留档输出与未覆盖边界（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。
2. **误区（D04-new-113）：** 处理「Neovim AI 插件（avante.nvim /…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D04-new-113）；**纠正：** 为 D04-new-113 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-113）：** 撰写「Neovim AI 插件（avante.nvim /…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D04-new-113）；**纠正：** 回到 D04-new-113 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-113）：** 推进「Neovim AI 插件（avante.nvim /…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-113）；**纠正：** 对 D04-new-113 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-113）：** 交付「Neovim AI 插件（avante.nvim /…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-113）；**纠正：** 为 D04-new-113 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-new-113）

- [ ] 已写明「Neovim AI 插件（avante.nvim /…」的范围、禁止项与完成定义（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已确认关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）

## 关联页面（D04-new-113）

- 同模块关联：[r04-032-tool-07-permission-sandbox.md](r04-032-tool-07-permission-sandbox.md)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）

## 来源与核验日期（D04-new-113）

以下来源用于「Neovim AI 插件（avante.nvim /…」口径核对（记录 D04-new-113），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-113）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-113）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-113）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非交互批量与多文件补丁实战（模拟前端）」）

---

**上一篇**：[权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompa](./r04-112-tool-23-permission-sandbox.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / Code](./r04-114-tool-23-hooks-gates.md)
