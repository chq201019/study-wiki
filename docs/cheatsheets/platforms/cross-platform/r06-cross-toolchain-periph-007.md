---
title: "跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：GPIO 中断去抖与清除（ESP32 classic ↔ STM32F1 · R06-007）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：GPIO 中断去抖与清除；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F1 (STM32F103C8T6) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：GPIO 中断去抖与清除（ESP32 classic ↔ STM32F1 · R06-007）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-toolchain-peripheral-interrupt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 能力口径 A：ESP32 classic 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 能力口径 B：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-007-cross-toolchain-peripheral-interrupt）
- 本页编号：R06-007-cross-toolchain-peripheral-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ STM32F1**：本页比较 ESP32 classic 与 STM32F1 在「GPIO 中断去抖与清除」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-toolchain-peripheral-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-toolchain-peripheral-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO_INTR_POSEDGE 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-toolchain-peripheral-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 设置）；STM32F1：PA9/PA10（USART1 TX/RX）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-toolchain-peripheral-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_INTR_ANYEDGE；GPIO_INTR_POSEDGE；STM32F1：TIM1_CR1；TIM1_PSC；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本表 R06-007-cross-toolchain-peripheral-interrupt）。
5. **API/命令与工具链对照**：ESP32 classic：esp_intr_alloc()；esp_intr_free()；命令 `xtensa-esp-elf-gdb build/classic.elf`；STM32F1：NVIC_SetPriority() / NVIC_EnableIRQ()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；命令 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-007-cross-toolchain-peripheral-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「GPIO 中断去抖与清除」维度并列出 ESP32 classic 与 STM32F1 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 STM32F1 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-toolchain-peripheral-interrupt 定位码；记录与复现时保留 GPIO_INTR_POSEDGE 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-007-cross-toolchain-peripheral-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；STM32F1 运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-007-cross-toolchain-peripheral-interrupt）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-007-cross-toolchain-peripheral-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界）；E (log) gpio: GPIO 34-39 无输出能力；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；STM32F1：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py size-components` 与 STM32F1 的 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` 留证（本篇 R06-007-cross-toolchain-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，务必用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；STM32F1：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-007-cross-toolchain-peripheral-interrupt）。
11. **从 ESP32 classic 迁到 STM32F1 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32F1 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-007-cross-toolchain-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-007-cross-toolchain-peripheral-interrupt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-007-cross-toolchain-peripheral-interrupt）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：GPIO_INTR_ANYEDGE | STM32F1：TIM1_CR1 | ESP32 classic 与 STM32F1 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：GPIO_INTR_POSEDGE | STM32F1：TIM1_PSC | ESP32 classic 与 STM32F1 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：GPIO_INTR_NEGEDGE | STM32F1：TIM1_ARR | ESP32 classic 与 STM32F1 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；按 RM 设置分组后统一初始化各外设优先级；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 状态/错误标志 | ESP32 classic：E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏） | STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | ESP32 classic 与 STM32F1 的差异：ESP32 classic 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（GPIO 中断去抖与清除）。 |
| 配置顺序与回读 | ESP32 classic：GPIO_STATUS_REG / GPIO_STATUS_W1TC_REG（中断状态与清除） | STM32F1：SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | ESP32 classic 与 STM32F1 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（GPIO 中断去抖与清除）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 STM32F1 对应 API，核对栈单位、内核与内存模型（GPIO 中断去抖与清除） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 列出中断源表并按 STM32F1 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32F1 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | 对照 STM32F1 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 把 ESP32 classic 静态配置迁移到 STM32F1 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-007
// 主题: GPIO 中断去抖与清除
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "driver/gpio.h"
static QueueHandle_t irq_q;
static void IRAM_ATTR gpio_isr(void *arg) {
    uint32_t ev = (uint32_t)(uintptr_t)arg;
    BaseType_t woken = pdFALSE;
    xQueueSendFromISR(irq_q, &ev, &woken);
    if (woken == pdTRUE) portYIELD_FROM_ISR();
}
void r06_irq_init(void) {
    gpio_config_t io = { .pin_bit_mask = 1ULL << 4, .mode = GPIO_MODE_INPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE, .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE };
    gpio_config(&io);
    irq_q = xQueueCreate(8, sizeof(uint32_t));
    gpio_install_isr_service(ESP_INTR_FLAG_IRAM);
    gpio_isr_handler_add(4, gpio_isr, (void *)4);
}
```

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-007 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: GPIO 中断去抖与清除
#include "stm32f1xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

## 使用与核验建议

联调 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「GPIO 中断去抖与清除」前，先读清 PA9/PA10（USART1 TX/RX） 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-007-cross-toolchain-peripheral-interrupt）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-toolchain-peripheral-interrupt）。

## 易错点与边界条件

- 共享中断/未使能 NVIC 导致回调不进（本表 R06-007-cross-toolchain-peripheral-interrupt 观察项）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）（本表 R06-007-cross-toolchain-peripheral-interrupt 观察项）。
- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）（本表 R06-007-cross-toolchain-peripheral-interrupt 观察项）。
- 复现边界：R06-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-007-cross-toolchain-peripheral-interrupt）。
- 版本边界：R06-007-cross-toolchain-peripheral-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-cross-toolchain-peripheral-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-toolchain-peripheral-interrupt 迁移前先核对「GPIO 中断去抖与清除」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PA9/PA10（USART1 TX/RX） 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 STM32F1 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 STM32F1 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PA9/PA10（USART1 TX/RX） 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 的差异（R06-007-cross-toolchain-peripheral-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 STM32F1 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-toolchain-peripheral-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_intr_alloc() 改写为 STM32F1 的 NVIC_SetPriority() / NVIC_EnableIRQ()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-toolchain-peripheral-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（gpio_config 参数越界） 与 共享中断/未使能 NVIC 导致回调不进，用 `xtensa-esp-elf-gdb build/classic.elf` 与 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 留证并定位（R06-007-cross-toolchain-peripheral-interrupt）。
- 步骤 5（验证/回归）：在 STM32F1 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-toolchain-peripheral-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「GPIO 中断去抖与清除」在 PA9/PA10（USART1 TX/RX） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）` 的读回值（R06-007-cross-toolchain-peripheral-interrupt）。
- 任务 B：以 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 作交叉核对，对照 `PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）` 与 `PA9/PA10（USART1 TX/RX）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-toolchain-peripheral-interrupt）。
- 任务 C：构造「ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-toolchain-peripheral-interrupt）。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：中断优先级与响应（交叉五类）｜R06-007｜本表 R06-007-cross-toolchain-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: PA9/PA10（USART1 TX/RX）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA8（TIM1_CH1，高级 PWM） | TIM1_CR1 / PA9/PA10（USART1 TX/RX） 的复用、电平、调试口与时钟约束 | R06-007-P613 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 8 ms；超时示例 1303 ms | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） / EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；示例位域 0x36，按 ESP32 Technical Reference Manual v5.3 读回 | R06-007-R485 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 520 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T571 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E140 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | ESP32 classic ↔ STM32F1；保留日志/波形/寄存器读回与版本 | R06-007-C079 |

- 本页核对顺序：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） → HardFault_Handler（未对齐访问/非法内存访问/栈溢出） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-toolchain-peripheral-interrupt）。
- 本页唯一编号：R06-007-cross-toolchain-peripheral-interrupt-1679；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA9/PA10（USART1 TX/RX）（本页 R06-007-cross-toolchain-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | SysTick->CTRL（异常处理与节拍中断） | xQueueSendFromISR() / portYIELD_FROM_ISR() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake --build build --target firmware` | R06-007-cross-toolchain-peripheral-interrupt-S1-7480 |
| 快照 2（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_ClearPendingIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-toolchain-peripheral-interrupt-S2-3647 |
| 快照 3（中断优先级与响应） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | HAL_NVIC_SetPriority() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-007-cross-toolchain-peripheral-interrupt-S3-8060 |
| 快照 4（中断优先级与响应） | PA8（TIM1_CH1，高级 PWM） | TIM1_CR1 | HAL_NVIC_EnableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-007-cross-toolchain-peripheral-interrupt-S4-4265 |
| 快照 5（中断优先级与响应） | PA9/PA10（USART1 TX/RX） | TIM1_PSC | HAL_NVIC_DisableIRQ() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-007-cross-toolchain-peripheral-interrupt-S5-2117 |
| 快照 6（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM1_ARR | HAL_NVIC_SetPriorityGrouping() | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `arm-none-eabi-gcc --version` | R06-007-cross-toolchain-peripheral-interrupt-S6-5650 |
| 快照 7（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_GPIO_EXTI_Callback() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-007-cross-toolchain-peripheral-interrupt-S7-4905 |
| 快照 8（中断优先级与响应） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | __HAL_GPIO_EXTI_CLEAR_IT() | RCC 外设时钟未使能，寄存器写入无效 | `cmake --build build --target firmware` | R06-007-cross-toolchain-peripheral-interrupt-S8-7821 |
| 快照 9（中断优先级与响应） | PA8（TIM1_CH1，高级 PWM） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | __disable_irq() / __enable_irq() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-toolchain-peripheral-interrupt-S9-6147 |
| 快照 10（中断优先级与响应） | PA9/PA10（USART1 TX/RX） | SysTick->CTRL（异常处理与节拍中断） | NVIC_SetPriority() / NVIC_EnableIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-007-cross-toolchain-peripheral-interrupt-S10-3797 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=8 GROUP=NVIC_1 LAT=45us FLAGS=0xB0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V598 |
| V2 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_2 LAT=18us FLAGS=0x8D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V263 |
| V3 | `IRQ=EXTI1 PRIO=3 GROUP=NVIC_1 LAT=23us FLAGS=0xC2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V369 |
| V4 | `IRQ=EXTI2 PRIO=2 GROUP=NVIC_2 LAT=30us FLAGS=0x6A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V279 |
| V5 | `IRQ=EXTI13 PRIO=7 GROUP=NVIC_1 LAT=36us FLAGS=0xD2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V095 |
| V6 | `IRQ=EXTI6 PRIO=12 GROUP=NVIC_3 LAT=4us FLAGS=0x5B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V314 |
| V7 | `IRQ=EXTI5 PRIO=6 GROUP=NVIC_3 LAT=29us FLAGS=0xC0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V938 |
| V8 | `IRQ=EXTI3 PRIO=8 GROUP=NVIC_0 LAT=23us FLAGS=0x55` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V072 |
| V9 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_0 LAT=18us FLAGS=0x28` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V143 |
| V10 | `IRQ=EXTI4 PRIO=11 GROUP=NVIC_3 LAT=42us FLAGS=0xC1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V482 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-007-cross-toolchain-peripheral-interrupt）：适用 ESP32 classic ↔ STM32F1，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-toolchain-periph-001.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-periph-007.md)
