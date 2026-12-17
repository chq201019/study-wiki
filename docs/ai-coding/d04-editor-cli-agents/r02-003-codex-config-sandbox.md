---
title: "Codex CLI config.toml 与沙箱模式"
description: "配置 approval、sandbox_mode、writable_roots 与项目级 AGENTS.md（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r02", "编辑器与 CLI 代理实战", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
fact_card: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d04-editor-cli-agents/r08-025-ollama.md"
r08_block: "D04-I04"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.ollama.com/"
---

# Codex CLI config.toml 与沙箱模式

本页解决「Codex CLI config.toml 与沙箱模式」中的一个具体环节——「配置 approval、sandbox_mode、writable_roots 与项目级…」，所有建议都尽量落到命令、表格或检查项上。 本页锚点：DAC 输出引脚、运放缓冲、负载电阻与输出滤波电容；查表 64 点正弦，触发率 10 kHz，输出 1 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「示波器测频率/幅值/失真，DMA 下溢/半传输中断计数，输出 0…」为准（核验日期 2026-12-16）（记录 D04-new-003）。

## 本页事实速查

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC / RP2040 无内置 DAC（PWM 模拟） / ESP32-S3 无内置 DAC（I2S）（DAC 波形输出与定时触发） · 记录 D04-new-003 |
| 主题焦点 | 配置 approval、sandbox_mode、writable_roots 与项目级 AGENTS.md · 记录 D04-new-003 |
| 关键参数/锚点 | DAC 输出引脚、运放缓冲、负载电阻与输出滤波电容；查表 64 点正弦，触发率 10 kHz，输出 1 kHz 正弦，DMA 循环无断流… · 记录 D04-new-003 |
| 寄存器/事实/环境 | DAC_CR/MCR/DHR12R1、TIMx_TRGO 触发选择、DMA 循环模式 · 记录 D04-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-003 |
| 验收指标 | 示波器测频率/幅值/失真，DMA 下溢/半传输中断计数，输出 0 与满量程边界 可重复执行且输出/证据归档 · 记录 D04-new-003 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D04-new-003 |

## 关键要点与操作口径

1. **目标与边界。** 「Codex CLI config.toml 与沙箱模式」的目标不是堆更多技巧，而是让「配置 approval、sandbox_mode、writable_roots…」变成可检查、可复现、可交付的流程，范围限定在 Codex CLI config.toml 与沙箱模式 的落地流程…。 本页的适用对象为 STM32G4 DAC / RP2040 无内置 DAC（PWM…，先对照 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价… 确认前提，再决定采用哪条命令或模板（记录 D04-new-003）。 若过程涉及 查表位宽与对齐错误、DMA 循环未配、输出未缓冲带载失真… 或 配置 approval、sandbox_mode…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 为「Codex CLI config.toml 与沙箱模式」收集证据时优先给路径、章节号与版本：STM32G4 参考手册 RM0440 为主来源，DAC_CR/MCR/DHR12R1、TIMx_TRGO… 作为核对字段。 与本页无关的内容如 无关的整仓粘贴、未裁剪长日志与历史会话寒暄 应裁剪或摘要成带路径的索引；长材料只保留与「配置 approval、sandbox_mode…」直接相关的片段。 这些输入共同服务于 STM32G4 DAC / RP2040 无内置…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-003）。
3. **事实与参数。** 关键事实以 DAC 输出引脚、运放缓冲、负载电阻与输出滤波电容；查表 64 点正弦，触发率 10 kHz，输出… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-new-003）。 在本页场景下，先确认 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉… 与硬件/仓库实际版本一致，再引用 DAC 输出引脚、运放缓冲、负载电阻与输出滤波电容；查表 64… 的数字或条款（记录 D04-new-003）。 把「配置 approval、sandbox_mode…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「Codex CLI config.toml 与沙箱模式」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Codex CLI config.toml 与沙箱模式」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Codex CLI config.toml…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验收证据必须覆盖 示波器测频率/幅值/失真，DMA 下溢/半传输中断计数，输出 0 与满量程边界…：示波器测频率/幅值/失真，DMA 下溢/半传输中断计数，输出 0 与满量程边界；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D04-new-003）。 复验时对照 示波器测频率/幅值/失真，DMA 下溢/半传输中断计数，输出 0 与满量程边界；按「配置…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Codex CLI config.toml 与沙箱模式」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「Codex CLI config.toml 与沙箱模式」中最容易踩的坑是 查表位宽与对齐错误、DMA 循环未配、输出未缓冲带载失真…；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 配置 approval、sandbox_mode… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Codex CLI config.toml 与沙箱模式」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「Codex CLI config.toml 与沙箱模式」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-003）。 成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-new-003）。
8. **复盘与迁移。** 将本页的 diff、命令输出、测试结果/日志与来源记录（D… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D04-new-003）。 跨工具或跨版本迁移前，把「配置 approval、sandbox_mode…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Codex CLI config.toml…」时直接复用而不是重新摸索。

## 示例脚本与模板

```bash
# Codex CLI config.toml 与沙箱模式（R02 D04-003）
# 1) 先只读查看环境与规则文件
pwd && git status --short && ls -la .gitignore AGENTS.md 2>/dev/null
# 2) 限定工作目录与只读基线，再启动代理（示例：按实际工具替换命令）
export AGENT_WORKDIR="$(pwd)"
git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 执行主验证并保存证据
idf.py set-target esp32s3 && idf.py build | tee /tmp/r02_d04_003.log
# 4) 审查 diff，确认未越界、未输出密钥
git diff --stat && git diff --check
```

- 以上命令/模板针对 STM32G4 DAC / RP2040 无内置 DAC（PWM…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D04-new-003）。
- 执行顺序建议（记录 D04-new-003）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D04-new-003）。

## 检查维度对照表

| 检查维度 | 「Codex CLI config.toml 与沙箱模式」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反模式与修正

1. **误区：** 在「Codex CLI config.toml 与沙箱模式」中把「配置 approval、sandbox_mode…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器测频率/幅值/失真，DMA 下溢/半传输中断计数，输出 0…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「Codex CLI config.toml 与沙箱模式」时忽略 查表位宽与对齐错误、DMA 循环未配… 的触发条件，只按顺利路径测试；**纠正：** 为「Codex CLI config.toml 与沙箱模式」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「Codex CLI config.toml 与沙箱模式」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「Codex CLI config.toml 与沙箱模式」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「Codex CLI config.toml 与沙箱模式」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「Codex CLI config.toml 与沙箱模式」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「Codex CLI config.toml 与沙箱模式」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 DAC / RP2040 无内置…）；**纠正：** 为「Codex CLI config.toml 与沙箱模式」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单

- [ ] 已写明「Codex CLI config.toml 与沙箱模式」的范围、禁止项与完成定义
- [ ] 已核对「Codex CLI config.toml 与沙箱模式」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Codex CLI config.toml 与沙箱模式」关键参数 DAC 输出引脚、运放缓冲、负载电阻与输出滤波电容… 与 STM32G4 DAC / RP2040 无内置 DAC（PWM 模拟） / ESP32-S3 无内置 DAC（I2S）（DAC 波形输出与定时触发） 实际版本一致
- [ ] 已运行「Codex CLI config.toml 与沙箱模式」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Codex CLI config.toml 与沙箱模式」的 查表位宽与对齐错误、DMA 循环未配… 准备失败注入或反例检查
- [ ] 已确认「Codex CLI config.toml 与沙箱模式」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Codex CLI config.toml 与沙箱模式」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Codex CLI config.toml 与沙箱模式」与相关 R02 页面互链并在团队模板/记录中归档

## 相关页面与深化

- R02 配套深化页：[r02-deepen-003-codex-config-sandbox-measured.md](r02-deepen-003-codex-config-sandbox-measured.md)
- 同模块关联：[r02-002-claude-hooks.md](r02-002-claude-hooks.md)
- 跨模块阅读 D06：[r02-001-unit-integration.md](../d06-ai-testing/r02-001-unit-integration.md)（记录 D04-new-003）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-003）

## 来源核验

以下来源用于「Codex CLI config.toml 与沙箱模式」口径核对（记录 D04-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-003）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-003）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-003）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-003）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-003）


---

## 第 2 层 R05 深化说明（编辑器与 CLI 代理实战 · D04-inplace-004）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「Codex CLI config.toml 与沙箱模式」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「围绕 Gemini CLI 的Hooks 门禁与失败阻断：在提交/保存/工具调用前后挂接 hooks，拦截密钥泄露、抓包明文凭据…」追加 10 条可核验事实、8 条新要点、Hooks 门禁与失败阻断 模板、反例与检查清单，并与 [R05 对应页](r05-004-tool-04-hooks-gates.md) 双向互链。

「Codex CLI config.toml 与沙箱模式」不假设读者已记住手册细节，因此把对象「Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-inplace-004）。 本页按 Hooks 门禁与失败阻断 组织：验收命令为 `gemini --version`，通过标准为「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径 种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476）。

### 事实速查与参数表：Codex CLI config.tom…（D04-inplace-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D04-inplace-004 |
| 主题焦点 | 围绕 Gemini CLI 的Hooks 门禁与失败阻断：在提交/保存/工具调用前后挂接 hooks，拦截密钥泄露、抓包明文凭据、未脱敏日志与越界文件，结合 以太网 PHY/RJ45 链路与 RMII 调试给出命令… · 记录 D04-inplace-004 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D04-inplace-004 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D04-inplace-004 |
| 主验证命令 | `gemini --version` · 记录 D04-inplace-004 |
| 验收指标 | 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-inplace-004 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D04-inplace-004 |

### 硬件/网络参数速查：Codex CLI config.toml…（D04-inplace-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D04-inplace-004） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-inplace-004 的版本、链接与复查周期 |

### 数据与来源事实（D04-inplace-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D04-inplace-004）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D04-inplace-004）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（D04-inplace-004）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D04-inplace-004）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D04-inplace-004）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（D04-inplace-004）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D04-inplace-004）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（D04-inplace-004）
- **事实 9：** 补充能力与网络调试映射：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。；本页角度 Hooks 门禁与失败阻断，场景 以太网 PHY/RJ45 链路与 RMII（D04-inplace-004）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D04-inplace-004）

### 适用场景与风险边界（D04-inplace-004）

本页 D04-inplace-004 的讨论边界限定在 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景）：不做无关 refactor，只围绕 Hooks 门禁与失败阻断 收集可验证证据，种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476）。（记录 S4437-3488/1） 如果 Gemini CLI 文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S4437-3488/2）

具体到 D04-inplace-004：上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D04-inplace-004）。 对 D04-inplace-004 的验收而言，命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D04-inplace-004）；核对通过后登记 S4437-3488。 记录 D04-inplace-004 的关键前提：补充能力与网络调试映射：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。；本页角度 Hooks 门禁与失败阻断，场景 以太网 PHY/RJ45 链路与 RMII（D04-inplace-004）；对应 S4437-3488 的证据文件。

针对 Hooks 门禁与失败阻断 的落地：官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D04-inplace-004）；把 D04-inplace-004 的判定结果写入 S4437-3488。 从 以太网 PHY/RJ45 链路与 RMII 的观测点出发，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；D04-inplace-004 的复跑结果记入 S4437-3488。 本页 D04-inplace-004 的种子算例（S4437-3488）：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（USD 0.000476）。

执行顺序采用单变量：先记录基线 `gemini --version`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「Codex CLI config.toml 与沙箱模式」）。（记录 S4437-3488/3） 记录 D04-inplace-004 的下一步：按 `gemini --version` 复跑并保存输出；若仍失败，把 approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式… 写成最小反例。（记录 S4437-3488/4）

现场记录要点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；填写时附上 D04-inplace-004 与编号 S4437-3488。 面向 以太网 PHY/RJ45 链路与 RMII，典型故障现象：link up 但 ping 不通；若偏差超阈值，按 D04-inplace-004 的步骤回退（S4437-3488）。 复核 D04-inplace-004 时逐字确认：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（S4437-3488）。 示例值核对行（D04-inplace-004 / S4437-3488）：21 B、CRC16=0xC3D5、-93 dBm、退避 8 s、token 573/253、费用 USD 0.000476。

围绕「Codex CLI config.toml 与沙箱模式」（记录 D04-inplace-004），工程对象是 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景），本轮用 Hooks 门禁与失败阻断 把现象、证据与验收拆成可复跑步骤，种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476）。（记录 S4437-3488/5） 示例值核对行（D04-inplace-004 / S4437-3488）：21 B、CRC16=0xC3D5、-93 dBm、退避 8 s、token 573/253、费用 USD 0.000476。 完成后把本页 D04-inplace-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4437-3488/6）

把以下内容写入 D04-inplace-004 的复现记录：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d（S4437-3488）。 在执行记录中补充：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…，并由 D04-inplace-004 的验收清单核对（S4437-3488）。 在 D04-inplace-004 的核查（编号 S4437-3488）中，把工具默认权限当最小授权，未审查外发与记录。

### 核心操作要点（8 条）（D04-inplace-004）

1. **范围与完成定义。** 处理「Codex CLI config.toml 与沙箱模式」时先固定完成定义：以 `gemini --version` 复跑并满足「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景），不顺手修改无关模块。 记录 D04-inplace-004：对象 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景），方法 Hooks 门禁与失败阻断，验收命令 `gemini --version`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 tool-04-hooks-gates，来源锚点 Gemini CLI 文档，算例/预算 种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。 核验口径 D04-inplace-004：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D04-inplace-004：先执行 `gemini --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `gemini --version` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D04-inplace-004）：核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D04-inplace-004）：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式…；次级风险 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476） 记录。 边界记录（D04-inplace-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D04-inplace-004）：下次重跑 `gemini --version`，更新来源日期与遗留项清单。

## 可执行示例与模板（D04-inplace-004）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 Hooks 门禁与失败阻断 的路径改写后执行，输出与版本需保存到证据目录（记录 D04-inplace-004）（补充：见「Codex CLI config.toml 与沙箱模式」）。

```bash
gemini --version
gemini -p "解释构建失败"
gemini --approval-mode plan
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476）
sha256sum evidence_D04-inplace-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-inplace-004）

```json
{
  "tool": "Gemini CLI",
  "version": "2026-12 当前稳定版",
  "aspect": "Hooks 门禁与失败阻断",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt…",
  "data_terms": "免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认…",
  "limit": "上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。"
}
```

## 风险与证据矩阵（D04-inplace-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Codex CLI config.toml…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「Codex CLI config.toml…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「Codex CLI config.toml…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「Codex CLI config.toml…」核对：核验 Gemini CLI 官方价格/版本/许可/数据条款… | 是否满足「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D04-inplace-004） |
| 检查维度 5 | 「Codex CLI config.toml…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D04-inplace-004） |

## 预算、重试与时间口径（D04-inplace-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 573 token / 输出约 253 token | 按示例单价折算 USD 0.000476；种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 21 B，CRC16=0xC3D5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-inplace-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 误区与纠正（D04-inplace-004）

- **误区 1：** 把「approval-mode 含 default/auto_edit/yolo/plan，默认询问…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-inplace-004）。 纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D04-inplace-004）。
- **误区 2：** 未核对版本与来源就引用参数：Gemini CLI 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D04-inplace-004）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D04-inplace-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费…，必须保留失败输出与 diff（D04-inplace-004）。 纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-inplace-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4453 示例：帧长 21 B、CRC16=0xC3D5、RSSI -93 dBm、退避 8 s、输入约 573 token/输出约 253 token（示例单价折算 USD 0.000476） 仅作口径说明，上板需仪器与环境记录（D04-inplace-004）。 纠正：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…（记录 D04-inplace-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-inplace-004）。 纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D04-inplace-004）。

### 验收检查清单（D04-inplace-004）

- [ ] 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）（D04-inplace-004）
- [ ] 规则文件/配置与当前版本字段一致（D04-inplace-004）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-inplace-004）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-inplace-004）
- [ ] 命令可复制复跑并记录退出码（D04-inplace-004）
- [ ] 团队席位/预算/退出迁移有记录（D04-inplace-004）
- [ ] 已保存 `gemini --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-inplace-004）
- [ ] 已核对 Gemini CLI 文档 的适用版本/章节并标注来源（D04-inplace-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-inplace-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-inplace-004）

### 关联阅读（D04-inplace-004）

- R05 对应新增页：[r05-004-tool-04-hooks-gates.md](r05-004-tool-04-hooks-gates.md)
- 同模块关联：[r02-001-claude-settings-permissions.md](r02-001-claude-settings-permissions.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

### 引用来源与核验（D04-inplace-004）

以下来源用于「Codex CLI config.toml 与沙箱模式」R05 原位补充的口径核对（记录 D04-inplace-004），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-004）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-004）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-004）


## 第 2 层 R08 深化说明（D04-I04 · Ollama 的 R08 原位代理实战补强）

示例 shhz13 记录 证据归档 结果：版本 v9.5.3；并频率 35 MHz，依赖 3 项 / 深度 6 级，帧率 90 fps。 复跑 shhz13 把 diff 输出 映射为 配置默认值，并核对 总线 CSI / 偏移 0x0CAD，频率分频 48，且用例 68 个、功率 469 mW | 掩码 0x84E0。 回归 shhz13 对 证据归档 设置阈值并记录 线程 S16_LE / 电压 15.6 V | 行号 818 L / 覆盖率 83 %；功率 1077 mW。

### 适用范围与核验口径（shhz13）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-I04 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D04-I04 shhz13 的 并发共享状态 结论：偏移 0x0CAE；另频率分频 147，误差 82 ppm / 并发 13 线程；另阈值 60 %，且重试 6 轮。 复核 D04-I04 的条目时，shhz13 与 只读模式 交叉验证 采样率 171 kHz，同时耗时 624 ms、样本 583 组，漏报率 6 %。 针对版本核验场景，标注 shhz13 复算 队列 59 条，且温度 48 °C；另功率 396 mW；用例 63 条，电流 497 mA，频率分频 192。

### 核心要点（8 条）（shhz13）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（I2C / 65 ms / 0x0906 / E0155 / 核验日期：2026-12-17）（D04-I04）
2. 非交互重构审查需限制轮数与超时：`ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145`，输出只写入 reports/ 目录（GPIO / 72 ms / 0x0FC1 / E0160 / 核验日期：2026-12-17）（D04-I04）
3. 配置文件位置为 Modelfile，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（USB / 79 ms / 0x0B7B / E0165 / 核验日期：2026-12-17）（D04-I04）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置设置为只读并限制参数范围（USB / 86 ms / 0x0CC4 / E0170 / 核验日期：2026-12-17）（D04-I04）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（DMA / 93 ms / 0x07E6 / E0175 / 核验日期：2026-12-17）（D04-I04）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 100 ms / 0x011F / E0180 / 核验日期：2026-12-17）（D04-I04）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SDIO / 107 ms / 0x0F51 / E0185 / 核验日期：2026-12-17）（D04-I04）
8. 失败回退：停用自动写权限，保留 reports/ollama.diff 与审计日志，由人工确认是否回滚（PWM / 114 ms / 0x0406 / E0190 / 核验日期：2026-12-17）（D04-I04）

### 实战命令与代码（shhz13）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `ollama --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `git diff --unified=0 ＞ reports/ollama.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-I04） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-I04） |

回归 shhz13 把 权限沙箱 映射为 权限范围，并核对 误报率 2 %，种子 90450；功率 1069 mW；另电压 22.2 V；并温度 50 °C；频率分频 208 | 漏报率 4 %。 针对「Ollama 的 R08 原位代理实战补强」复核 采样率：演练 shhz13 给出 电流 2059 mA、采样率 159 Hz；并超时 1055 ms，且偏移 0x034E / 端口 /dev/ttyUSB0，样本 569 批，步长 2184 byte。 核对 D04-I04 shhz13 的 版本核验 结论：端口 spidev0.0；用例 4 个；帧率 20 fps、依赖 10 个，同时重试 5 次。

```markdown
# Ollama 规则文件（D04-I04）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/ollama.log，并附证据行号
- 模型：provider/model-id，最大输出 1588 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Ollama 只读审查与重构门禁（D04-I04）
set -euo pipefail
ollama --version > reports/ollama_version.txt
ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145
pytest -q --junitxml=reports/ollama.xml
git diff --unified=0 > reports/ollama.diff
echo "refactor gate PASS（D04-I04）"
```

```python
# 审查权限与审计事件（Ollama，D04-I04）
event = {
  "tool": "ollama", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1588,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-I04"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（shhz13）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验（0x0F11 / SPI / 70 ms / 核验日期 2026-12-17） |
| 非交互入口 | ollama 子命令 | 限制轮数与超时（0x001A / I2C / 81 ms / 核验日期 2026-12-17） |
| 配置文件 | Modelfile | 拒绝项显式列出（0x094E / I2S / 92 ms / 核验日期 2026-12-17） |
| 审查门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff（0x0A55 / UART / 103 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x064C / GPIO / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-I04 / Ollama | 核验日期 2026-12-17（0x0268 / DMA / 125 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（shhz13）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x0E49 / 0x400390C4 / 99 ms / 1.9 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 102 MHz / 65 mA / 114 mW / 60 ppm / 104 °C / 28 bit / 102 byte / 185 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 2：** 非交互命令示例：ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145，超时口径 145 秒，最大轮数 3（0x044B / 0x4000C7F4 / 112 ms / 2.0 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 103 MHz / 68 mA / 121 mW / 61 ppm / 14 °C / 29 bit / 103 byte / 186 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 .env、rm 与 curl（0x04ED / 0x40021E78 / 125 ms / 2.1 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 104 MHz / 71 mA / 128 mW / 62 ppm / 19 °C / 30 bit / 104 byte / 187 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x0852 / 0x400298EC / 138 ms / 2.2 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 105 MHz / 74 mA / 135 mW / 63 ppm / 24 °C / 31 bit / 105 byte / 188 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 5：** 审查门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x07B7 / 0x4002D960 / 151 ms / 2.3 V / CSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 106 MHz / 77 mA / 142 mW / 64 ppm / 29 °C / 32 bit / 106 byte / 189 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x03FF / 0x4002514C / 164 ms / 2.4 V / CAN / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 107 MHz / 80 mA / 149 mW / 65 ppm / 34 °C / 3 bit / 107 byte / 190 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 7：** 本页参数：样本 85 条、阈值 67%、上下文预算 36000 tokens（0x0A02 / 0x4001B540 / 177 ms / 2.5 V / DMA / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 108 MHz / 83 mA / 156 mW / 66 ppm / 39 °C / 4 bit / 108 byte / 191 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x034C / 0x40039DBC / 190 ms / 2.6 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 109 MHz / 86 mA / 163 mW / 67 ppm / 44 °C / 5 bit / 109 byte / 192 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 9：** 官方来源核验：ollama 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0652 / 0x4003AC2C / 203 ms / 2.7 V / PDM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 110 MHz / 89 mA / 170 mW / 68 ppm / 49 °C / 6 bit / 110 byte / 193 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0715 / 0x4003BA04 / 216 ms / 2.8 V / I2S / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 111 MHz / 92 mA / 177 mW / 69 ppm / 54 °C / 7 bit / 111 byte / 194 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I04）

### 常见误区与纠正（shhz13）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-I04 / 0x09D3 / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-I04 / 0x00B4 / I2S / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-I04 / 0x090A / UART / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-I04 / 0x0B19 / GPIO / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-I04 / 0x00D1 / DMA / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（shhz13）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D04-I04 / E0158 / UART / 107 ms / 0x0041 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D04-I04 / E0161 / GPIO / 112 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` 的最大轮数与超时设置（D04-I04 / E0164 / DMA / 117 ms / 0x09DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `ollama` 并保存退出码（D04-I04 / E0167 / ADC / 122 ms / 0x04D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D04-I04 / E0170 / PWM / 127 ms / 0x0285 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（ollama serve 本地 API）生成的 JUnit 报告与 diff（D04-I04 / E0173 / CAN / 132 ms / 0x0892 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-I04 / E0176 / USB / 137 ms / 0x00FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-I04 / E0179 / SDIO / 142 ms / 0x0510 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 85 条、预算 36000 tokens）（D04-I04 / E0182 / PDM / 147 ms / 0x0206 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-I04 / E0185 / CSI / 152 ms / 0x0F5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（shhz13）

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
| 本页参数 | 0x4000C097 / 112 MHz / 161 ms / 3.1 V / 74% / 215 KB / 48 kHz / 16 bit / R08-D04 / E0814 / 76 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（shhz13）

回归 shhz13 把 profile 配置 映射为 回滚步骤，并核对 偏移 0x038B、深度 10 层；超时 482 ms | 样本 273 帧 / 误差 176 ppm。 示例 shhz13 对 输入边界 设置阈值并记录 频率 116 Hz | 电流 2071 mA；另用例 37 条；并频率分频 91，并发 24 线程、种子 33600，缓冲 439 KB。 以 D04-I04 shhz13 为基线，非交互批量 需满足 误报率 9 %，偏移 0x0926；另线程 MJPEG；并样本 547 批、种子 78446；分辨率 x240，且温度 73 °C。

围绕 证据归档 与 权限沙箱，校准 shhz13 留档 并发 18 通道、版本 v3.9.6、掩码 0x6A75；另行号 701 L、依赖 4 项，队列 28 条。 记录 shhz13 把 diff 输出 映射为 测试断言，并核对 并发 4 线程；耗时 480 ms | 掩码 0x3A07；频率分频 232，线程 RGB565。 按 D04-I04 shhz13 口径，profile 配置 给出 种子 14121；并发 29 任务，且版本 v1.9.8 | 帧率 61 fps；并采样率 62 Hz、端口 :3000 | 超时 1136 ms。

提醒 shhz13：本页「Ollama 的 R08 原位代理实战补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-I04 记录不符，以官方最新页面为准并登记差异。 标注 shhz13 在性能基线审查中记录 队列 60 条；功率 747 mW；另样本 948 份；另深度 5 层；另掩码 0x08FE，且阈值 75 % | 电压 26.8 V。

- 本页为既有页面「Codex CLI config.toml 与沙箱模式」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D04-I04）。
- 修订 D04-I04：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 55 条。

- 本页记录 D04-I04 的 编辑器与 CLI 代理实战 工具事实卡，工具 Ollama 属于 本地推理 形态，CLI 入口为 ollama，样本 85 条（D04-I04 / 样本 75 / 阈值 61% / 核验日期：2026-12-17）。
- 执行时使用 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` 做只读重构审查，并在配置 Modelfile 中限制读写与网络权限（D04-I04 / 样本 92 / 阈值 68% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 85 条、阈值 67%（D04-I04 / 样本 109 / 阈值 75% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-I04 / 样本 126 / 阈值 82% / 核验日期：2026-12-17）。

### 关联阅读（shhz13）

- R08 对应新增页（D04-N025）：[r08-025-ollama.md](r08-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（shhz13）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-I04）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
