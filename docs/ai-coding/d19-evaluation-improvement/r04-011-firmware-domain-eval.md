---
title: "固件驱动领域评测任务：上电时序 R04 实战"
description: "以 ADC 校准、PWM 死区、保护状态机等任务评测代理；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "新写", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 固件驱动领域评测任务：上电时序 R04 实战

把「固件驱动领域评测任务：上电时序 R04 实战」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D19-new-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 场景事实卡：固件驱动领域评测任务：上电时序…（D19-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D19-new-011 |
| 主题焦点 | 以 ADC 校准、PWM 死区、保护状态机等任务评测代理；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤… · 记录 D19-new-011 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D19-new-011 · 记录 D19-new-011 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D19-new-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-011 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D19-new-011） · 记录 D19-new-011 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-new-011 |

## 10 条具体事实（D19-new-011）

- **事实 1：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 2：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 3：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 4：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 5：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 6：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 7：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 292/4095、Vref 3300 mV 换算约 235 mV；PWM 周期 1292 tick、占空比 392‰ 对应比较值 506（D19-new-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）

## 场景拆解与适用边界：固件驱动领域评测任务：上电时序…（D19-new-011）

本页从工程落地角度拆解「固件驱动领域评测任务：上电时序 R04 实战」，把「以 ADC 校准、PWM 死区、保护状态机等任务评测代理；结合 上电时序与低功耗唤醒…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…。

从风险控制看，电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。

对 firmware-domain-eval 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D19-new-011）。

## 落地步骤要点（D19-new-011）

1. **范围与完成定义。** 面向「固件驱动领域评测任务：上电时序 R04 实战」，先签任务卡再动手：完成条件为 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…，禁止修改与 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D19-new-011） 无关的文件、配置与依赖。 记录 D19-new-011 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D19-new-011）。
2. **输入证据与上下文。** 整理「固件驱动领域评测任务：上电时序 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…，按需层只给与 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 firmware-domain-eval，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「固件驱动领域评测任务：上电时序 R04 实战」涉及的核心事实包括 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 与 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D19-new-011：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 落地「固件驱动领域评测任务：上电时序 R04 实战」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D19-new-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。 通过标准（D19-new-011）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 做一次故障注入，确认失败可复现且修复真实生效（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。 反例记录（D19-new-011）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「固件驱动领域评测任务：上电时序 R04 实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D19-new-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU… 未退化后再切换并保留回滚路径（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。 复查安排（D19-new-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）。

### 评测样例与评分表（D19-new-011）

```yaml
# R04 评测任务样例（D19-new-011）
eval_id: R04-D19-011
task: "以 ADC 校准、PWM 死区、保护状态机等任务评测代理；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC /…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-011） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-011 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-011 |

## 验收判定表：固件驱动领域评测任务：上电时序…（D19-new-011）

| 检查维度 | 「固件驱动领域评测任务：上电时序 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-011） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-011） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D19-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-011 |

## 反例与修正（D19-new-011）

1. **误区（D19-new-011）：** 在「固件驱动领域评测任务：上电时序 R04 实战」中把「以 ADC 校准、PWM 死区、保护状态机等任务评测代理；结合…」当口号，没有写成可执行验收标准（D19-new-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D19-new-011）：** 处理「固件驱动领域评测任务：上电时序 R04 实战」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D19-new-011）；**纠正：** 为 D19-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-011）：** 撰写「固件驱动领域评测任务：上电时序 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-011）；**纠正：** 回到 D19-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-011）：** 推进「固件驱动领域评测任务：上电时序 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-011）；**纠正：** 对 D19-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-011）：** 交付「固件驱动领域评测任务：上电时序 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-011）；**纠正：** 为 D19-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D19-new-011）

- [ ] 已写明「固件驱动领域评测任务：上电时序 R04 实战」的范围、禁止项与完成定义（D19-new-011）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）

## 延伸页面（D19-new-011）

- R04 配套深化页：[r04-deepen-011-firmware-domain-eval-boundary.md](r04-deepen-011-firmware-domain-eval-boundary.md)
- 同模块关联：[r04-012-tool-call-eval.md](r04-012-tool-call-eval.md)（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）

## 来源与核验日期（D19-new-011）

以下来源用于「固件驱动领域评测任务：上电时序 R04 实战」口径核对（记录 D19-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）（补充：见「固件驱动领域评测任务：上电时序 R04 实战」）
