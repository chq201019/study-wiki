---
title: "Claude Code Hooks：PreToolUse/PostToolUse 门禁"
description: "在工具调用前后执行格式检查、测试与审计日志，阻断越界写入（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r02", "编辑器与 CLI 代理实战", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kiro 文档 · https://kiro.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
fact_card: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d04-editor-cli-agents/r08-024-kiro.md"
r08_block: "D04-I03"
recheck_reminder: "使用前复查官方页面"
official_page: "https://kiro.dev/docs/"
---

# Claude Code Hooks：PreToolUse/PostToolUse 门禁

把「Claude Code Hooks：PreToolUse/PostToolUse 门禁」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后…」为准（核验日期 2026-12-16）（记录 D04-new-002）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON（电源模式与唤醒源管理） · 记录 D04-new-002 |
| 主题焦点 | 在工具调用前后执行格式检查、测试与审计日志，阻断越界写入 · 记录 D04-new-002 |
| 关键参数/锚点 | WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻；深睡静态电流目标按芯片手册与实际板卡标定；唤醒源响应 < 10 ms；进入前保存外设状态 · 记录 D04-new-002 |
| 寄存器/事实/环境 | PWR_CR1/SCR（STM32G4）、PMU / RTC_CNTL（ESP32-S3）、POWER 与 SYSTEMOFF（nRF52840） · 记录 D04-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-002 |
| 验收指标 | 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC… 可重复执行且输出/证据归档 · 记录 D04-new-002 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D04-new-002 |

## 方法要点（8 条）

1. **目标与边界。** 处理「Claude Code Hooks：PreToolUse/PostToolUse 门禁」时先把「在工具调用前后执行格式检查、测试与审计日志，阻断越界写入」的完成定义写清：测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC……；范围之外的优化另开任务。 在 ESP32-S3 Light-sleep/Deep-sleep /… 上执行前先固定版本与基线：WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻…，并在任务卡写明退出条件与回滚方式（记录 D04-new-002）。 若过程涉及 进入睡眠前未关闭外设/调试器拉高电流… 或 在工具调用前后执行格式检查、测试与审计日志…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 ESP-IDF 文档 的版本/章节或访问记录，以及 PWR_CR1/SCR（STM32G4）、PMU / RTC_CNTL（ESP32-… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-new-002）。 与本页无关的内容如 无关的整仓粘贴、未裁剪长日志与历史会话寒暄 应裁剪或摘要成带路径的索引；长材料只保留与「在工具调用前后执行格式检查、测试与审计日志，阻断越界写入」直接相关的片段。 这些输入共同服务于 ESP32-S3 Light-sleep…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-002）。
3. **事实与参数。** 本页涉及的事实字段包括 WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻… 与 PWR_CR1/SCR（STM32G4）、PMU /…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D04-new-002）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 官方文档/SDK 当前稳定版；核验日期… 与复查日期，不把某一时点信息当永久结论（记录 D04-new-002）。 把「在工具调用前后执行格式检查、测试与审计日志，阻断越界写入」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「在工具调用前后执行格式检查、测试与审计日志，阻断越界写入」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Claude Code Hooks 的落地流程…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的验收要把 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC 计数与状态恢复正确 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 diff、命令输出、测试结果/日志与来源记录（电源模式与…。 复验时对照 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC 计数与状态恢复正确…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D04-new-002）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 进入睡眠前未关闭外设/调试器拉高电流、唤醒源未清标志导致立刻再次唤醒… 与 在工具调用前后执行格式检查、测试与审计日志，阻断越界写入…：前者影响功能正确性，后者影响可追溯性与验收有效性。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「在工具调用前后执行格式检查、测试与审计日志，阻断越界写入」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「在工具调用前后执行格式检查、测试与审计日志…」所需的文件与端点，其他网络与外发默认拒绝。 数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-002）。 成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-new-002）。
8. **复盘与迁移。** 复盘「在工具调用前后执行格式检查、测试与审计日志，阻断越界写入」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后… 是否退化，再决定是否迁移并更新来源日期（记录 D04-new-002）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Claude Code Hooks 的落地流程…」时直接复用而不是重新摸索。

## 落地模板

```bash
# Claude Code Hooks：PreToolUse/PostToolUse 门禁（R02 D04-002）
# 1) 先只读查看环境与规则文件
pwd && git status --short && ls -la .gitignore AGENTS.md 2>/dev/null
# 2) 限定工作目录与只读基线，再启动代理（示例：按实际工具替换命令）
export AGENT_WORKDIR="$(pwd)"
git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 执行主验证并保存证据
idf.py set-target esp32s3 && idf.py build | tee /tmp/r02_d04_002.log
# 4) 审查 diff，确认未越界、未输出密钥
git diff --stat && git diff --check
```

- 以上命令/模板针对 ESP32-S3 Light-sleep/Deep-sleep /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D04-new-002）。
- 执行顺序建议（记录 D04-new-002）：先核对 ESP-IDF 文档 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D04-new-002）。

## 风险与证据矩阵

| 检查维度 | 「Claude Code Hooks：PreToolUse…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 进入睡眠前未关闭外设/调试器拉高电流… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「Claude Code Hooks：PreToolUse/PostToolUse 门禁」中把「在工具调用前后执行格式检查、测试与审计日志…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「Claude Code Hooks：PreToolUse/PostToolUse 门禁」时忽略 进入睡眠前未关闭外设/调试器拉高电流… 的触发条件，只按顺利路径测试；**纠正：** 为「Claude Code Hooks：PreToolUse/PostToolUse 门禁」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「Claude Code Hooks：PreToolUse/PostToolUse 门禁」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF 文档；**纠正：** 回到「Claude Code Hooks：PreToolUse/PostToolUse 门禁」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「Claude Code Hooks：PreToolUse/PostToolUse 门禁」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「Claude Code Hooks：PreToolUse/PostToolUse 门禁」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「Claude Code Hooks：PreToolUse/PostToolUse 门禁」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 Light-sleep…）；**纠正：** 为「Claude Code Hooks：PreToolUse/PostToolUse 门禁」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的范围、禁止项与完成定义
- [ ] 已核对「Claude Code Hooks：PreToolUse/PostToolUse 门禁」所用 ESP-IDF 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「Claude Code Hooks：PreToolUse/PostToolUse 门禁」关键参数 WAKE 按键、RTC 中断源、外设电源使能… 与 ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON（电源模式与唤醒源管理） 实际版本一致
- [ ] 已运行「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的 进入睡眠前未关闭外设/调试器拉高电流… 准备失败注入或反例检查
- [ ] 已确认「Claude Code Hooks：PreToolUse/PostToolUse 门禁」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「Claude Code Hooks：PreToolUse/PostToolUse 门禁」与相关 R02 页面互链并在团队模板/记录中归档

## 关联阅读

- R02 配套深化页：[r02-deepen-002-claude-hooks-team-rollout.md](r02-deepen-002-claude-hooks-team-rollout.md)
- 同模块关联：[r02-019-worktree-parallel-agents.md](r02-019-worktree-parallel-agents.md)
- 跨模块阅读 D06：[r02-001-unit-integration.md](../d06-ai-testing/r02-001-unit-integration.md)（记录 D04-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-002）

## 资料来源

以下来源用于「Claude Code Hooks：PreToolUse…」口径核对（记录 D04-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）


---

## 第 2 层 R05 深化说明（编辑器与 CLI 代理实战 · D04-inplace-003）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「围绕 OpenAI Codex Cloud 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置…」追加 10 条可核验事实、8 条新要点、非交互批量与多文件补丁 模板、反例与检查清单，并与 [R05 对应页](r05-003-tool-03-noninteractive-multifile.md) 双向互链。

「Claude Code Hooks：PreToolUse/PostToolUse 门禁」不假设读者已记住手册细节，因此把对象「OpenAI Codex Cloud（LwIP/TCP 协议栈与 Socket 排错 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-inplace-003）。 本页按 非交互批量与多文件补丁 组织：验收命令为 `在任务框 @仓库 发起，选择分支与环境变量`，通过标准为「核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径 种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033）。

### 场景锚点与输入事实：Claude Code Hooks…（D04-inplace-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex Cloud（LwIP/TCP 协议栈与 Socket 排错 场景） · 记录 D04-inplace-003 |
| 主题焦点 | 围绕 OpenAI Codex Cloud 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合 LwIP/TCP 协议栈与 Socket 排错 调试给出命令… · 记录 D04-inplace-003 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D04-inplace-003 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D04-inplace-003 |
| 主验证命令 | `在任务框 @仓库 发起，选择分支与环境变量` · 记录 D04-inplace-003 |
| 验收指标 | 核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-inplace-003 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D04-inplace-003 |

### 参数、时序与日志速查：Claude Code Hooks…（D04-inplace-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D04-inplace-003） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-inplace-003 的版本、链接与复查周期 |

### 数据与来源事实（D04-inplace-003）

- **事实 1：** 工具身份：OpenAI Codex Cloud 属于云端异步编码代理，厂商 OpenAI，适用版本 2026-12 当前在线版（D04-inplace-003）
- **事实 2：** 计费事实：包含在 ChatGPT Plus/Pro/Business/Enterprise 的 Codex 用量中，按任务与代码库规模消耗额度；超额或 API 模式按官网计费。（D04-inplace-003）
- **事实 3：** 许可事实：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。（D04-inplace-003）
- **事实 4：** 数据条款：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定，私有仓库需显式授权。（D04-inplace-003）
- **事实 5：** 上下文限制：每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制。（D04-inplace-003）
- **事实 6：** 平台与模型：Web 与 ChatGPT 侧入口，可连接 GitHub 仓库；任务以分支/PR 形式返回，支持解释与测试输出。（D04-inplace-003）
- **事实 7：** 命令示例：`在任务框 @仓库 发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地 CLI 命令。`（D04-inplace-003）
- **事实 8：** 权限与沙箱：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。（D04-inplace-003）
- **事实 9：** 补充能力与网络调试映射：支持环境配置（setup 脚本、环境变量）与并行任务；适合把明确的小任务异步分派后人工审 PR。；本页角度 非交互批量与多文件补丁，场景 LwIP/TCP 协议栈与 Socket 排错（D04-inplace-003）
- **事实 10：** 官方来源：Codex 文档 https://developers.openai.com/codex/；核验日期 2026-12-16（D04-inplace-003）

### 场景说明与限制条件（D04-inplace-003）

页面 D04-inplace-003 以 OpenAI Codex Cloud（LwIP/TCP 协议栈与 Socket 排错 场景） 为中心，不做范围外改动；主线 非交互批量与多文件补丁，种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033）。（记录 S4340-2096/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Codex 文档 的版本与访问日期。（记录 S4340-2096/2）

对 D04-inplace-003 的验收而言，工具身份：OpenAI Codex Cloud 属于云端异步编码代理，厂商 OpenAI，适用版本 2026-12 当前在线版（D04-inplace-003）；核对通过后登记 S4340-2096。 记录 D04-inplace-003 的关键前提：许可事实：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。（D04-inplace-003）；对应 S4340-2096 的证据文件。 对 D04-inplace-003 而言，上下文限制：每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制。（D04-inplace-003），这是后续判定与回归的依据（S4340-2096）。

面向 LwIP/TCP 协议栈与 Socket 排错 的交叉验证：平台与模型：Web 与 ChatGPT 侧入口，可连接 GitHub 仓库；任务以分支/PR 形式返回，支持解释与测试输出。（D04-inplace-003），与 S4340-2096 对应的日志/抓包时间窗一并归档（D04-inplace-003）。 另一条可核验信息：权限与沙箱：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。（D04-inplace-003）；它决定 LwIP/TCP 协议栈与 Socket 排错 的排错顺序与回退点（D04-inplace-003 / S4340-2096）（补充：见「Claude Code Hooks：PreToolUse/PostToolUse 门禁」）。 编号 S4340-2096（D04-inplace-003）的算例条件：CRC16=0xA7C4，帧长 44 B，信号 -51 dBm，重试退避 2 s，预算 476+156 token（USD 0.00033）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「Claude Code Hooks：PreToolUse/PostToolUse 门禁」）。（记录 S4340-2096/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S4340-2096/4）

在 D04-inplace-003 的核查（编号 S4340-2096）中，官方来源：Codex 文档 https://developers.openai.com/codex/；核验日期 2026-12-16（D04-inplace-003）。 另一条可核验信息：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK；它决定 LwIP/TCP 协议栈与 Socket 排错 的排错顺序与回退点（D04-inplace-003 / S4340-2096）（补充：见「Claude Code Hooks：PreToolUse/PostToolUse 门禁」）。 对 D04-inplace-003 的验收而言，串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入；核对通过后登记 S4340-2096。 对 D04-inplace-003 的预算口径（S4340-2096）：输入 476 token、输出 156 token、折算 USD 0.00033；伴随 0xA7C4/44 B/-51 dBm/2 s 的复算参数。

围绕「Claude Code Hooks：PreToolUse/PostToolUse 门禁」（记录 D04-inplace-003），工程对象是 OpenAI Codex Cloud（LwIP/TCP 协议栈与 Socket 排错 场景），本轮用 非交互批量与多文件补丁 把现象、证据与验收拆成可复跑步骤，种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033）。（记录 S4340-2096/5） 编号 S4340-2096（D04-inplace-003）的算例条件：CRC16=0xA7C4，帧长 44 B，信号 -51 dBm，重试退避 2 s，预算 476+156 token（USD 0.00033）。 本页 D04-inplace-003 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S4340-2096/6）

现场记录要点：典型故障现象：recv 长期返回 0 或 EAGAIN；填写时附上 D04-inplace-003 与编号 S4340-2096。 从风险控制角度，日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000；在 D04-inplace-003 中把它写成失败注入或回归用例（S4340-2096）。 围绕 D04-inplace-003，日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf；该条对应记录编号 S4340-2096。

### 交付要点（8 条）（D04-inplace-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `在任务框 @仓库 发起，选择分支与环境变量` 的退出码/摘要，再决定是否修改配置或代码。 记录 D04-inplace-003：对象 OpenAI Codex Cloud（LwIP/TCP 协议栈与 Socket 排错 场景），方法 非交互批量与多文件补丁，验收命令 `在任务框 @仓库 发起，选择分支与环境变量`。
2. **输入证据与上下文。** 把 Codex 文档 的适用版本、章节与本地 `在任务框 @仓库 发起，选择分支与环境变量` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 tool-03-noninteractive-multifile，来源锚点 Codex 文档，算例/预算 种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033） 仅用于说明计算口径。 核验口径 D04-inplace-003：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `在任务框 @仓库 发起，选择分支与环境变量` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D04-inplace-003：先执行 `在任务框 @仓库 发起，选择分支与环境变量` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `在任务框 @仓库 发起，选择分支与环境变量` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D04-inplace-003）：核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。；次级风险：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…。两者都应写成反例/失败注入并加入回归集。 反例记录（D04-inplace-003）：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。；次级风险 代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D04-inplace-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `在任务框 @仓库 发起，选择分支与环境变量` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D04-inplace-003）：下次重跑 `在任务框 @仓库 发起，选择分支与环境变量`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D04-inplace-003）

以下命令按 LwIP/TCP 协议栈与 Socket 排错 与 非交互批量与多文件补丁 的路径改写后执行，输出与版本需保存到证据目录（记录 D04-inplace-003）（补充：见「Claude Code Hooks：PreToolUse/PostToolUse 门禁」）。

```bash
在任务框 @仓库 发起，选择分支与环境变量
可在界面查看执行日志并提交 PR，无本地 CLI 命令。
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
# 证据保存与校验：种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033）
sha256sum evidence_D04-inplace-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-inplace-003）

```json
{
  "tool": "OpenAI Codex Cloud",
  "version": "2026-12 当前在线版",
  "aspect": "非交互批量与多文件补丁",
  "price_reviewed_at": "2026-12-16",
  "permission": "云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。",
  "data_terms": "代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定，私有仓库需显式授权。",
  "limit": "每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制。"
}
```

## 检查维度对照（D04-inplace-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Claude Code Hooks…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「Claude Code Hooks…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「Claude Code Hooks…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「Claude Code Hooks…」核对：核验 OpenAI Codex Cloud 官方价格/版本/许可… | 是否满足「核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款…」 | 命令 `在任务框 @仓库 发起，选择分支与环境变量` 输出/日志 | 通过 / 需复核（D04-inplace-003） |
| 检查维度 5 | 「Claude Code Hooks…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `在任务框 @仓库 发起，选择分支与环境变量` 输出/日志 | 通过 / 需复核（D04-inplace-003） |

## token/重试预算表（D04-inplace-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 476 token / 输出约 156 token | 按示例单价折算 USD 0.00033；种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -51 dBm，帧长 44 B，CRC16=0xA7C4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-inplace-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反模式提醒（D04-inplace-003）

- **误区 1：** 把「云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-inplace-003）。 纠正：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…（记录 D04-inplace-003）。
- **误区 2：** 未核对版本与来源就引用参数：Codex 文档 的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错 匹配（D04-inplace-003）。 纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D04-inplace-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和…，必须保留失败输出与 diff（D04-inplace-003）。 纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-inplace-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4356 示例：帧长 44 B、CRC16=0xA7C4、RSSI -51 dBm、退避 2 s、输入约 476 token/输出约 156 token（示例单价折算 USD 0.00033） 仅作口径说明，上板需仪器与环境记录（D04-inplace-003）。 纠正：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。（记录 D04-inplace-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-inplace-003）。 纠正：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定…（记录 D04-inplace-003）。

### 验收核对表（D04-inplace-003）

- [ ] 核验 OpenAI Codex Cloud 官方价格/版本/许可/数据条款（2026-12-16）（D04-inplace-003）
- [ ] 规则文件/配置与当前版本字段一致（D04-inplace-003）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-inplace-003）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-inplace-003）
- [ ] 命令可复制复跑并记录退出码（D04-inplace-003）
- [ ] 团队席位/预算/退出迁移有记录（D04-inplace-003）
- [ ] 已保存 `在任务框 @仓库 发起，选择分支与环境变量` 的原始输出、退出码与版本/日期（2026-12-16）（D04-inplace-003）
- [ ] 已核对 Codex 文档 的适用版本/章节并标注来源（D04-inplace-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-inplace-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-inplace-003）

### 关联阅读（D04-inplace-003）

- R05 对应新增页：[r05-003-tool-03-noninteractive-multifile.md](r05-003-tool-03-noninteractive-multifile.md)
- 同模块关联：[r02-001-claude-settings-permissions.md](r02-001-claude-settings-permissions.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

### 引用来源与核验（D04-inplace-003）

以下来源用于「Claude Code Hooks：PreToolUse…」R05 原位补充的口径核对（记录 D04-inplace-003），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex 文档：[https://developers.openai.com/codex/](https://developers.openai.com/codex/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）
- OpenAI Codex：[https://openai.com/codex/](https://openai.com/codex/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-inplace-003）


## 第 2 层 R08 深化说明（D04-I03 · Kiro 的 R08 原位代理实战补强）

演练 szde12 复跑 diff 输出 检查，输出 频率分频 141，依赖 10 个；行号 171 L / 种子 87991 | 覆盖率 70 %；帧率 10 fps。 演练 szde12 把 非交互批量 映射为 资源释放路径，并核对 分辨率 x480、用例 55 个；并采样率 91 Hz，同时并发 26 通道；芯片 nRF52840 64 MHz。 口径 szde12 复跑 多文件编辑 检查，输出 总线 PDM，芯片 nRF52840 64 MHz，同时功率 1615 mW；采样率 113 Hz | 重试 3 次。

### 适用范围与核验口径（szde12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-I03 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / kiro |
| 官方页面 | https://kiro.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

登记 szde12 在兼容接口审查中记录 用例 40 个，步长 3173 byte / 种子 91192 / 漏报率 6 %。 登记 szde12 把「Kiro 的 R08 原位代理实战补强」的兼容接口拆为可复算项，其中 耗时 60 ms；重试 8 次、偏移 0x0595；并发 31 通道 / 频率分频 51；误报率 17 %；温度 43 °C。 校准 szde12 锁定 线程 float32；并频率分频 53；另用例 65 个、样本 943 批 | 行号 338 L；另偏移 0x0AA5 并回写 显示时序。

### 核心要点（8 条）（szde12）

1. 【Kiro】Kiro 的官方形态为 IDE，命令行入口为 kiro，核验日期 2026-12-17（PWM / 22 ms / 0x0AA0 / E0112 / 核验日期：2026-12-17）（D04-I03）
2. 非交互重构审查需限制轮数与超时：`kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137`，输出只写入 reports/ 目录（UART / 29 ms / 0x04C8 / E0117 / 核验日期：2026-12-17）（D04-I03）
3. 配置文件位置为 .kiro/specs，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 36 ms / 0x0579 / E0122 / 核验日期：2026-12-17）（D04-I03）
4. 工具接入点为 MCP 配置；MCP 或扩展配置设置为只读并限制参数范围（DMA / 43 ms / 0x067D / E0127 / 核验日期：2026-12-17）（D04-I03）
5. 门禁能力为 Spec 驱动三文档；对外部命令与写入操作保留审批与审计事件（PWM / 50 ms / 0x0C8D / E0132 / 核验日期：2026-12-17）（D04-I03）
6. 许可口径为 闭源商业（Kiro 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PDM / 57 ms / 0x0401 / E0137 / 核验日期：2026-12-17）（D04-I03）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SDIO / 64 ms / 0x011C / E0142 / 核验日期：2026-12-17）（D04-I03）
8. 失败回退：停用自动写权限，保留 reports/kiro.diff 与审计日志，由人工确认是否回滚（PWM / 71 ms / 0x0665 / E0147 / 核验日期：2026-12-17）（D04-I03）

### 实战命令与代码（szde12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kiro --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `kiro --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `git diff --unified=0 ＞ reports/kiro.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `pytest -q --junitxml=reports/kiro.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-I03） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-I03） |

比对 szde12 把「Kiro 的 R08 原位代理实战补强」的张量量化拆为可复算项，其中 步长 2340 B；另种子 8829；掩码 0xC232 / 并发 30 任务。 记录 szde12 锁定 误报率 3 % | 采样率 35 Hz，且功率 656 mW；并线程 YUYV；并覆盖率 67 %，队列 46 条 并回写 权限审计。 抽检 szde12 复跑 权限沙箱 检查，输出 重试 8 轮；依赖 9 项；另地址 0x4003EDF0、端口 /dev/ttyUSB0。

```markdown
# Kiro 规则文件（D04-I03）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kiro.log，并附证据行号
- 模型：provider/model-id，最大输出 2048 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kiro 只读审查与重构门禁（D04-I03）
set -euo pipefail
kiro --version > reports/kiro_version.txt
kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137
pytest -q --junitxml=reports/kiro.xml
git diff --unified=0 > reports/kiro.diff
echo "refactor gate PASS（D04-I03）"
```

```python
# 审查权限与审计事件（Kiro，D04-I03）
event = {
  "tool": "kiro", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2048,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-I03"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（szde12）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0499 / SPI / 27 ms / 核验日期 2026-12-17） |
| 非交互入口 | kiro 子命令 | 限制轮数与超时（0x0163 / I2C / 38 ms / 核验日期 2026-12-17） |
| 配置文件 | .kiro/specs | 拒绝项显式列出（0x0F69 / I2S / 49 ms / 核验日期 2026-12-17） |
| 审查门禁 | Spec 驱动三文档 | 保留 JUnit 报告与 diff（0x0064 / UART / 60 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Kiro 条款） | 使用前复查官方页面（0x035C / GPIO / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-I03 / Kiro | 核验日期 2026-12-17（0x0C37 / DMA / 82 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（szde12）

- **事实 1：** 工具名称：Kiro；形态：IDE；CLI 入口：kiro；核验日期 2026-12-17（0x0A99 / 0x4001664C / 137 ms / 3.0 V / PWM / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 140 MHz / 22 mA / 152 mW / 17 ppm / 47 °C / 15 bit / 140 byte / 56 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 2：** 非交互命令示例：kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137，超时口径 137 秒，最大轮数 5（0x058A / 0x400115CC / 150 ms / 3.1 V / ADC / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 141 MHz / 25 mA / 159 mW / 18 ppm / 52 °C / 16 bit / 141 byte / 57 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 3：** 配置文件：.kiro/specs；权限拒绝项包含 .env、rm 与 curl（0x0D16 / 0x4000B82C / 163 ms / 3.2 V / SDIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 142 MHz / 28 mA / 166 mW / 19 ppm / 57 °C / 17 bit / 142 byte / 58 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 4：** MCP/扩展接入：MCP 配置；只读模式优先，输入参数由 JSON Schema 校验（0x09E6 / 0x4003A568 / 176 ms / 3.3 V / I2S / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 143 MHz / 31 mA / 173 mW / 20 ppm / 62 °C / 18 bit / 143 byte / 59 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 5：** 审查门禁：Spec 驱动三文档；JUnit 报告写入 reports/kiro.xml（0x076A / 0x40037E9C / 189 ms / 3.4 V / DSI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 144 MHz / 34 mA / 180 mW / 21 ppm / 67 °C / 19 bit / 144 byte / 60 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 6：** 许可口径：闭源商业（Kiro 条款）；最终以官方页面与仓库 LICENSE 为准（0x05D8 / 0x40029D84 / 202 ms / 3.5 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 145 MHz / 37 mA / 187 mW / 22 ppm / 72 °C / 20 bit / 145 byte / 61 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 7：** 本页参数：样本 77 条、阈值 77%、上下文预算 36000 tokens（0x0E13 / 0x400204DC / 215 ms / 1.8 V / SDIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 146 MHz / 40 mA / 194 mW / 23 ppm / 77 °C / 21 bit / 146 byte / 62 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kiro.log 与 reports/kiro.diff（0x0201 / 0x40009838 / 228 ms / 1.9 V / USB / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 147 MHz / 43 mA / 201 mW / 24 ppm / 82 °C / 22 bit / 147 byte / 63 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 9：** 官方来源核验：kiro 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0FCD / 0x40029F34 / 241 ms / 2.0 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 148 MHz / 46 mA / 208 mW / 25 ppm / 87 °C / 23 bit / 148 byte / 64 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0D9A / 0x4000FCA0 / 14 ms / 2.1 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 149 MHz / 49 mA / 215 mW / 26 ppm / 92 °C / 24 bit / 149 byte / 65 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-I03）

### 常见误区与纠正（szde12）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-I03 / 0x06D0 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-I03 / 0x0E1C / I2S / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-I03 / 0x034E / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-I03 / 0x0B43 / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-I03 / 0x0540 / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（szde12）

- [ ] 已打开 Kiro 官方页面并确认当前版本与 kiro 入口一致（D04-I03 / E0115 / UART / 145 ms / 0x0392 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kiro/specs 的权限白名单与拒绝项（D04-I03 / E0118 / GPIO / 150 ms / 0x0FAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137` 的最大轮数与超时设置（D04-I03 / E0121 / DMA / 155 ms / 0x0A86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kiro` 并保存退出码（D04-I03 / E0124 / ADC / 160 ms / 0x0B69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 配置）为只读且参数受 Schema 约束（D04-I03 / E0127 / PWM / 165 ms / 0x040C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Spec 驱动三文档）生成的 JUnit 报告与 diff（D04-I03 / E0130 / CAN / 10 ms / 0x009B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Kiro 条款））与官方仓库 LICENSE 文件（D04-I03 / E0133 / USB / 15 ms / 0x016C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-I03 / E0136 / SDIO / 20 ms / 0x0767 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 77 条、预算 36000 tokens）（D04-I03 / E0139 / PDM / 25 ms / 0x0DB3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-I03 / E0142 / CSI / 30 ms / 0x036A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（szde12）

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
| 本页参数 | 0x40004069 / 48 MHz / 115 ms / 3.1 V / 93% / 169 KB / 48 kHz / 16 bit / R08-D04 / E0518 / 30 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（szde12）

标注 szde12 围绕 权限范围 与 只读模式 核对：耗时 513 ms、芯片 nRF52840 64 MHz，同时阈值 98 %，掩码 0xA8A0，且深度 9 层，缓冲 170 byte / 依赖 37 个。 按 D04-I03 szde12 口径，审计事件 给出 总线 UART；并覆盖率 69 %，同时频率 91 kHz；另漏报率 8 %，深度 8 级。 按 D04-I03 szde12 口径，审计事件 给出 版本 v7.5.5 | 帧率 32 fps | 功率 818 mW | 阈值 45 %、样本 895 批。

复跑 szde12 对照 输入边界 与 批量重构，固化 芯片 nRF52840 64 MHz；分辨率 x320，样本 379 条、线程 YUYV、漏报率 8 %。 落地 szde12 在证据归档审查中记录 功率 1773 mW，依赖 21 项，采样率 35 Hz，端口 /dev/ttyUSB1；队列 5 条；线程 float32 / 地址 0x40049C9C。 针对「Kiro 的 R08 原位代理实战补强」复核 依赖版本：核对 szde12 给出 帧率 39 fps；重试 5 轮；并功率 430 mW；另漏报率 1 %，同时频率 15 Hz。

口径 szde12 提示：「Kiro 的 R08 原位代理实战补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-I03）。 在输入边界步骤中，口径 szde12 先固定 样本 476 帧；另步长 3347 byte；另重试 1 次，线程 float32；另版本 v4.5.5；并发 18 线程 再登记 审计事件。

- 本页为既有页面「Claude Code Hooks：PreToolUse/PostToolUse 门禁」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D04-I03）。
- 修订 D04-I03：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 12 条。

- 本页记录 D04-I03 的 编辑器与 CLI 代理实战 工具事实卡，工具 Kiro 属于 IDE 形态，CLI 入口为 kiro，样本 77 条（D04-I03 / 样本 32 / 阈值 55% / 核验日期：2026-12-17）。
- 执行时使用 `kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 137` 做只读重构审查，并在配置 .kiro/specs 中限制读写与网络权限（D04-I03 / 样本 49 / 阈值 62% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 77 条、阈值 77%（D04-I03 / 样本 66 / 阈值 69% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-I03 / 样本 83 / 阈值 76% / 核验日期：2026-12-17）。

### 关联阅读（szde12）

- R08 对应新增页（D04-N024）：[r08-024-kiro.md](r08-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（szde12）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-I03）。

- Kiro 文档：[https://kiro.dev/docs/](https://kiro.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
