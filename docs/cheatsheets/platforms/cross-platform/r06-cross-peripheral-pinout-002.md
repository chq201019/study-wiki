---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：DMA 完成中断与半传输（ESP32-S3 ↔ STM32F4 · R06-002）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：DMA 完成中断与半传输；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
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
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32F4 (STM32F407VGT6) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：DMA 完成中断与半传输（ESP32-S3 ↔ STM32F4 · R06-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-peripheral-pinout-interrupt

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4（本页 R06-002-cross-peripheral-pinout-interrupt）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-002-cross-peripheral-pinout-interrupt）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-002-cross-peripheral-pinout-interrupt）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-002-cross-peripheral-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：DMA 完成中断与半传输（本页 R06-002-cross-peripheral-pinout-interrupt）
- 能力口径 A：ESP32-S3 的 中断优先级与响应 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-cross-peripheral-pinout-interrupt）
- 能力口径 B：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-cross-peripheral-pinout-interrupt）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R06-002-cross-peripheral-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-002-cross-peripheral-pinout-interrupt）
- 本页编号：R06-002-cross-peripheral-pinout-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-S3 ↔ STM32F4**：本页比较 ESP32-S3 与 STM32F4 在「DMA 完成中断与半传输」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-cross-peripheral-pinout-interrupt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-cross-peripheral-pinout-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 共享中断/未使能 NVIC 导致回调不进 分别来自两侧，不能混用外设实例名（本表 R06-002-cross-peripheral-pinout-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO1/GPIO2（ADC1/普通 IO）；STM32F4：PA13/PA14（SWDIO/SWCLK）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-002-cross-peripheral-pinout-interrupt）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：中断分配 flags：ESP_INTR_FLAG_LEVEL1–3 / ESP_INTR_FLAG_IRAM / ESP_INTR_FLAG_EDGE（按 IDF 与芯片限制）；FreeRTOS 设置：configMAX_SYSCALL_INTERRUPT_PRIORITY / portENTER_CRITICAL()；STM32F4：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-002-cross-peripheral-pinout-interrupt）。
5. **API/命令与工具链对照**：ESP32-S3：xQueueSendFromISR()；xTaskNotifyFromISR() / vTaskNotifyGiveFromISR()；命令 `idf.py flash`；STM32F4：__HAL_GPIO_EXTI_CLEAR_IT()；__disable_irq() / __enable_irq()；命令 `cmake --build build --target firmware`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-002-cross-peripheral-pinout-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「DMA 完成中断与半传输」维度并且列出 ESP32-S3 与 STM32F4 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 STM32F4 侧两份最小示例，比对卡/快照/示例向量均带 R06-002-cross-peripheral-pinout-interrupt 定位码；实板测试重点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 共享中断/未使能 NVIC 导致回调不进 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-002-cross-peripheral-pinout-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-002-cross-peripheral-pinout-interrupt）。
8. **模块接线、探针与保护对照**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-002-cross-peripheral-pinout-interrupt）。
9. **错误码/现象与定位方法对照**：ESP32-S3：E (log) gpio: Output is not enabled；E (log) gpio: gpio_isr_handler_add: isr service is not installed（先 gpio_install_isr_service）；E (log) intr_alloc: ... no free interrupt（中断分配失败/句柄泄漏）；STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py menuconfig` 与 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 留证（本篇 R06-002-cross-peripheral-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；STM32F4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按 RM 设置分组后统一初始化各外设优先级；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-002-cross-peripheral-pinout-interrupt）。
11. **从 ESP32-S3 迁到 STM32F4 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32F4 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-002-cross-peripheral-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-peripheral-pinout-interrupt；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-peripheral-pinout-interrupt）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32F4：PA13/PA14（SWDIO/SWCLK） | ESP32-S3 与 STM32F4 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（DMA 完成中断与半传输）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | ESP32-S3 与 STM32F4 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；按 RM 设置分组后统一初始化各外设优先级；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（DMA 完成中断与半传输）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ESP32-S3 与 STM32F4 的差异：ESP32-S3 的 GPIO 中断经 GPIO_PINn_REG 配置触发沿与使能，状态位在 GPIO_STATUS_REG，清除用 W1TC；STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（DMA 完成中断与半传输）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO 中断输入（边沿/电平触发，按 GPIO_PINn_REG 配置） | STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | ESP32-S3 与 STM32F4 的差异：ESP-IDF 中高优先级中断（高于 configMAX_SYSCALL_INTERRUPT_PRIORITY）不得调用 FreeRTOS API，若 ISR 位于 Flash 且需在 Flash 操作期间响应，必须用 ESP_INTR_FLAG_IRAM 并把 ISR 放入 IRAM；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（DMA 完成中断与半传输）。 |
| 测量与验证点 | ESP32-S3：调试测试点：在 ISR 入口/出口翻转普通 GPIO 供逻辑分析仪测延迟 | STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | ESP32-S3 与 STM32F4 的差异：ISR 内禁止阻塞、打印与长循环，复杂处理用队列/任务通知延迟到任务上下文；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（DMA 完成中断与半传输）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 STM32F4 对应 API，核对栈单位、内核与内存模型（DMA 完成中断与半传输） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 列出中断源表并按 STM32F4 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32F4 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Deep-sleep 可用 RTC 内存保存状态 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | 对照 STM32F4 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 把 ESP32-S3 静态配置迁移到 STM32F4 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-002
// 主题: DMA 完成中断与半传输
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

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-002 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: DMA 完成中断与半传输
#include "stm32f4xx_hal.h"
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

联调 ESP32-S3 ↔ STM32F4（ESP32-S3 ↔ STM32F4）的「DMA 完成中断与半传输」前，先读清 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 共享中断/未使能 NVIC 导致回调不进 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-002-cross-peripheral-pinout-interrupt）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-peripheral-pinout-interrupt）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）（本篇 R06-002-cross-peripheral-pinout-interrupt 观察项）。
- RCC 外设时钟未使能，寄存器写入无效（本篇 R06-002-cross-peripheral-pinout-interrupt 观察项）。
- 中断反复进入（EXTI->PR 或外设状态标志未清）（本表 R06-002-cross-peripheral-pinout-interrupt 观察项）。
- 设定边界：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 共享中断/未使能 NVIC 导致回调不进 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R06-002-cross-peripheral-pinout-interrupt）。
- 版本边界：R06-002-cross-peripheral-pinout-interrupt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-cross-peripheral-pinout-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-peripheral-pinout-interrupt 迁移前先核对「DMA 完成中断与半传输」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 共享中断/未使能 NVIC 导致回调不进），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 STM32F4 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 STM32F4 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 共享中断/未使能 NVIC 导致回调不进 的差异（R06-002-cross-peripheral-pinout-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 STM32F4 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-peripheral-pinout-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 xQueueSendFromISR() 改写为 STM32F4 的 __HAL_GPIO_EXTI_CLEAR_IT()，迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-peripheral-pinout-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) gpio: Output is not enabled 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错），用 `idf.py flash` 与 `cmake --build build --target firmware` 留证并定位（R06-002-cross-peripheral-pinout-interrupt）。
- 步骤 5（验证/回归）：在 STM32F4 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-peripheral-pinout-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「DMA 完成中断与半传输」在 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）` 的读回值（R06-002-cross-peripheral-pinout-interrupt）。
- 任务 B：以 共享中断/未使能 NVIC 导致回调不进 作交叉核对，对照 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 与 `PA13/PA14（SWDIO/SWCLK）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-peripheral-pinout-interrupt）。
- 任务 C：构造「HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-peripheral-pinout-interrupt）。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-cross-peripheral-pinout-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: DMA 完成中断与半传输 | 域: 中断优先级与响应 | 焦点: NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | SysTick->CTRL（异常处理与节拍中断） / PA13/PA14（SWDIO/SWCLK） 的复用、电平、调试口与时钟约束 | R06-002-P521 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 10 ms；超时示例 1962 ms | TIM1_CR1 / TIM1_ARR；示例位域 0x68，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R885 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 839 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T816 |
| 保护/恢复与错误项 | 错误示例：RCC 外设时钟未使能，寄存器写入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E216 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | ESP32-S3 ↔ STM32F4；保留日志/波形/寄存器读回与版本 | R06-002-C295 |

- 本页核对顺序：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → TIM1_CR1 → RCC 外设时钟未使能，寄存器写入无效 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-peripheral-pinout-interrupt）。
- 本页唯一编号：R06-002-cross-peripheral-pinout-interrupt-9825；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWDIO/SWCLK）（本页 R06-002-cross-peripheral-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | NVIC_SetPriority() / NVIC_EnableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-cross-peripheral-pinout-interrupt-S1-4310 |
| 快照 2（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `cmake --build build --target firmware` | R06-002-cross-peripheral-pinout-interrupt-S2-0241 |
| 快照 3（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | xQueueSendFromISR() / portYIELD_FROM_ISR() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-cross-peripheral-pinout-interrupt-S3-7075 |
| 快照 4（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | SysTick->CTRL（异常处理与节拍中断） | HAL_NVIC_ClearPendingIRQ() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-002-cross-peripheral-pinout-interrupt-S4-0948 |
| 快照 5（中断优先级与响应） | PA13/PA14（SWDIO/SWCLK） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_SetPriority() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-002-cross-peripheral-pinout-interrupt-S5-5650 |
| 快照 6（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | HAL_NVIC_EnableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-cross-peripheral-pinout-interrupt-S6-0577 |
| 快照 7（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | TIM1_CR1 | HAL_NVIC_DisableIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-002-cross-peripheral-pinout-interrupt-S7-1963 |
| 快照 8（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | TIM1_PSC | HAL_NVIC_SetPriorityGrouping() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-gcc --version` | R06-002-cross-peripheral-pinout-interrupt-S8-7072 |
| 快照 9（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | TIM1_ARR | HAL_GPIO_EXTI_Callback() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-cross-peripheral-pinout-interrupt-S9-4980 |
| 快照 10（中断优先级与响应） | PA13/PA14（SWDIO/SWCLK） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | __HAL_GPIO_EXTI_CLEAR_IT() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `cmake --build build --target firmware` | R06-002-cross-peripheral-pinout-interrupt-S10-0124 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_0 LAT=34us FLAGS=0x46` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V155 |
| V2 | `IRQ=EXTI6 PRIO=1 GROUP=NVIC_1 LAT=19us FLAGS=0xC6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V951 |
| V3 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_2 LAT=22us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V143 |
| V4 | `IRQ=EXTI13 PRIO=1 GROUP=NVIC_3 LAT=30us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V926 |
| V5 | `IRQ=EXTI14 PRIO=10 GROUP=NVIC_1 LAT=45us FLAGS=0x45` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V070 |
| V6 | `IRQ=EXTI15 PRIO=14 GROUP=NVIC_0 LAT=35us FLAGS=0x2E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V048 |
| V7 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_0 LAT=29us FLAGS=0xD8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V452 |
| V8 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_0 LAT=3us FLAGS=0xB4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V921 |
| V9 | `IRQ=EXTI8 PRIO=7 GROUP=NVIC_2 LAT=35us FLAGS=0xAC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V509 |
| V10 | `IRQ=EXTI4 PRIO=9 GROUP=NVIC_2 LAT=45us FLAGS=0x1B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V557 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R06-002-cross-peripheral-pinout-interrupt）：适用 ESP32-S3 ↔ STM32F4，主题「DMA 完成中断与半传输」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-peripheral-pinout-003.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-pinout-002.md)
