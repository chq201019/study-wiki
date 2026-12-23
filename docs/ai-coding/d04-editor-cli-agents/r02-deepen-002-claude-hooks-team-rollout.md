---
title: "深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单"
description: "团队落地与评审清单：围绕「Claude Code Hooks：PreToolUse/PostToolUse 门禁」补充失败证据、对比维度、团队清单或实测记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单

面对「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」，更可靠的做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「团队落地与评审清单：围绕「Claude Code Hooks：PreToolUse…」展开。本页锚点：WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后…」为准（核验日期 2026-12-16）（记录 D04-deepen-002）。

## 输入与约束锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON（电源模式与唤醒源管理） · 记录 D04-deepen-002 |
| 主题焦点 | 团队落地与评审清单：围绕「Claude Code Hooks：PreToolUse/PostToolUse 门禁」补充失败证据、对比维度、团队清单或实测记录 · 记录 D04-deepen-002 |
| 关键参数/锚点 | WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻；深睡静态电流目标按芯片手册与实际板卡标定；唤醒源响应 < 10 ms；进入前保存外设状态 · 记录 D04-deepen-002 |
| 寄存器/事实/环境 | PWR_CR1/SCR（STM32G4）、PMU / RTC_CNTL（ESP32-S3）、POWER 与 SYSTEMOFF（nRF52840） · 记录 D04-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-002 |
| 验收指标 | 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC… 可重复执行且输出/证据归档 · 记录 D04-deepen-002 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D04-deepen-002 |

## 核心结论

1. **目标与边界。** 处理「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」时先把「团队落地与评审清单：围绕「Claude Code Hooks…」的完成定义写清：测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC……；范围之外的优化另开任务。在 ESP32-S3 Light-sleep/Deep-sleep /… 上执行前先固定版本与基线：WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻…，并在任务卡写明退出条件与回滚方式（记录 D04-deepen-002）。若过程涉及进入睡眠前未关闭外设/调试器拉高电流… 或团队落地与评审清单：围绕「Claude Code…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 ESP-IDF 文档的版本/章节或访问记录，以及 PWR_CR1/SCR（STM32G4）、PMU / RTC_CNTL（ESP32-… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-deepen-002）。与本页无关的内容如无关的整仓粘贴、未裁剪长日志与历史会话寒暄应裁剪或摘要成带路径的索引；长材料只保留与「团队落地与评审清单：围绕「Claude Code Hooks…」直接相关的片段。这些输入共同服务于 ESP32-S3 Light-sleep…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-002）。
3. **事实与参数。** 本页涉及的事实字段包括 WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻… 与 PWR_CR1/SCR（STM32G4）、PMU /…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D04-deepen-002）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本官方文档/SDK 当前稳定版；核验日期… 与复查日期，不把某一时点信息当永久结论（记录 D04-deepen-002）。把「团队落地与评审清单：围绕「Claude Code Hooks…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「团队落地与评审清单：围绕「Claude Code Hooks…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「深化的落地流程、证据与本页主题「团队落地与评审清单…」的原始目标重新拆分，而不是继续扩大修改面（记录 D04-deepen-002）。
5. **验证与证据。** 对「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的验收要把测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC 计数与状态恢复正确转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 diff、命令输出、测试结果/日志与来源记录（电源模式与…。复验时对照测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC 计数与状态恢复正确…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D04-deepen-002）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查进入睡眠前未关闭外设/调试器拉高电流、唤醒源未清标志导致立刻再次唤醒… 与团队落地与评审清单：围绕「Claude Code Hooks…：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「团队落地与评审清单：围绕「Claude Code…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「团队落地与评审清单：围绕「Claude Code…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-deepen-002）。成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-deepen-002）。
8. **复盘与迁移。** 复盘「团队落地与评审清单：围绕「Claude Code…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后… 是否退化，再决定是否迁移并更新来源日期（记录 D04-deepen-002）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「深化的落地流程、证据与本页主题「团队落地与评审清单…」时直接复用而不是重新摸索（记录 D04-deepen-002）。

## 实战示例

```bash
# 深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单（ D04-002）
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

- 以上命令/模板针对 ESP32-S3 Light-sleep/Deep-sleep /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D04-deepen-002）。
- 执行顺序建议（记录 D04-deepen-002）：先核对 ESP-IDF 文档的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D04-deepen-002）。

## 记录与判定表

| 检查维度 | 「深化：Claude Code Hooks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖进入睡眠前未关闭外设/调试器拉高电流… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 误区对照

1. **误区：** 在「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」中把「团队落地与评审清单：围绕「Claude Code…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」时忽略进入睡眠前未关闭外设/调试器拉高电流… 的触发条件，只按顺利路径测试；**纠正：** 为「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF 文档；**纠正：** 回到「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 Light-sleep…）；**纠正：** 为「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单

- [ ] 已写明「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的范围、禁止项与完成定义
- [ ] 已核对「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」所用 ESP-IDF 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」关键参数 WAKE 按键、RTC 中断源、外设电源使能… 与 ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON（电源模式与唤醒源管理） 实际版本一致
- [ ] 已运行「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的进入睡眠前未关闭外设/调试器拉高电流… 准备失败注入或反例检查
- [ ] 已确认「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化：Claude Code Hooks：PreToolUse/PostToolUse 门禁——团队落地与评审清单」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 基础页：[r02-002-claude-hooks.md](r02-002-claude-hooks.md)
- 同模块关联：[r02-deepen-003-codex-config-sandbox-measured.md](r02-deepen-003-codex-config-sandbox-measured.md)（记录 D04-deepen-002）
- 跨模块阅读 D06：[r02-001-unit-integration.md](../d06-ai-testing/r02-001-unit-integration.md)（记录 D04-deepen-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-002）

## 来源

以下来源用于「深化：Claude Code Hooks…」口径核对（记录 D04-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）

---

**上一篇**：[Claude Code settings.json 权限白名单与拒绝规则——跨工具对比](./r02-deepen-001-claude-settings-permissions-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Codex CLI config.toml 与沙箱模式——实测数据与验证记录](./r02-deepen-003-codex-config-sandbox-measured.md)
