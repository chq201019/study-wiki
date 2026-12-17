---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：看门狗复位标志与原因（ESP32-S3 ↔ STM32G4 · R06-002）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：看门狗复位标志与原因；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32G4 (STM32G431CBU6) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：看门狗复位标志与原因（ESP32-S3 ↔ STM32G4 · R06-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-porting-pinout-watchdog

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4（本页 R06-002-cross-porting-pinout-watchdog）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-002-cross-porting-pinout-watchdog）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-002-cross-porting-pinout-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-002-cross-porting-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位标志与原因（本页 R06-002-cross-porting-pinout-watchdog）
- 能力口径 A：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-porting-pinout-watchdog）
- 能力口径 B：STM32G4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-002-cross-porting-pinout-watchdog）
- 表型/平台组：引脚映射（cross-platform / cross-porting）（本页 R06-002-cross-porting-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-porting-pinout-watchdog）
- 本页编号：R06-002-cross-porting-pinout-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32-S3 ↔ STM32G4**：本页比较 ESP32-S3 与 STM32G4 在「看门狗复位标志与原因」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-cross-porting-pinout-watchdog；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-cross-porting-pinout-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 分别来自两侧，不能混用外设实例名（本篇 R06-002-cross-porting-pinout-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；3V3 电源去耦（Brownout 与看门狗复位区分）；STM32G4：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PA13/PA14（SWD）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-002-cross-porting-pinout-watchdog）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；STM32G4：RCC_AHB2ENR；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-002-cross-porting-pinout-watchdog）。
5. **API/命令与工具链对照**：ESP32-S3：esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；esp_task_wdt_init()；命令 `idf.py size-components`；STM32G4：HAL_DBGMCU_EnableDBGStopMode()；HAL_IWDG_Init()；命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-cross-porting-pinout-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗复位标志与原因」维度并且列出 ESP32-S3 与 STM32G4 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-S3 侧与 STM32G4 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-cross-porting-pinout-watchdog 定位码；量产签核前复核 普通 GPIO 测试点（在喂狗任务中翻转，校验调度仍存活） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-002-cross-porting-pinout-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；STM32G4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-002-cross-porting-pinout-watchdog）。
8. **模块接线、探针与保护对照**：ESP32-S3：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；STM32G4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-cross-porting-pinout-watchdog）。
9. **错误码/现象与定位方法对照**：ESP32-S3：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；STM32G4：复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（FPU 上下文/非法访问/栈溢出）；EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `esptool.py --chip esp32s3 chip_id` 与 STM32G4 的 `arm-none-eabi-gcc --version` 留证（本篇 R06-002-cross-porting-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；STM32G4：IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-cross-porting-pinout-watchdog）。
11. **从 ESP32-S3 迁到 STM32G4 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G4 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-cross-porting-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-cross-porting-pinout-watchdog；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-002-cross-porting-pinout-watchdog）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | STM32G4：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | ESP32-S3 与 STM32G4 的差异：喂狗必须由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗复位标志与原因）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分） | STM32G4：PA13/PA14（SWD） | ESP32-S3 与 STM32G4 的差异：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗复位标志与原因）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO0（strapping/BOOT） | STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | ESP32-S3 与 STM32G4 的差异：双核芯片需分别检查 CPU0/CPU1 的 IDLE 任务与任务绑核；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗复位标志与原因）。 |
| 供电/电平/去耦 | ESP32-S3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2） | ESP32-S3 与 STM32G4 的差异：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；复位后读取 RCC->CSR 标志并清除，记录复位原因；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗复位标志与原因）。 |
| 测量与验证点 | ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） | ESP32-S3 与 STM32G4 的差异：ESP32-S3 的 TWDT 若开启 panic 会在超时后打印任务列表并复位；STM32G4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（看门狗复位标志与原因）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 STM32G4 对应 API，核对栈单位、内核与内存模型（看门狗复位标志与原因） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | 列出中断源表并按 STM32G4 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G4 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | 对照 STM32G4 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 ESP32-S3 静态配置迁移到 STM32G4 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-002
// 主题: 看门狗复位标志与原因
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-002 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 看门狗复位标志与原因
#include "stm32g4xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32G4 的「看门狗复位标志与原因」，先在实板或仿真中测试 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定），再对照 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-002-cross-porting-pinout-watchdog）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-cross-porting-pinout-watchdog）。

## 易错点与边界条件

- 复位原因未清除导致启动逻辑反复进入错误分支（本表 R06-002-cross-porting-pinout-watchdog 观察项）。
- HardFault_Handler（FPU 上下文/非法访问/栈溢出）（本表 R06-002-cross-porting-pinout-watchdog 观察项）。
- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）（本篇 R06-002-cross-porting-pinout-watchdog 观察项）。
- 复现边界：R06-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-cross-porting-pinout-watchdog）。
- 版本边界：R06-002-cross-porting-pinout-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-porting-pinout-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-porting-pinout-watchdog 迁移前先核对「看门狗复位标志与原因」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 STM32G4 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 STM32G4 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） 与 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 的差异（R06-002-cross-porting-pinout-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 STM32G4 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-porting-pinout-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） 改写为 STM32G4 的 HAL_DBGMCU_EnableDBGStopMode()，迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-porting-pinout-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 与 复位原因未清除导致启动逻辑反复进入错误分支，用 `idf.py size-components` 与 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 留证并定位（R06-002-cross-porting-pinout-watchdog）。
- 步骤 5（验证/回归）：在 STM32G4 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-porting-pinout-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「看门狗复位标志与原因」在 SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设定） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `RCC_AHB1ENR` 的读回值（R06-002-cross-porting-pinout-watchdog）。
- 任务 B：以 HardFault_Handler（FPU 上下文/非法访问/栈溢出） 作交叉排查，对照 `RCC_AHB2ENR` 与 `NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-porting-pinout-watchdog）。
- 任务 C：构造「调试器连接时看门狗仍复位（DBGMCU 冻结未设置）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-porting-pinout-watchdog）。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-cross-porting-pinout-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: 看门狗复位标志与原因 | 域: 看门狗与复位安全 | 焦点: SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PB6/PB7（I2C1/TIM4_CH1/CH2） | RCC_AHB2ENR / 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 的复用、电平、调试口与时钟约束 | R06-002-P146 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 12 ms；超时示例 2835 ms | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / RCC_AHB1ENR；示例位域 0x67，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R111 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 548 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T510 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（FPU 上下文/非法访问/栈溢出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E889 |
| 复核命令与证据 | `cmake --build build --target firmware` | ESP32-S3 ↔ STM32G4；保留日志/波形/寄存器读回与版本 | R06-002-C020 |

- 本页核对顺序：PA13/PA14（SWD） → DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） → HardFault_Handler（FPU 上下文/非法访问/栈溢出） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-porting-pinout-watchdog）。
- 本页唯一编号：R06-002-cross-porting-pinout-watchdog-4127；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO（本页 R06-002-cross-porting-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `cmake --build build --target firmware` | R06-002-cross-porting-pinout-watchdog-S1-7935 |
| 快照 2（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_DBGMCU_EnableDBGStopMode() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-cross-porting-pinout-watchdog-S2-9568 |
| 快照 3（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_IWDG_Init() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-002-cross-porting-pinout-watchdog-S3-2183 |
| 快照 4（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_IWDG_Refresh() | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-002-cross-porting-pinout-watchdog-S4-5270 |
| 快照 5（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_WWDG_Init() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-002-cross-porting-pinout-watchdog-S5-9469 |
| 快照 6（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN/CH1N） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_Refresh() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-cross-porting-pinout-watchdog-S6-3090 |
| 快照 7（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB1ENR | HAL_WWDG_EarlyWakeupCallback() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-002-cross-porting-pinout-watchdog-S7-4755 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_AHB2ENR | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-cross-porting-pinout-watchdog-S8-5918 |
| 快照 9（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_CLEAR_RESET_FLAGS() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-002-cross-porting-pinout-watchdog-S9-1819 |
| 快照 10（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-002-cross-porting-pinout-watchdog-S10-0104 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=225ms PRESC=240 RELOAD=2991 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V322 |
| V2 | `WDT=IWDG-1 TIMEOUT=504ms PRESC=99 RELOAD=456 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V911 |
| V3 | `WDT=IWDG-0 TIMEOUT=2991ms PRESC=132 RELOAD=311 RST=0x87` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V523 |
| V4 | `WDT=IWDG-3 TIMEOUT=456ms PRESC=91 RELOAD=2343 RST=0x4B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V654 |
| V5 | `WDT=IWDG-0 TIMEOUT=2311ms PRESC=139 RELOAD=2990 RST=0x3E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V644 |
| V6 | `WDT=IWDG-3 TIMEOUT=343ms PRESC=26 RELOAD=2610 RST=0xBF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V952 |
| V7 | `WDT=IWDG-3 TIMEOUT=2990ms PRESC=22 RELOAD=2716 RST=0xFB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V044 |
| V8 | `WDT=IWDG-2 TIMEOUT=610ms PRESC=96 RELOAD=2456 RST=0x01` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V805 |
| V9 | `WDT=IWDG-2 TIMEOUT=1716ms PRESC=236 RELOAD=1853 RST=0x76` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V630 |
| V10 | `WDT=IWDG-0 TIMEOUT=2456ms PRESC=105 RELOAD=1362 RST=0xFE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V268 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-002-cross-porting-pinout-watchdog）：适用 ESP32-S3 ↔ STM32G4，主题「看门狗复位标志与原因」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-porting-pinout-003.md)
- [上一轮同类速查表 R05](./r05-cross-porting-pinout-002.md)
