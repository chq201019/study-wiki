---
title: "R04 专题：RTOS 任务、中断与优先级（上电时序）"
description: "检查 ISR 阻塞、优先级反转、队列、看门狗喂狗与控制周期；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r04", "嵌入式与硬件开发场景", "新写", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：RTOS 任务、中断与优先级（上电时序）

这是一页可以照着执行的「R04 专题：RTOS 任务、中断与优先级（上电时序）」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D15-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 事实速查表：R04 专题：RTOS 任务…（D15-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D15-new-009 |
| 主题焦点 | 检查 ISR 阻塞、优先级反转、队列、看门狗喂狗与控制周期；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC… · 记录 D15-new-009 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D15-new-009 · 记录 D15-new-009 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D15-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-new-009 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D15-new-009） · 记录 D15-new-009 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-new-009 |

## 本页事实清单（D15-new-009）

- **事实 1：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 2：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 3：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 4：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 6：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 7：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1939/4095、Vref 3300 mV 换算约 1562 mV；PWM 周期 3035 tick、占空比 528‰ 对应比较值 1602（D15-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）

## 场景拆解与适用边界：R04 专题：RTOS 任务…（D15-new-009）

本页处理「R04 专题：RTOS 任务、中断与优先级（上电时序）」中的具体环节——「检查 ISR 阻塞、优先级反转、队列、看门狗喂狗与控制周期；结合 上电时序与低功耗唤醒…」，所有建议都落到命令、表格、代码块或检查项上。

从风险控制看，电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。

页面 D15-new-009 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1939/4095、Vref 3300 mV → 1562 mV；周期 3035 tick、占空比 528‰ → 比较值 1602；1435 mA 经 45 mΩ 检流 → 645 mV；输入 1735 token、输出 835 token 按 0.30/1.20 美元每百万 token 估算 $0.001522。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。

## 实践要点速览（D15-new-009）

1. **范围与完成定义。** 把「R04 专题：RTOS 任务、中断与优先级（上电时序）」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D15-new-009 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D15-new-009）。
2. **输入证据与上下文。** 为「R04 专题：RTOS 任务、中断与优先级（上电时序）」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 rtos-interrupt，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 核对复位值与写后读回（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。 核验口径 D15-new-009：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。 步骤记录 D15-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。 通过标准（D15-new-009）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 做一次故障注入，确认失败可复现且修复真实生效（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。 反例记录（D15-new-009）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。 边界记录（D15-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU… 未退化后再切换并保留回滚路径（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。 复查安排（D15-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）。

### 数据手册协作任务书与硬件核对（D15-new-009）

```markdown
# R04 嵌入式任务书（D15-new-009）
- 芯片/封装/版本：STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节
- 引脚与复用：多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振、检流电阻与电流探头
- 寄存器/地址/位域：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较
- 时序/电气约束：VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒 <5 ms，RTC 误差按晶振…
- 任务：检查 ISR 阻塞、优先级反转、队列、看门狗喂狗与控制周期；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC…
- 验收证据：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-new-009） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档… | 原理图+寄存器读回 | 记录 D15-new-009 |
| 寄存器/位域 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒 <5… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 | 反例与故障注入 | 记录 D15-new-009 |

## 证据与判定表：R04 专题：RTOS 任务…（D15-new-009）

| 检查维度 | 「R04 专题：RTOS 任务、中断与优先级（上电时序）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-new-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-new-009） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D15-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-new-009 |

## 易错点对照（D15-new-009）

1. **误区（D15-new-009）：** 在「R04 专题：RTOS 任务、中断与优先级（上电时序）」中把「检查 ISR 阻塞、优先级反转、队列、看门狗喂狗与控制周期；结合…」当口号，没有写成可执行验收标准（D15-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D15-new-009）：** 处理「R04 专题：RTOS 任务、中断与优先级（上电时序）」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D15-new-009）；**纠正：** 为 D15-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-new-009）：** 撰写「R04 专题：RTOS 任务、中断与优先级（上电时序）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-new-009）；**纠正：** 回到 D15-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-new-009）：** 推进「R04 专题：RTOS 任务、中断与优先级（上电时序）」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-new-009）；**纠正：** 对 D15-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-new-009）：** 交付「R04 专题：RTOS 任务、中断与优先级（上电时序）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-new-009）；**纠正：** 为 D15-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D15-new-009）

- [ ] 已写明「R04 专题：RTOS 任务、中断与优先级（上电时序）」的范围、禁止项与完成定义（D15-new-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）

## 相关页面（D15-new-009）

- R04 配套深化页：[r04-deepen-009-rtos-interrupt-version.md](r04-deepen-009-rtos-interrupt-version.md)
- 同模块关联：[r04-008-battery-bms.md](r04-008-battery-bms.md)（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）

## 来源与核验日期（D15-new-009）

以下来源用于「R04 专题：RTOS 任务、中断与优先级（上电时序）」口径核对（记录 D15-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）（补充：见「R04 专题：RTOS 任务、中断与优先级（上电时序）」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-009）
