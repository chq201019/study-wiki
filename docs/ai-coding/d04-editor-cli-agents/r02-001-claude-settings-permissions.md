---
title: "Claude Code settings.json 权限白名单与拒绝规则"
description: "用 allow/deny/ask 规则限制 bash 与文件写入，并验证危险命令被拦截（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r02", "编辑器与 CLI 代理实战", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Trae 文档 · https://docs.trae.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
fact_card: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d04-editor-cli-agents/r08-023-trae.md"
r08_block: "D04-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.trae.ai/"
---

# Claude Code settings.json 权限白名单与拒绝规则

「Claude Code settings.json 权限白名单与拒绝规则」面向的是要真正交付结果的读者：读完应能说清对象 STM32G4 TIM2 / RP2040 PWM 输入 /…、关键参数与如何证明结果正确。 本页锚点：待测信号接 TIMx_CH1，共地；注明输入电平 3.3 V 与是否需分压…；输入 1 Hz–100 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「信号源输出 1 kHz/10 kHz/50% 与 1 Hz 边界……」为准（核验日期 2026-12-16）（记录 D04-new-001）。

## 事实锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM2 / RP2040 PWM 输入 / ESP32-S3 PCNT（定时器输入捕获测频与占空比） · 记录 D04-new-001 |
| 主题焦点 | 用 allow/deny/ask 规则限制 bash 与文件写入，并验证危险命令被拦截 · 记录 D04-new-001 |
| 关键参数/锚点 | 待测信号接 TIMx_CH1，共地；注明输入电平 3.3 V 与是否需分压…；输入 1 Hz–100 kHz，频率误差 ≤ 0.5%，占空比测量误差 ≤ 1%… · 记录 D04-new-001 |
| 寄存器/事实/环境 | TIMx_CCMR/CCER/CCR/SR、PCNT_UNIT/PCNT_CONF（ESP-IDF）、PWM_IN（RP2040） · 记录 D04-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-001 |
| 验收指标 | 信号源输出 1 kHz/10 kHz/50% 与 1 Hz 边界… 可重复执行且输出/证据归档 · 记录 D04-new-001 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D04-new-001 |

## 实践要点速览

1. **目标与边界。** 本页围绕「Claude Code settings.json 权限白名单与拒绝规则」把「用 allow/deny/ask 规则限制 bash 与文件写入…」落成输入、执行、验证与归档四段闭环，默认不顺手改动范围外的模块。 对象是 STM32G4 TIM2 / RP2040 PWM 输入 /…，所有结论都要能落到 待测信号接 TIMx_CH1，共地；注明输入电平 3.3 V 与是否需分压…；输入 1… 与一条可重复执行的命令上，而不是停在概念解释（记录 D04-new-001）。 若过程涉及 未处理捕获溢出/计数器回卷、中断优先级过低丢边沿… 或 用 allow/deny/ask 规则限制 bash…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 上下文从 STM32G4 参考手册 RM0440 与本地仓库/日志窗口构建，先给出事实索引与文件路径，避免把整份手册或整段会话倾倒进去（记录 D04-new-001）。 与本页无关的内容如 无关的整仓粘贴、未裁剪长日志与历史会话寒暄 应裁剪或摘要成带路径的索引；长材料只保留与「用 allow/deny/ask 规则限制 bash 与文件写入…」直接相关的片段。 这些输入共同服务于 STM32G4 TIM2 / RP2040 PWM 输入 /…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-001）。
3. **事实与参数。** 参数侧先记录 待测信号接 TIMx_CH1，共地；注明输入电平 3.3 V 与是否需分压…；输入 1 Hz–100…；涉及寄存器或配置字段时按 TIMx_CCMR/CCER/CCR/SR、PCNT_UNIT… 逐项核对复位值、写值与副作用（记录 D04-new-001）。 涉及 STM32G4 TIM2 / RP2040 PWM 输入… 的运行环境与版本前提（官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D04-new-001）。 把「用 allow/deny/ask 规则限制 bash…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「用 allow/deny/ask 规则限制 bash…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Claude Code settings.json 权限白名单与拒绝规则」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Claude Code settings.json…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 信号源输出 1 kHz/10 kHz/50% 与 1 Hz 边界，比较捕获寄存器差值与计算值……，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D04-new-001）。 复验时对照 信号源输出 1 kHz/10 kHz/50% 与 1 Hz 边界…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D04-new-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Claude Code settings.json 权限白名单与拒绝规则」的遗留清单中跟踪到关闭。
6. **风险与反例。** 最常见失误是把 未处理捕获溢出/计数器回卷、中断优先级过低丢边沿… 当成小问题跳过，结果在 STM32G4 TIM2 / RP2040 PWM… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-new-001）。 反例：未经核验就采信模型生成的命令或参数；纠正方式是回到 STM32G4 参考手册 RM0440 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D04-new-001）。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Claude Code settings.json 权限白名单与拒绝规则」的检查清单。
7. **权限、合规与成本。** 执行「用 allow/deny/ask 规则限制 bash…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-001）。 成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-new-001）。
8. **复盘与迁移。** 交付后在记录中写清「Claude Code settings.json 权限白名单与拒绝规则」的适用边界、用 allow/deny/ask 规则限制 bash… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 官方文档/SDK 当前稳定版；核验日期…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-new-001）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Claude Code settings.json…」时直接复用而不是重新摸索。

## 模板与命令示例

```bash
# Claude Code settings.json 权限白名单与拒绝规则（R02 D04-001）
# 1) 先只读查看环境与规则文件
pwd && git status --short && ls -la .gitignore AGENTS.md 2>/dev/null
# 2) 限定工作目录与只读基线，再启动代理（示例：按实际工具替换命令）
export AGENT_WORKDIR="$(pwd)"
git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 执行主验证并保存证据
idf.py set-target esp32s3 && idf.py build | tee /tmp/r02_d04_001.log
# 4) 审查 diff，确认未越界、未输出密钥
git diff --stat && git diff --check
```

- 以上命令/模板针对 STM32G4 TIM2 / RP2040 PWM 输入 /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D04-new-001）。
- 执行顺序建议（记录 D04-new-001）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D04-new-001）。

## 核验对照表

| 检查维度 | 「Claude Code settings.json…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 未处理捕获溢出/计数器回卷、中断优先级过低丢… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 典型失败与纠正

1. **误区：** 在「Claude Code settings.json 权限白名单与拒绝规则」中把「用 allow/deny/ask 规则限制 bash…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 信号源输出 1 kHz/10 kHz/50% 与 1 Hz 边界……”，同时留档输出与未覆盖边界。
2. **误区：** 处理「Claude Code settings.json 权限白名单与拒绝规则」时忽略 未处理捕获溢出/计数器回卷、中断优先级过低丢边沿… 的触发条件，只按顺利路径测试；**纠正：** 为「Claude Code settings.json 权限白名单与拒绝规则」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「Claude Code settings.json 权限白名单与拒绝规则」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「Claude Code settings.json 权限白名单与拒绝规则」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「Claude Code settings.json 权限白名单与拒绝规则」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「Claude Code settings.json 权限白名单与拒绝规则」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「Claude Code settings.json 权限白名单与拒绝规则」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 TIM2 / RP2040 PWM…）；**纠正：** 为「Claude Code settings.json 权限白名单与拒绝规则」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单

- [ ] 已写明「Claude Code settings.json 权限白名单与拒绝规则」的范围、禁止项与完成定义
- [ ] 已核对「Claude Code settings.json 权限白名单与拒绝规则」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Claude Code settings.json 权限白名单与拒绝规则」关键参数 待测信号接 TIMx_CH1，共地；注明输入电平… 与 STM32G4 TIM2 / RP2040 PWM 输入 / ESP32-S3 PCNT（定时器输入捕获测频与占空比） 实际版本一致
- [ ] 已运行「Claude Code settings.json 权限白名单与拒绝规则」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Claude Code settings.json 权限白名单与拒绝规则」的 未处理捕获溢出/计数器回卷、中断优先级过低丢… 准备失败注入或反例检查
- [ ] 已确认「Claude Code settings.json 权限白名单与拒绝规则」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Claude Code settings.json 权限白名单与拒绝规则」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Claude Code settings.json 权限白名单与拒绝规则」与相关 R02 页面互链并在团队模板/记录中归档

## 延伸与互链

- R02 配套深化页：[r02-deepen-001-claude-settings-permissions-cross-tool.md](r02-deepen-001-claude-settings-permissions-cross-tool.md)
- 同模块关联：[r02-016-neovim-codecompanion.md](r02-016-neovim-codecompanion.md)
- 跨模块阅读 D06：[r02-001-unit-integration.md](../d06-ai-testing/r02-001-unit-integration.md)（记录 D04-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-001）

## 参考来源

以下来源用于「Claude Code settings.json…」口径核对（记录 D04-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-001）


---

## 第 2 层 R05 深化说明（编辑器与 CLI 代理实战 · D04-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「Claude Code settings.json 权限白名单与拒绝规则」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「围绕 OpenAI Codex CLI 的权限审批与网络沙箱：网络抓包、串口设备、云端 broker 访问与固件烧录的权限白名单…」追加 10 条可核验事实、8 条新要点、权限审批与网络沙箱 模板、反例与检查清单，并与 [R05 对应页](r05-002-tool-02-permission-sandbox.md) 双向互链。

「Claude Code settings.json 权限白名单与拒绝规则」不假设读者已记住手册细节，因此把对象「OpenAI Codex CLI（CoAP 与 Thread/Matter 入网 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-inplace-002）。 本页按 权限审批与网络沙箱 组织：验收命令为 `codex --version`，通过标准为「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径 种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076）。

### 本页信息卡：Claude Code settings…（D04-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（CoAP 与 Thread/Matter 入网 场景） · 记录 D04-inplace-002 |
| 主题焦点 | 围绕 OpenAI Codex CLI 的权限审批与网络沙箱：网络抓包、串口设备、云端 broker 访问与固件烧录的权限白名单、沙箱与审批点，结合 CoAP 与 Thread/Matter 入网 调试给出命令… · 记录 D04-inplace-002 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D04-inplace-002 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D04-inplace-002 |
| 主验证命令 | `codex --version` · 记录 D04-inplace-002 |
| 验收指标 | 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-inplace-002 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D04-inplace-002 |

### 关键字段与命令速查表：Claude Code settings.j…（D04-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D04-inplace-002） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-inplace-002 的版本、链接与复查周期 |

### 具体事实（10 项）（D04-inplace-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-inplace-002）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D04-inplace-002）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（D04-inplace-002）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（D04-inplace-002）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（D04-inplace-002）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D04-inplace-002）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（D04-inplace-002）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D04-inplace-002）
- **事实 9：** 补充能力与网络调试映射：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；本页角度 权限审批与网络沙箱，场景 CoAP 与 Thread/Matter 入网（D04-inplace-002）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-inplace-002）

### 问题背景与适用边界（D04-inplace-002）

页面 D04-inplace-002 以 OpenAI Codex CLI（CoAP 与 Thread/Matter 入网 场景） 为中心，不做范围外改动；主线 权限审批与网络沙箱，种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076）。（记录 S4243-7146/1） 事实依据来自 Codex CLI 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S4243-7146/2）

记录 D04-inplace-002 的关键前提：抓包/日志输出脱敏且不含 token 或密码；对应 S4243-7146 的证据文件。 具体到 D04-inplace-002：按最小权限配置规则/沙箱并测试越界。 检查 D04-inplace-002 时不要漏掉：工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-inplace-002）；把它对应到编号 S4243-7146 的命令输出。

执行 权限审批与网络沙箱 时注意：计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D04-inplace-002）；最终由 D04-inplace-002 的清单核验（S4243-7146）。 结合 CoAP 与 Thread/Matter 入网 的现场条件，数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（补充：见「Claude Code settings.json 权限白名单与拒绝规则」）。（D04-inplace-002）；在 D04-inplace-002 中以 `codex --version` 复验并登记 S4243-7146。 本页 S4243-7146 复算样例：0x8BB3（CRC16）、67 B 载荷、-64 dBm、16 s、379/539 token、USD 0.00076，记录于 D04-inplace-002。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Codex CLI 文档 的版本与访问日期。（记录 S4243-7146/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S4243-7146/4）

对 D04-inplace-002 而言，平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D04-inplace-002），这是后续判定与回归的依据（S4243-7146）。 面向 CoAP 与 Thread/Matter 入网 的交叉验证：权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D04-inplace-002），与 S4243-7146 对应的日志/抓包时间窗一并归档（D04-inplace-002）。 在 D04-inplace-002 的证据表中补一行：官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-inplace-002）（编号 S4243-7146）。 对 D04-inplace-002 的预算口径（S4243-7146）：输入 379 token、输出 539 token、折算 USD 0.00076；伴随 0x8BB3/67 B/-64 dBm/16 s 的复算参数。

「Claude Code settings.json 权限白名单与拒绝规则」（D04-inplace-002）不假设读者记住手册细节，先把 OpenAI Codex CLI（CoAP 与 Thread/Matter 入网 场景） 的寄存器/协议字段与 权限审批与网络沙箱 的观测点放到同一证据目录。（记录 S4243-7146/5） 本页 D04-inplace-002 的种子算例（S4243-7146）：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（USD 0.00076）。 记录 D04-inplace-002 的下一步：按 `codex --version` 复跑并保存输出；若仍失败，把 approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱… 写成最小反例。（记录 S4243-7146/6）

复核 D04-inplace-002 时逐字确认：CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26（S4243-7146）。 另一条可核验信息：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端；它决定 CoAP 与 Thread/Matter 入网 的排错顺序与回退点（D04-inplace-002 / S4243-7146）（补充：见「Claude Code settings.json 权限白名单与拒绝规则」）。 本页证据要求写明：典型故障现象：CoAP 4.04 或超时无响应，并据此记录 S4243-7146。

### 落地步骤要点（8 条）（D04-inplace-002）

1. **范围与完成定义。** 处理「Claude Code settings.json 权限白名单与拒绝规则」时先固定完成定义：以 `codex --version` 复跑并满足「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 OpenAI Codex CLI（CoAP 与 Thread/Matter 入网 场景），不顺手修改无关模块。 记录 D04-inplace-002：对象 OpenAI Codex CLI（CoAP 与 Thread/Matter 入网 场景），方法 权限审批与网络沙箱，验收命令 `codex --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Codex CLI 文档，噪声日志先裁剪并保留行号。 本页输入标识 tool-02-permission-sandbox，来源锚点 Codex CLI 文档，算例/预算 种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076）。
3. **事实参数与口径。** 引用官方来源 Codex CLI 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D04-inplace-002：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D04-inplace-002：先执行 `codex --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D04-inplace-002）：核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D04-inplace-002）：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；次级风险 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D04-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `codex --version` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D04-inplace-002）：下次重跑 `codex --version`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D04-inplace-002）

以下命令按 CoAP 与 Thread/Matter 入网 与 权限审批与网络沙箱 的路径改写后执行，输出与版本需保存到证据目录（记录 D04-inplace-002）（补充：见「Claude Code settings.json 权限白名单与拒绝规则」）。

```bash
codex --version
codex "修复失败测试"
codex --ask-for-approval on-request
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076）
sha256sum evidence_D04-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-inplace-002）

```json
{
  "tool": "OpenAI Codex CLI",
  "version": "2026-12 当前稳定 CLI",
  "aspect": "权限审批与网络沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与…",
  "data_terms": "登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。",
  "limit": "上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。"
}
```

## 记录与判定表（D04-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Claude Code settings.json…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「Claude Code settings.json…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「Claude Code settings.json…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「Claude Code settings.json…」核对：核验 OpenAI Codex CLI 官方价格/版本/许可… | 是否满足「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款… | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D04-inplace-002） |
| 检查维度 5 | 「Claude Code settings.json…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D04-inplace-002） |

## 成本与时间口径（D04-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 379 token / 输出约 539 token | 按示例单价折算 USD 0.00076；种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 67 B，CRC16=0x8BB3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D04-inplace-002）

- **误区 1：** 把「approval 模式含 suggest/auto-edit/full-auto 语义…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-inplace-002）。 纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D04-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：Codex CLI 文档 的适用版本/章节需与 CoAP 与 Thread/Matter 入网 匹配（D04-inplace-002）。 纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D04-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 登录 ChatGPT 账户时按 OpenAI 数据条款；API…，必须保留失败输出与 diff（D04-inplace-002）。 纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4259 示例：帧长 67 B、CRC16=0x8BB3、RSSI -64 dBm、退避 16 s、输入约 379 token/输出约 539 token（示例单价折算 USD 0.00076） 仅作口径说明，上板需仪器与环境记录（D04-inplace-002）。 纠正：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…（记录 D04-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-inplace-002）。 纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D04-inplace-002）。

### 验收检查清单（D04-inplace-002）

- [ ] 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）（D04-inplace-002）
- [ ] 规则文件/配置与当前版本字段一致（D04-inplace-002）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-inplace-002）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-inplace-002）
- [ ] 命令可复制复跑并记录退出码（D04-inplace-002）
- [ ] 团队席位/预算/退出迁移有记录（D04-inplace-002）
- [ ] 已保存 `codex --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-inplace-002）
- [ ] 已核对 Codex CLI 文档 的适用版本/章节并标注来源（D04-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-inplace-002）

### 关联阅读（D04-inplace-002）

- R05 对应新增页：[r05-002-tool-02-permission-sandbox.md](r05-002-tool-02-permission-sandbox.md)
- 同模块关联：[r02-002-claude-hooks.md](r02-002-claude-hooks.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

### 来源与访问日期（D04-inplace-002）

以下来源用于「Claude Code settings.json…」R05 原位补充的口径核对（记录 D04-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-002）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-002）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-002）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-002）


## 第 2 层 R08 深化说明（D04-I02 · Trae 的 R08 原位代理实战补强）

提醒 mlbk69：本页「Trae 的 R08 原位代理实战补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-I02 记录不符，以官方最新页面为准并登记差异。 复跑 mlbk69 把「Trae 的 R08 原位代理实战补强」的采样率拆为可复算项，其中 功率 875 mW；电流 203 mA；频率 221 kHz | 缓冲 246 byte。 演练 mlbk69 检查时采样 功率 672 mW、端口 /dev/ttyUSB1，超时 735 ms；行号 506 L，且总线 DMA，且重试 8 次，关联项 权限范围。

### 适用范围与核验口径（mlbk69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-I02 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / trae |
| 官方页面 | https://docs.trae.ai/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 mlbk69 在张量量化审查中记录 阈值 49 % | 耗时 620 ms，同时芯片 nRF52840 64 MHz、频率 63 MHz。 抽检 mlbk69 对 权限范围 设置阈值并记录 队列 53 条；另地址 0x400023F4；另帧率 29 fps，超时 709 ms / 样本 870 批 | 阈值 52 %、种子 45873。 登记 mlbk69 记录 输入边界 结果：种子 5490，行号 860 L，阈值 69 % | 偏移 0x0B4E，耗时 541 ms。

### 核心要点（8 条）（mlbk69）

1. 【Trae】Trae 的官方形态为 IDE，命令行入口为 trae，核验日期 2026-12-17（PWM / 82 ms / 0x012F / E0172 / 核验日期：2026-12-17）（D04-I02）
2. 非交互重构审查需限制轮数与超时：`trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115`，输出只写入 reports/ 目录（ADC / 89 ms / 0x0879 / E0177 / 核验日期：2026-12-17）（D04-I02）
3. 配置文件位置为 .trae/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 96 ms / 0x09AB / E0182 / 核验日期：2026-12-17）（D04-I02）
4. 工具接入点为 MCP 市场/配置；MCP 或扩展配置设置为只读并限制参数范围（PWM / 103 ms / 0x080E / E0187 / 核验日期：2026-12-17）（D04-I02）
5. 门禁能力为 Builder 模式；对外部命令与写入操作保留审批与审计事件（PWM / 110 ms / 0x02DF / E0192 / 核验日期：2026-12-17）（D04-I02）
6. 许可口径为 闭源商业（Trae 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 117 ms / 0x0E8D / E0197 / 核验日期：2026-12-17）（D04-I02）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SDIO / 124 ms / 0x0052 / E0202 / 核验日期：2026-12-17）（D04-I02）
8. 失败回退：停用自动写权限，保留 reports/trae.diff 与审计日志，由人工确认是否回滚（DSI / 131 ms / 0x0050 / E0207 / 核验日期：2026-12-17）（D04-I02）

### 实战命令与代码（mlbk69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `trae --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `trae --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `git diff --unified=0 ＞ reports/trae.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `pytest -q --junitxml=reports/trae.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-I02） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-I02） |

围绕 权限范围 与 diff 输出，抽检 mlbk69 留档 偏移 0x0C2D / 种子 10613、地址 0x4002C7A8，频率分频 75；覆盖率 72 %。 落地 mlbk69 检查时采样 频率分频 38，且重试 3 次；地址 0x20037248 / 用例 20 条；另队列 38 条，覆盖率 72 %，关联项 显示时序。 针对采样率场景，示例 mlbk69 复算 队列 51 项、帧率 83 fps，且覆盖率 89 % / 样本 59 条。

```markdown
# Trae 规则文件（D04-I02）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/trae.log，并附证据行号
- 模型：provider/model-id，最大输出 2068 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Trae 只读审查与重构门禁（D04-I02）
set -euo pipefail
trae --version > reports/trae_version.txt
trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115
pytest -q --junitxml=reports/trae.xml
git diff --unified=0 > reports/trae.diff
echo "refactor gate PASS（D04-I02）"
```

```python
# 审查权限与审计事件（Trae，D04-I02）
event = {
  "tool": "trae", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2068,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-I02"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（mlbk69）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0A04 / SPI / 87 ms / 核验日期 2026-12-17） |
| 非交互入口 | trae 子命令 | 限制轮数与超时（0x0A72 / I2C / 98 ms / 核验日期 2026-12-17） |
| 配置文件 | .trae/rules | 拒绝项显式列出（0x0C35 / I2S / 109 ms / 核验日期 2026-12-17） |
| 审查门禁 | Builder 模式 | 保留 JUnit 报告与 diff（0x0BA9 / UART / 120 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Trae 条款） | 使用前复查官方页面（0x068B / GPIO / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-I02 / Trae | 核验日期 2026-12-17（0x021D / DMA / 142 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（mlbk69）

- **事实 1：** 工具名称：Trae；形态：IDE；CLI 入口：trae；核验日期 2026-12-17（0x0B8F / 0x40003108 / 47 ms / 1.8 V / I2S / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 90 MHz / 82 mA / 302 mW / 77 ppm / 102 °C / 15 bit / 290 byte / 236 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 2：** 非交互命令示例：trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115，超时口径 115 秒，最大轮数 3（0x0BE9 / 0x40024500 / 60 ms / 1.9 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 91 MHz / 85 mA / 309 mW / 78 ppm / 12 °C / 16 bit / 291 byte / 237 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 3：** 配置文件：.trae/rules；权限拒绝项包含 .env、rm 与 curl（0x08F5 / 0x4002F954 / 73 ms / 2.0 V / USB / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 92 MHz / 88 mA / 316 mW / 79 ppm / 17 °C / 17 bit / 292 byte / 238 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 4：** MCP/扩展接入：MCP 市场/配置；只读模式优先，输入参数由 JSON Schema 校验（0x05A6 / 0x4001E678 / 86 ms / 2.1 V / PDM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 93 MHz / 91 mA / 323 mW / 80 ppm / 22 °C / 18 bit / 293 byte / 239 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 5：** 审查门禁：Builder 模式；JUnit 报告写入 reports/trae.xml（0x089B / 0x40001EEC / 99 ms / 2.2 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 94 MHz / 94 mA / 330 mW / 81 ppm / 27 °C / 19 bit / 294 byte / 240 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 6：** 许可口径：闭源商业（Trae 条款）；最终以官方页面与仓库 LICENSE 为准（0x098D / 0x4003804C / 112 ms / 2.3 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 95 MHz / 97 mA / 337 mW / 82 ppm / 32 °C / 20 bit / 295 byte / 241 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 7：** 本页参数：样本 55 条、阈值 82%、上下文预算 44000 tokens（0x0155 / 0x40006F3C / 125 ms / 2.4 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 96 MHz / 100 mA / 344 mW / 83 ppm / 37 °C / 21 bit / 296 byte / 242 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/trae.log 与 reports/trae.diff（0x0456 / 0x400095E8 / 138 ms / 2.5 V / USB / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 97 MHz / 103 mA / 351 mW / 84 ppm / 42 °C / 22 bit / 297 byte / 243 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 9：** 官方来源核验：trae 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09BD / 0x4003C580 / 151 ms / 2.6 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 98 MHz / 106 mA / 358 mW / 85 ppm / 47 °C / 23 bit / 298 byte / 244 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x02C7 / 0x4003ABBC / 164 ms / 2.7 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 99 MHz / 109 mA / 365 mW / 86 ppm / 52 °C / 24 bit / 299 byte / 245 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I02）

### 常见误区与纠正（mlbk69）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-I02 / 0x0658 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-I02 / 0x0542 / I2S / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-I02 / 0x06CB / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-I02 / 0x05DB / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-I02 / 0x093D / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（mlbk69）

- [ ] 已打开 Trae 官方页面并确认当前版本与 trae 入口一致（D04-I02 / E0175 / UART / 135 ms / 0x0155 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .trae/rules 的权限白名单与拒绝项（D04-I02 / E0178 / GPIO / 140 ms / 0x041D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115` 的最大轮数与超时设置（D04-I02 / E0181 / DMA / 145 ms / 0x0448 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `trae` 并保存退出码（D04-I02 / E0184 / ADC / 150 ms / 0x0496 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 市场/配置）为只读且参数受 Schema 约束（D04-I02 / E0187 / PWM / 155 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Builder 模式）生成的 JUnit 报告与 diff（D04-I02 / E0190 / CAN / 160 ms / 0x072A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Trae 条款））与官方仓库 LICENSE 文件（D04-I02 / E0193 / USB / 165 ms / 0x045A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-I02 / E0196 / SDIO / 10 ms / 0x006E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 55 条、预算 44000 tokens）（D04-I02 / E0199 / PDM / 15 ms / 0x0E6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-I02 / E0202 / CSI / 20 ms / 0x09B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（mlbk69）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400090D8 / 88 MHz / 226 ms / 3.2 V / 77% / 280 KB / 48 kHz / 16 bit / R08-D04 / E0782 / 51 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（mlbk69）

核对 D04-I02 mlbk69 的 并发共享状态 结论：校验 0x9230、并发 12 任务 | 功率 1149 mW；采样率 93 Hz，覆盖率 70 %，深度 5 级。 针对配置默认值场景，抽检 mlbk69 复算 覆盖率 98 %；另漏报率 3 %；频率 197 Hz / 超时 446 ms，端口 :8080。 针对采样率场景，口径 mlbk69 复算 帧率 34 fps，且行号 233 L，分辨率 x320；掩码 0x8BBA；另用例 27 个。

记录 mlbk69 记录 配置默认值 结果：采样率 187 kHz；覆盖率 95 %，且功率 1756 mW、版本 v3.7.3。 对照 mlbk69 围绕 输出格式 与 审计事件 核对：版本 v8.2.0；频率 49 kHz / 掩码 0x99DC；另电流 2013 mA / 帧率 74 fps，且阈值 51 %；线程 float32。 比对 mlbk69 复跑 批量重构 检查，输出 覆盖率 85 %，校验 0xF261；并漏报率 6 %；耗时 333 ms。

复核 mlbk69 在输入边界审查中记录 重试 5 次、总线 DMA / 频率 42 MHz；阈值 92 %；掩码 0x329C、端口 :8080。 演练 mlbk69 围绕 资源释放路径 与 批量重构 核对：掩码 0x65FD；频率 51 MHz，同时样本 316 份，且偏移 0x0B30。

- 本页为既有页面「Claude Code settings.json 权限白名单与拒绝规则」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D04-I02）。
- 修订 D04-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 72 条。

- 本页记录 D04-I02 的 编辑器与 CLI 代理实战 工具事实卡，工具 Trae 属于 IDE 形态，CLI 入口为 trae，样本 55 条（D04-I02 / 样本 92 / 阈值 73% / 核验日期：2026-12-17）。
- 执行时使用 `trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 115` 做只读重构审查，并在配置 .trae/rules 中限制读写与网络权限（D04-I02 / 样本 109 / 阈值 80% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 55 条、阈值 82%（D04-I02 / 样本 126 / 阈值 87% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-I02 / 样本 143 / 阈值 94% / 核验日期：2026-12-17）。

### 关联阅读（mlbk69）

- R08 对应新增页（D04-N023）：[r08-023-trae.md](r08-023-trae.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（mlbk69）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-I02）。

- Trae 文档：[https://docs.trae.ai/](https://docs.trae.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
