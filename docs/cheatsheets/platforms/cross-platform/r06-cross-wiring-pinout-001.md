---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：RTOS 任务创建与优先级（ESP32-S3 ↔ STM32F4 · R06-001）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：RTOS 任务创建与优先级；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：RTOS 任务创建与优先级（ESP32-S3 ↔ STM32F4 · R06-001）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-wiring-pinout-rtos

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4（本页 R06-001-cross-wiring-pinout-rtos）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R06-001-cross-wiring-pinout-rtos）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R06-001-cross-wiring-pinout-rtos）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R06-001-cross-wiring-pinout-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 任务创建与优先级（本页 R06-001-cross-wiring-pinout-rtos）
- 能力口径 A：ESP32-S3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-wiring-pinout-rtos）
- 能力口径 B：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-cross-wiring-pinout-rtos）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R06-001-cross-wiring-pinout-rtos）
- 核验日期：2026-12-17（本页 R06-001-cross-wiring-pinout-rtos）
- 本页编号：R06-001-cross-wiring-pinout-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-S3 ↔ STM32F4**：本页比较 ESP32-S3 与 STM32F4 在「RTOS 任务创建与优先级」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-wiring-pinout-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-wiring-pinout-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 GPIO0（strapping/BOOT） 与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 分别来自两侧，不能混用外设实例名（本表 R06-001-cross-wiring-pinout-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO33–GPIO37（Octal PSRAM 模组占用）；STM32F4：PC6–PC9（TIM3/TIM8 复用，SDIO）；PD12–PD15（TIM4_CH1–4，LED）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-001-cross-wiring-pinout-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名）；任务栈/堆：FreeRTOS heap（heap_1–heap_5 经 CONFIG_FREERTOS_MEM_ALLOC 选择）；STM32F4：基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-001-cross-wiring-pinout-rtos）。
5. **API/命令与工具链对照**：ESP32-S3：xSemaphoreCreateBinary() / xSemaphoreTake()；xSemaphoreCreateMutex()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；STM32F4：vTaskStartScheduler() / osKernelStart()；uxTaskGetStackHighWaterMark()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-001-cross-wiring-pinout-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「RTOS 任务创建与优先级」维度并列出 ESP32-S3 与 STM32F4 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 STM32F4 侧两份最小示例，查验卡/快照/示例向量均带 R06-001-cross-wiring-pinout-rtos 定位码；写代码前先锁定 GPIO0（strapping/BOOT） 与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-cross-wiring-pinout-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（包含 IDLE 任务，配…；STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-001-cross-wiring-pinout-rtos）。
8. **模块接线、探针与保护对照**：ESP32-S3：状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-001-cross-wiring-pinout-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-S3：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；configASSERT 触发（非法优先级、栈溢出、在 ISR 中调用非 FromISR API）；E (log) task_wdt: Task watchdog got triggered（任务长时间不让出/阻塞）；STM32F4：在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py size-components` 与 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 留证（本表 R06-001-cross-wiring-pinout-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 比对；ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-001-cross-wiring-pinout-rtos）。
11. **从 ESP32-S3 迁到 STM32F4 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32F4 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-wiring-pinout-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-cross-wiring-pinout-rtos；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-001-cross-wiring-pinout-rtos）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试/烧录与复位引脚 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32F4：PC6–PC9（TIM3/TIM8 复用，SDIO） | ESP32-S3 与 STM32F4 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 中断/GPIO 输入与复用 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32F4：PD12–PD15（TIM4_CH1–4，LED） | ESP32-S3 与 STM32F4 的差异：ESP32-S3 为 Xtensa LX7 双核，ESP-IDF 默认启用 FreeRTOS SMP，可用 xTaskCreatePinnedToCore 将实时任务绑定到 CPU0/CPU1；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 时钟/晶振与测试点 | ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） | STM32F4：PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | ESP32-S3 与 STM32F4 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | STM32F4：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | ESP32-S3 与 STM32F4 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（RTOS 任务创建与优先级）。 |
| 测量与验证点 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | STM32F4：USART1 TX/RX 或板载 VCP（日志打印） | ESP32-S3 与 STM32F4 的差异：回调/栈/中断上下文边界按 ESP32-S3 Technical Reference Manual v1.7 与 ESP-IDF v5.5.x 核对；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（RTOS 任务创建与优先级）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 STM32F4 对应 API，核对栈单位、内核与内存模型（RTOS 任务创建与优先级） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 列出中断源表并按 STM32F4 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32F4 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ULP-RISC-V 协处理器可在低功耗域运行 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | 对照 STM32F4 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 把 ESP32-S3 静态配置迁移到 STM32F4 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: RTOS 任务创建与优先级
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

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-001 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: RTOS 任务创建与优先级
#include "stm32f4xx_hal.h"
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

联调 ESP32-S3 ↔ STM32F4（ESP32-S3 ↔ STM32F4）的「RTOS 任务创建与优先级」前，先读清 TIM1_PSC 与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-001-cross-wiring-pinout-rtos）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-wiring-pinout-rtos）。

## 易错点与边界条件

- 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault（本表 R06-001-cross-wiring-pinout-rtos 观察项）。
- HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常（本篇 R06-001-cross-wiring-pinout-rtos 观察项）。
- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）（本表 R06-001-cross-wiring-pinout-rtos 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 任务创建与优先级」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-cross-wiring-pinout-rtos）。
- 版本边界：R06-001-cross-wiring-pinout-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-cross-wiring-pinout-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-wiring-pinout-rtos 迁移前先核对「RTOS 任务创建与优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 TIM1_PSC 与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 STM32F4 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 STM32F4 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 TIM1_PSC 与 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 的差异（R06-001-cross-wiring-pinout-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 STM32F4 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-wiring-pinout-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 xSemaphoreCreateBinary() / xSemaphoreTake() 改写为 STM32F4 的 vTaskStartScheduler() / osKernelStart()，迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-wiring-pinout-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault，用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 留证并定位（R06-001-cross-wiring-pinout-rtos）。
- 步骤 5（验证/回归）：在 STM32F4 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-wiring-pinout-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「RTOS 任务创建与优先级」在 TIM1_PSC 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并复核 `RCC_APB1ENR` 的读回值（R06-001-cross-wiring-pinout-rtos）。
- 任务 B：以 HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 作交叉核对，对照 `FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE` 与 `普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-wiring-pinout-rtos）。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-wiring-pinout-rtos）。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-cross-wiring-pinout-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: RTOS 任务创建与优先级 | 域: RTOS 内核与并发 | 焦点: TIM1_PSC
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）；普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） / PC6–PC9（TIM3/TIM8 复用，SDIO） 的复用、电平、调试口与时钟约束 | R06-001-P054 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 8 ms；超时示例 1982 ms | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） / RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位）；示例位域 0x48，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R673 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2337 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T298 |
| 保护/恢复与错误项 | 错误示例：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E044 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | ESP32-S3 ↔ STM32F4；保留日志/波形/寄存器读回与版本 | R06-001-C666 |

- 本页核对顺序：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） → SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） → FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-wiring-pinout-rtos）。
- 本页唯一编号：R06-001-cross-wiring-pinout-rtos-7003；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PC6–PC9（TIM3/TIM8 复用，SDIO）（本页 R06-001-cross-wiring-pinout-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xSemaphoreCreateBinary() / osSemaphoreNew() | Flash latency 与主频不匹配导致取指 HardFault | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-cross-wiring-pinout-rtos-S1-8764 |
| 快照 2（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-001-cross-wiring-pinout-rtos-S2-7665 |
| 快照 3（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R06-001-cross-wiring-pinout-rtos-S3-4875 |
| 快照 4（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `arm-none-eabi-size build/firmware.elf` | R06-001-cross-wiring-pinout-rtos-S4-5350 |
| 快照 5（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `STM32CubeMX -q project.ioc` | R06-001-cross-wiring-pinout-rtos-S5-3849 |
| 快照 6（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | TIM1_CR1 | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-gcc --version` | R06-001-cross-wiring-pinout-rtos-S6-1482 |
| 快照 7（RTOS 内核与并发） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | TIM1_PSC | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-cross-wiring-pinout-rtos-S7-8861 |
| 快照 8（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK） | TIM1_ARR | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | `cmake --build build --target firmware` | R06-001-cross-wiring-pinout-rtos-S8-3055 |
| 快照 9（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | TIM1_CCMR1 | xTaskCreate() / osThreadNew() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-cross-wiring-pinout-rtos-S9-5426 |
| 快照 10（RTOS 内核与并发） | PB6/PB7（I2C1，TIM4_CH1/CH2） | RCC_AHB1ENR | vTaskDelay() / osDelay() | RCC 外设时钟未使能，寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R06-001-cross-wiring-pinout-rtos-S10-7773 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-720 PRIO=7 STACK=2762 QUEUE=12 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V877 |
| V2 | `TASK=ctrl-566 PRIO=19 STACK=3086 QUEUE=25 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V199 |
| V3 | `TASK=ctrl-498 PRIO=11 STACK=901 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V786 |
| V4 | `TASK=ctrl-410 PRIO=14 STACK=4293 QUEUE=16 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V163 |
| V5 | `TASK=ctrl-813 PRIO=10 STACK=4180 QUEUE=10 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V726 |
| V6 | `TASK=ctrl-729 PRIO=5 STACK=284 QUEUE=20 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V380 |
| V7 | `TASK=ctrl-984 PRIO=9 STACK=3126 QUEUE=11 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V300 |
| V8 | `TASK=ctrl-888 PRIO=19 STACK=729 QUEUE=27 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V781 |
| V9 | `TASK=ctrl-838 PRIO=10 STACK=2627 QUEUE=15 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V548 |
| V10 | `TASK=ctrl-469 PRIO=16 STACK=2625 QUEUE=23 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V373 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R06-001-cross-wiring-pinout-rtos）：适用 ESP32-S3 ↔ STM32F4，主题「RTOS 任务创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-wiring-pinout-002.md)
- [上一轮同类速查表 R05](./r05-cross-wiring-pinout-001.md)
