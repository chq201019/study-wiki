---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ STM32F1 · R06-007）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：任务栈大小与高水位线；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：任务栈大小与高水位线（ESP32 classic ↔ STM32F1 · R06-007）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-porting-peripheral-rtos

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1（本页 R06-007-cross-porting-peripheral-rtos）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz（本页 R06-007-cross-porting-peripheral-rtos）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-007-cross-porting-peripheral-rtos）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-007-cross-porting-peripheral-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：任务栈大小与高水位线（本页 R06-007-cross-porting-peripheral-rtos）
- 能力口径 A：ESP32 classic 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-cross-porting-peripheral-rtos）
- 能力口径 B：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-007-cross-porting-peripheral-rtos）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R06-007-cross-porting-peripheral-rtos）
- 核验日期：2026-12-17（本页 R06-007-cross-porting-peripheral-rtos）
- 本页编号：R06-007-cross-porting-peripheral-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32 classic ↔ STM32F1**：本页比较 ESP32 classic 与 STM32F1 在「任务栈大小与高水位线」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-porting-peripheral-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-porting-peripheral-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO35（仅输入 ADC1_CH7） 与 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 分别来自两侧，不能混用外设实例名（本篇 R06-007-cross-porting-peripheral-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；GPIO21/22（I2C 常用 SDA/SCL）；STM32F1：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-007-cross-porting-peripheral-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：GPIO_PINn_REG（中断使能/状态）；中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；STM32F1：TIM1_CCR1；RCC_APB2ENR；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-007-cross-porting-peripheral-rtos）。
5. **API/命令与工具链对照**：ESP32 classic：uxTaskGetStackHighWaterMark()；vTaskList()；命令 `esptool.py --chip esp32 read_mac`；STM32F1：xTaskCreate() / osThreadNew()；vTaskDelay() / osDelay()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-007-cross-porting-peripheral-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「任务栈大小与高水位线」维度并且列出 ESP32 classic 与 STM32F1 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32 classic 侧与 STM32F1 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-porting-peripheral-rtos 定位码；记录与复现时保留 GPIO35（仅输入 ADC1_CH7） 与 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-porting-peripheral-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；时钟树与定时源（时钟）：ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-007-cross-porting-peripheral-rtos）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-007-cross-porting-peripheral-rtos）。
9. **错误码/现象与定位方法对照**：ESP32 classic：E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；Guru Meditation Error: Core panic'ed (LoadProhibited)（非法指针/栈溢出/Use-After-Free）；vApplicationStackOverflowHook（任务栈溢出钩子）；STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 STM32F1 的 `cmake --build build --target firmware` 留证（本篇 R06-007-cross-porting-peripheral-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务务必主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-007-cross-porting-peripheral-rtos）。
11. **从 ESP32 classic 迁到 STM32F1 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32F1 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-007-cross-porting-peripheral-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-cross-porting-peripheral-rtos；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-007-cross-porting-peripheral-rtos）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32 classic：GPIO_PINn_REG（中断使能/状态） | STM32F1：TIM1_CCR1 | ESP32 classic 与 STM32F1 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（任务栈大小与高水位线）。 |
| 时钟/复位/定时器寄存器 | ESP32 classic：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） | STM32F1：RCC_APB2ENR | ESP32 classic 与 STM32F1 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（任务栈大小与高水位线）。 |
| 看门狗/低功耗寄存器 | ESP32 classic：任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择） | STM32F1：RCC_APB1ENR | ESP32 classic 与 STM32F1 的差异：回调/栈/中断上下文边界按 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 核对；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（任务栈大小与高水位线）。 |
| 状态/错误标志 | ESP32 classic：ESP_ERR_INVALID_ARG（gpio_config 参数越界） | STM32F1：RCC 外设时钟未使能，寄存器写入无效 | ESP32 classic 与 STM32F1 的差异：ESP32 classic 为 Xtensa LX6 双核，ESP-IDF 默认启用 FreeRTOS SMP（两核均可运行任务），保留双核启动流程与 PRO/APP CPU 中断分发；STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（任务栈大小与高水位线）。 |
| 配置顺序与回读 | ESP32 classic：TIMG_T0CONFIG_REG / TIMG_T0ALARMLO_REG（GPTimer 硬件定时） | STM32F1：SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | ESP32 classic 与 STM32F1 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（任务栈大小与高水位线）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 STM32F1 对应 API，核对栈单位、内核与内存模型（任务栈大小与高水位线） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 列出中断源表并按 STM32F1 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32F1 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | 对照 STM32F1 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 把 ESP32 classic 静态配置迁移到 STM32F1 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-007
// 主题: 任务栈大小与高水位线
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "freertos/semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreatePinnedToCore(ctrl_task, "ctrl", 4096, NULL, 12, NULL, 0);
}
```

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-007 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 任务栈大小与高水位线
#include "stm32f1xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

## 使用与核验建议

联调 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「任务栈大小与高水位线」前，先读清 USART1 TX/RX 或板载 VCP（日志打印） 与 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-007-cross-porting-peripheral-rtos）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-porting-peripheral-rtos）。

## 易错点与边界条件

- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）（本篇 R06-007-cross-porting-peripheral-rtos 观察项）。
- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）（本篇 R06-007-cross-porting-peripheral-rtos 观察项）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）（本表 R06-007-cross-porting-peripheral-rtos 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART1 TX/RX 或板载 VCP（日志打印） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-007-cross-porting-peripheral-rtos）。
- 版本边界：R06-007-cross-porting-peripheral-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-cross-porting-peripheral-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-porting-peripheral-rtos 迁移前先核对「任务栈大小与高水位线」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 USART1 TX/RX 或板载 VCP（日志打印） 与 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 STM32F1 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 STM32F1 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 USART1 TX/RX 或板载 VCP（日志打印） 与 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 的差异（R06-007-cross-porting-peripheral-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 STM32F1 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-porting-peripheral-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 uxTaskGetStackHighWaterMark() 改写为 STM32F1 的 xTaskCreate() / osThreadNew()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-porting-peripheral-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞） 与 HardFault_Handler（未对齐访问/非法内存访问/栈溢出），用 `esptool.py --chip esp32 read_mac` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-007-cross-porting-peripheral-rtos）。
- 步骤 5（验证/回归）：在 STM32F1 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-porting-peripheral-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「任务栈大小与高水位线」在 USART1 TX/RX 或板载 VCP（日志打印） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 的读回值（R06-007-cross-porting-peripheral-rtos）。
- 任务 B：以 EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） 作交叉查验，对照 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 与 `PA9/PA10（USART1 TX/RX）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-porting-peripheral-rtos）。
- 任务 C：构造「IWDG 复位（喂狗超时或 LSI 偏差）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-porting-peripheral-rtos）。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：RTOS 内核与并发（交叉五类）｜R06-007｜本篇 R06-007-cross-porting-peripheral-rtos｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 任务栈大小与高水位线 | 域: RTOS 内核与并发 | 焦点: USART1 TX/RX 或板载 VCP（日志打印）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；PA9/PA10（USART1 TX/RX） | TIM1_CCR1 / 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） 的复用、电平、调试口与时钟约束 | R06-007-P334 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 6 ms；超时示例 2449 ms | TIM1_CR1 / TIM1_ARR；示例位域 0x6A，按 ESP32 Technical Reference Manual v5.3 读回 | R06-007-R889 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 417 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T030 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E483 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | ESP32 classic ↔ STM32F1；保留日志/波形/寄存器读回与版本 | R06-007-C610 |

- 本页核对顺序：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） → TIM1_CR1 → HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-porting-peripheral-rtos）。
- 本页唯一编号：R06-007-cross-porting-peripheral-rtos-1053；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）（本页 R06-007-cross-porting-peripheral-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | TIM1_CR1 | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `arm-none-eabi-gcc --version` | R06-007-cross-porting-peripheral-rtos-S1-0391 |
| 快照 2（RTOS 内核与并发） | PA8（TIM1_CH1，高级 PWM） | TIM1_PSC | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-007-cross-porting-peripheral-rtos-S2-2085 |
| 快照 3（RTOS 内核与并发） | PA9/PA10（USART1 TX/RX） | TIM1_ARR | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `cmake --build build --target firmware` | R06-007-cross-porting-peripheral-rtos-S3-6324 |
| 快照 4（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | TIM1_CCR1 | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-porting-peripheral-rtos-S4-1815 |
| 快照 5（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4，ADC） | RCC_APB2ENR | xTaskCreate() / osThreadNew() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-007-cross-porting-peripheral-rtos-S5-0257 |
| 快照 6（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | RCC_APB1ENR | vTaskDelay() / osDelay() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-007-cross-porting-peripheral-rtos-S6-3335 |
| 快照 7（RTOS 内核与并发） | PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | vTaskDelayUntil() | AFIO_MAPR SWJ_CFG 误配置导致 SWD 失联 | `arm-none-eabi-size build/firmware.elf` | R06-007-cross-porting-peripheral-rtos-S7-3293 |
| 快照 8（RTOS 内核与并发） | PC13（LED/侵入检测，驱动弱） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 HSE 未就绪导致串口乱码 | `STM32CubeMX -q project.ioc` | R06-007-cross-porting-peripheral-rtos-S8-7979 |
| 快照 9（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时或 LSI 偏差） | `arm-none-eabi-gcc --version` | R06-007-cross-porting-peripheral-rtos-S9-0147 |
| 快照 10（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xSemaphoreCreateBinary() / osSemaphoreNew() | HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-007-cross-porting-peripheral-rtos-S10-1144 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-147 PRIO=4 STACK=4214 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V684 |
| V2 | `TASK=ctrl-663 PRIO=3 STACK=2457 QUEUE=12 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V214 |
| V3 | `TASK=ctrl-142 PRIO=6 STACK=3040 QUEUE=31 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V085 |
| V4 | `TASK=ctrl-625 PRIO=1 STACK=2629 QUEUE=31 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V085 |
| V5 | `TASK=ctrl-560 PRIO=10 STACK=693 QUEUE=25 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V916 |
| V6 | `TASK=ctrl-489 PRIO=10 STACK=1595 QUEUE=26 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V649 |
| V7 | `TASK=ctrl-369 PRIO=4 STACK=2162 QUEUE=23 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V457 |
| V8 | `TASK=ctrl-783 PRIO=15 STACK=749 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V236 |
| V9 | `TASK=ctrl-934 PRIO=2 STACK=3965 QUEUE=18 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V325 |
| V10 | `TASK=ctrl-181 PRIO=2 STACK=858 QUEUE=21 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-007-V996 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-007-cross-porting-peripheral-rtos）：适用 ESP32 classic ↔ STM32F1，主题「任务栈大小与高水位线」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-porting-periph-008.md)
- [上一轮同类速查表 R05](./r05-cross-porting-periph-007.md)
