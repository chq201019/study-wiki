---
title: "任务书模板：单元测试与硬件在环 HIL"
description: "拆分 mock 与实机测试、夹具脚本、测试用例 ID 与失败证据保存（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r02", "上下文与提示工程"]
category: AI 辅助开发
round: R02
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书模板：单元测试与硬件在环 HIL

围绕「任务书模板：单元测试与硬件在环 HIL」，下面给出一套可直接复用的输入、示例、核对表与验收口径，核心焦点是「拆分 mock 与实机测试、夹具脚本、测试用例 ID 与失败证据保存」。 本页锚点：WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后…」为准（核验日期 2026-12-16）（记录 D02-new-015）。

## 场景锚点与输入事实

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON（电源模式与唤醒源管理） · 记录 D02-new-015 |
| 主题焦点 | 拆分 mock 与实机测试、夹具脚本、测试用例 ID 与失败证据保存 · 记录 D02-new-015 |
| 关键参数/锚点 | WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻；深睡静态电流目标按芯片手册与实际板卡标定；唤醒源响应 < 10 ms；进入前保存外设状态 · 记录 D02-new-015 |
| 寄存器/事实/环境 | PWR_CR1/SCR（STM32G4）、PMU / RTC_CNTL（ESP32-S3）、POWER 与 SYSTEMOFF（nRF52840） · 记录 D02-new-015 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-015 |
| 验收指标 | 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC 计数与状态恢复正确；证据可追溯到需求编号 · 记录 D02-new-015 |
| 适用版本/核验日期 | R02 规格驱动批次；ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D02-new-015 |

## 八个关键结论

1. **目标与边界。** 「任务书模板：单元测试与硬件在环 HIL」的目标不是堆更多技巧，而是让「拆分 mock 与实机测试、夹具脚本、测试用例 ID 与失败证据保存」变成可检查、可复现、可交付的流程，范围限定在 电源模式与唤醒源管理 的规格、任务拆解、实现与验收证据。 本页的适用对象为 ESP32-S3 Light-sleep/Deep-sleep /…，先对照 R02 规格驱动批次；ESP32-S3 Light-sleep… 确认前提，再决定采用哪条命令或模板（记录 D02-new-015）。 若过程涉及 进入睡眠前未关闭外设/调试器拉高电流… 或 规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-new-015）。
2. **输入与上下文。** 为「任务书模板：单元测试与硬件在环 HIL」收集证据时优先给路径、章节号与版本：ESP-IDF 文档 为主来源，PWR_CR1/SCR（STM32G4）、PMU /… 作为核对字段。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录与整段原始日志 应裁剪或摘要成带路径的索引；长材料只保留与「拆分 mock 与实机测试、夹具脚本、测试用例 ID…」直接相关的片段。 这些输入共同服务于 ESP32-S3 Light-sleep…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-new-015）。
3. **事实与参数。** 关键事实以 WAKE 按键、RTC 中断源、外设电源使能 GPIO 与测量电流的检流电阻… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-new-015）。 在本页场景下，先确认 R02 规格驱动批次；ESP32-S3 Light-sleep… 与硬件/仓库实际版本一致，再引用 WAKE 按键、RTC 中断源、外设电源使能 GPIO… 的数字或条款（记录 D02-new-015）。 把「拆分 mock 与实机测试、夹具脚本、测试用例 ID…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「任务书模板：单元测试与硬件在环 HIL」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「任务书模板：单元测试与硬件在环 HIL」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「电源模式与唤醒源管理 的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-new-015）。
5. **验证与证据。** 验收证据必须覆盖 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC…：测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC 计数与状态恢复正确；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D02-new-015）。 复验时对照 验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 ESP32-S3…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-new-015）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「任务书模板：单元测试与硬件在环 HIL」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「任务书模板：单元测试与硬件在环 HIL」中最容易踩的坑是 进入睡眠前未关闭外设/调试器拉高电流、唤醒源未清标志导致立刻再次…；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-new-015）。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「任务书模板：单元测试与硬件在环 HIL」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「任务书模板：单元测试与硬件在环 HIL」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-new-015）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-new-015）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、测试输出… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-new-015）。 跨工具或跨版本迁移前，把「拆分 mock 与实机测试、夹具脚本、测试用例 ID…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「电源模式与唤醒源管理 的规格、任务拆解…」时直接复用而不是重新摸索（记录 D02-new-015）。

## 可执行示例与命令模板

```markdown
# 嵌入式任务书 / 提示模板（R02 D02-015）
角色：你是嵌入式工程师，只修改允许目录，先读来源再动手。
环境：ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON；WAKE 按键、RTC 中断源、外设电源使能 GPIO…；引脚/寄存器：PWR_CR1/SCR（STM32G4）、PMU /…
目标：拆分 mock 与实机测试、夹具脚本、测试用例 ID 与失败证据保存
约束：
- 必须引用 ESP-IDF 文档（标注章节/版本）；禁止编造寄存器或 API。
- 时序：深睡静态电流目标按芯片手册与实际板卡标定；唤醒源响应 < 10 ms…；禁止在 ISR 中阻塞。
验收命令：idf.py set-target esp32s3 && idf.py build
验收证据：测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后 RTC…
交付物：diff + 命令输出 + 失败/修复记录 + 未验证项清单。
禁止项：不得改无关文件；不得跳过测试；不得写入密钥；不得自动执行烧录/eFuse 操作。
```

- 以上命令/模板针对 ESP32-S3 Light-sleep/Deep-sleep /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-new-015）。
- 执行顺序建议（记录 D02-new-015）：先核对 ESP-IDF 文档 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-new-015）。

## 判定矩阵

| 检查维度 | 「任务书模板：单元测试与硬件在环 HIL」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 进入睡眠前未关闭外设/调试器拉高电流… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反例与纠偏

1. **误区：** 在「任务书模板：单元测试与硬件在环 HIL」中把「拆分 mock 与实机测试、夹具脚本、测试用例 ID…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 测各模式电流消耗、验证每个唤醒源可独立唤醒、睡眠 60 s 后…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「任务书模板：单元测试与硬件在环 HIL」时忽略 进入睡眠前未关闭外设/调试器拉高电流… 的触发条件，只按顺利路径测试；**纠正：** 为「任务书模板：单元测试与硬件在环 HIL」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「任务书模板：单元测试与硬件在环 HIL」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF 文档；**纠正：** 回到「任务书模板：单元测试与硬件在环 HIL」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「任务书模板：单元测试与硬件在环 HIL」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「任务书模板：单元测试与硬件在环 HIL」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「任务书模板：单元测试与硬件在环 HIL」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 Light-sleep…）；**纠正：** 为「任务书模板：单元测试与硬件在环 HIL」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单

- [ ] 已写明「任务书模板：单元测试与硬件在环 HIL」的范围、禁止项与完成定义
- [ ] 已核对「任务书模板：单元测试与硬件在环 HIL」所用 ESP-IDF 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「任务书模板：单元测试与硬件在环 HIL」关键参数 WAKE 按键、RTC 中断源、外设电源使能… 与 ESP32-S3 Light-sleep/Deep-sleep / STM32G4 Stop / nRF52840 System ON（电源模式与唤醒源管理） 实际版本一致
- [ ] 已运行「任务书模板：单元测试与硬件在环 HIL」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「任务书模板：单元测试与硬件在环 HIL」的 进入睡眠前未关闭外设/调试器拉高电流… 准备失败注入或反例检查
- [ ] 已确认「任务书模板：单元测试与硬件在环 HIL」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「任务书模板：单元测试与硬件在环 HIL」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「任务书模板：单元测试与硬件在环 HIL」与相关 R02 页面互链并在团队模板/记录中归档

## 相关页面

- R02 配套深化页：[r02-deepen-015-task-brief-test-hil-long-context.md](r02-deepen-015-task-brief-test-hil-long-context.md)
- R02 原位补强原页：[r01-deepen-028-permissions-tools-comparison.md](r01-deepen-028-permissions-tools-comparison.md)
- 同模块关联：[r02-008-task-brief-watchdog.md](r02-008-task-brief-watchdog.md)
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-new-015）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-015）

## 来源与核验日期

以下来源用于「任务书模板：单元测试与硬件在环 HIL」口径核对（记录 D02-new-015），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
