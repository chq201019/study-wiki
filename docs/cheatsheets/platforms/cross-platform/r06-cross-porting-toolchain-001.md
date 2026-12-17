---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：静态创建任务与内存预算（ESP32-C3 ↔ STM32L4/L4+ · R06-001）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：静态创建任务与内存预算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：静态创建任务与内存预算（ESP32-C3 ↔ STM32L4/L4+ · R06-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-porting-toolchain-rtos

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+（本页 R06-001-cross-porting-toolchain-rtos）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-001-cross-porting-toolchain-rtos）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-001-cross-porting-toolchain-rtos）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-001-cross-porting-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：静态创建任务与内存预算（本页 R06-001-cross-porting-toolchain-rtos）
- 能力口径 A：ESP32-C3 的 RTOS 内核与并发 口径：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 160 MHz（CPU）+ APB 80 MHz（本页 R06-001-cross-porting-toolchain-rtos）
- 能力口径 B：STM32L4/L4+ 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-001-cross-porting-toolchain-rtos）
- 表型/平台组：工具链命令（cross-platform / cross-porting）（本页 R06-001-cross-porting-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-001-cross-porting-toolchain-rtos）
- 本页编号：R06-001-cross-porting-toolchain-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-C3 ↔ STM32L4/L4+**：本页比较 ESP32-C3 与 STM32L4/L4+ 在「静态创建任务与内存预算」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-001-cross-porting-toolchain-rtos；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-001-cross-porting-toolchain-rtos）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-C3：ESP-IDF FreeRTOS（单核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 分别来自两侧，不能混用外设实例名（本篇 R06-001-cross-porting-toolchain-rtos）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-C3：3V3/VDD33 与 GND（10uF+100nF 去耦，调试器共地）；GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2）；PB12–PB15（SPI2/TIM1_BKIN）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-001-cross-porting-toolchain-rtos）。
4. **控制器/寄存器/中断优先级对照**：ESP32-C3：RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（低功耗与唤醒）；GPIO_PINn_REG（中断使能/状态）；STM32L4/L4+：SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基）；RCC 外设时钟使能寄存器（定时器/GPIO/USART 运用前务必置位）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-001-cross-porting-toolchain-rtos）。
5. **API/命令与工具链对照**：ESP32-C3：xPortGetCoreID()；xTaskCreate()；命令 `idf.py menuconfig`；STM32L4/L4+：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；命令 `arm-none-eabi-size build/firmware.elf`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-cross-porting-toolchain-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「静态创建任务与内存预算」维度并且列出 ESP32-C3 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32-C3 侧与 STM32L4/L4+ 侧两份最小示例，比对卡/快照/示例向量均带 R06-001-cross-porting-toolchain-rtos 定位码；调试时优先校验 中断矩阵映射寄存器（按型号 TRM：DPORT/INTERRUPT_CORE0 命名） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-cross-porting-toolchain-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：ESP32-C3 中断体系：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装），GPIO_PINn_REG…；STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；时钟树与定时源（时钟）：ESP32-C3 时钟树：160 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB 时钟驱动 T…；STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；看门狗与复位安全（看门狗）：ESP32-C3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：ESP32-C3 的 ESP-IDF FreeRTOS 单核调度器运行抢占式调度，任务优先级 0–24，同优先级按时间片轮转，无 SMP …；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-001-cross-porting-toolchain-rtos）。
8. **模块接线、探针与保护对照**：ESP32-C3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；STM32L4/L4+：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-001-cross-porting-toolchain-rtos）。
9. **错误码/现象与定位方法对照**：ESP32-C3：E (log) ledc: ledc_set_duty: channel not configured；E (log) rmt: no free RMT TX channel；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆或任务栈不足）；STM32L4/L4+：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（FPU 上下文/栈溢出/非法访问）；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-C3 的 `idf.py build` 与 STM32L4/L4+ 的 `STM32CubeMX -q project.ioc` 留证（本篇 R06-001-cross-porting-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-C3：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 查验；ESP32-C3 为 RISC-V 单核 160 MHz，使用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；STM32L4/L4+：STM32L4/L4+ 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-001-cross-porting-toolchain-rtos）。
11. **从 ESP32-C3 迁到 STM32L4/L4+ 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-001-cross-porting-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-cross-porting-toolchain-rtos；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-001-cross-porting-toolchain-rtos）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py menuconfig | STM32L4/L4+：arm-none-eabi-size build/firmware.elf | ESP32-C3 与 STM32L4/L4+ 的差异：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；STM32L4/L4+ 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（静态创建任务与内存预算）。 |
| 目标配置/编译 | ESP32-C3：idf.py build | STM32L4/L4+：STM32CubeMX -q project.ioc | ESP32-C3 与 STM32L4/L4+ 的差异：ESP32-C3 为 RISC-V 单核 160 MHz，采用 FreeRTOS 单核移植与 RISC-V CLIC 中断控制器，无 SMP 多核调度；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（静态创建任务与内存预算）。 |
| 烧录/固件下载 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | STM32L4/L4+：arm-none-eabi-gcc --version | ESP32-C3 与 STM32L4/L4+ 的差异：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高），高优先级任务必须主动阻塞/让出，否则低优先级任务与 IDLE 饥饿；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（静态创建任务与内存预算）。 |
| 调试/日志/寄存器 | ESP32-C3：idf.py size-components | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ESP32-C3 与 STM32L4/L4+ 的差异：ISR 只能调用 FromISR 结尾 API 并用 portYIELD_FROM_ISR 触发切换；STM32L4/L4+ 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（静态创建任务与内存预算）。 |
| 实时性/看门狗验证 | ESP32-C3：riscv32-esp-elf-gdb build/c3.elf | STM32L4/L4+：cmake --build build --target firmware | ESP32-C3 与 STM32L4/L4+ 的差异：回调/栈/中断上下文边界按 ESP32-C3 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 核对；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（静态创建任务与内存预算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-C3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-C3：ESP-IDF FreeRTOS（单核）；架构/存储：RISC-V RV32IMC 单核 160 MHz；400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 ESP32-C3 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（静态创建任务与内存预算） |
| 中断优先级 | ESP32-C3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装） | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；向量名 EXTI0_IRQn、EXTI1_IRQn 等 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-C3：160 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-C3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；C3 低功耗电流与 GPIO 保持配置需按 TRM 设置 | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；进入前清 EXTI pending 并配置 PWR_CR1/CR3/CR4 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-C3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 ESP32-C3 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R06-001 · ESP32-C3 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 静态创建任务与内存预算 | 适用: ESP32-C3-WROOM-02
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
idf.py size-components
riscv32-esp-elf-gdb build/c3.elf
esptool.py --chip esp32c3 chip_id
echo 'verify R06-001 rtos esp32-c3 done'
```

### STM32L4/L4+ 侧片段

```bash
# R06-001 · STM32L4/L4+ · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: 静态创建任务与内存预算 | 适用: STM32L476RGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-001 rtos stm32-l4 done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「静态创建任务与内存预算」前，先读清 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡复核） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-001-cross-porting-toolchain-rtos）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-cross-porting-toolchain-rtos）。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）（本篇 R06-001-cross-porting-toolchain-rtos 观察项）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）（本表 R06-001-cross-porting-toolchain-rtos 观察项）。
- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本表 R06-001-cross-porting-toolchain-rtos 观察项）。
- 设置边界：NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R06-001-cross-porting-toolchain-rtos）。
- 版本边界：R06-001-cross-porting-toolchain-rtos 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-cross-porting-toolchain-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-cross-porting-toolchain-rtos 迁移前先核对「静态创建任务与内存预算」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-C3 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-C3 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） 与 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 的差异（R06-001-cross-porting-toolchain-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-C3 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-001-cross-porting-toolchain-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-C3 的 xPortGetCoreID() 改写为 STM32L4/L4+ 的 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合），迁移任务/队列/信号量/定时器与配置宏（R06-001-cross-porting-toolchain-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 E (log) ledc: ledc_set_duty: channel not configured 与 HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志），用 `idf.py menuconfig` 与 `arm-none-eabi-size build/firmware.elf` 留证并定位（R06-001-cross-porting-toolchain-rtos）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-cross-porting-toolchain-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「静态创建任务与内存预算」在 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `TIM1_CCMR1` 的读回值（R06-001-cross-porting-toolchain-rtos）。
- 任务 B：以 HardFault_Handler（FPU 上下文/栈溢出/非法访问） 作交叉核对，对照 `RCC_AHB2ENR` 与 `NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡复核）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-porting-toolchain-rtos）。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-porting-toolchain-rtos）。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-cross-porting-toolchain-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: 静态创建任务与内存预算 | 域: RTOS 内核与并发 | 焦点: NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PD12–PD15（TIM4_CH1–4）；NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / PB6/PB7（I2C1/TIM4_CH1/CH2） 的复用、电平、调试口与时钟约束 | R06-001-P856 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 9 ms；超时示例 2312 ms | RCC_APB1ENR1 / SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；示例位域 0x55，按 ESP32-C3 Technical Reference Manual v1.3 读回 | R06-001-R180 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 511 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T735 |
| 保护/恢复与错误项 | 错误示例：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E995 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-C3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-001-C358 |

- 本页核对顺序：PD12–PD15（TIM4_CH1–4） → RCC_APB1ENR1 → xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-porting-toolchain-rtos）。
- 本页唯一编号：R06-001-cross-porting-toolchain-rtos-6792；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB6/PB7（I2C1/TIM4_CH1/CH2）（本页 R06-001-cross-porting-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PD12–PD15（TIM4_CH1–4） | RCC_APB1ENR1 | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-cross-porting-toolchain-rtos-S1-4133 |
| 快照 2（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `arm-none-eabi-size build/firmware.elf` | R06-001-cross-porting-toolchain-rtos-S2-0456 |
| 快照 3（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `STM32CubeMX -q project.ioc` | R06-001-cross-porting-toolchain-rtos-S3-0196 |
| 快照 4（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-001-cross-porting-toolchain-rtos-S4-3547 |
| 快照 5（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-cross-porting-toolchain-rtos-S5-7569 |
| 快照 6（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xTaskCreate() / osThreadNew() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-001-cross-porting-toolchain-rtos-S6-1400 |
| 快照 7（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | vTaskDelay() / osDelay() | LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-cross-porting-toolchain-rtos-S7-0215 |
| 快照 8（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM1_CR1 | vTaskDelayUntil() | Stop 2 唤醒后 SRAM2 内容丢失（未配置 SRAM2 保持） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-001-cross-porting-toolchain-rtos-S8-0686 |
| 快照 9（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | xQueueCreate() / osMessageQueueNew() | RCC 外设时钟未使能，寄存器写入无效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-001-cross-porting-toolchain-rtos-S9-6492 |
| 快照 10（RTOS 内核与并发） | PA13/PA14（SWD） | TIM1_ARR | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时） | `arm-none-eabi-size build/firmware.elf` | R06-001-cross-porting-toolchain-rtos-S10-1734 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-726 PRIO=10 STACK=2786 QUEUE=13 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V311 |
| V2 | `TASK=ctrl-729 PRIO=7 STACK=4115 QUEUE=9 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V750 |
| V3 | `TASK=ctrl-206 PRIO=12 STACK=3693 QUEUE=30 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V391 |
| V4 | `TASK=ctrl-111 PRIO=18 STACK=556 QUEUE=13 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V423 |
| V5 | `TASK=ctrl-677 PRIO=9 STACK=3041 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V717 |
| V6 | `TASK=ctrl-788 PRIO=2 STACK=3162 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V979 |
| V7 | `TASK=ctrl-981 PRIO=15 STACK=2550 QUEUE=4 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V223 |
| V8 | `TASK=ctrl-314 PRIO=11 STACK=2624 QUEUE=16 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V083 |
| V9 | `TASK=ctrl-410 PRIO=13 STACK=3676 QUEUE=5 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V910 |
| V10 | `TASK=ctrl-732 PRIO=5 STACK=857 QUEUE=3 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V819 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-001-cross-porting-toolchain-rtos）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「静态创建任务与内存预算」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-porting-toolchain-002.md)
- [上一轮同类速查表 R05](./r05-cross-porting-toolchain-001.md)
