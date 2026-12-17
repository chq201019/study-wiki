---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：时钟输出引脚与频率测量（STM32F1 ↔ RP2040 · R06-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：时钟输出引脚与频率测量；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：时钟输出引脚与频率测量（STM32F1 ↔ RP2040 · R06-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-porting-api-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040（本页 R06-009-cross-porting-api-clock）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-009-cross-porting-api-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-009-cross-porting-api-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-009-cross-porting-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟输出引脚与频率测量（本页 R06-009-cross-porting-api-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-009-cross-porting-api-clock）
- 能力口径 B：RP2040 的 时钟树与定时源 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-009-cross-porting-api-clock）
- 表型/平台组：API 对照（cross-platform / cross-porting）（本页 R06-009-cross-porting-api-clock）
- 核验日期：2026-12-17（本页 R06-009-cross-porting-api-clock）
- 本页编号：R06-009-cross-porting-api-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：STM32F1 ↔ RP2040**：本页比较 STM32F1 与 RP2040 在「时钟输出引脚与频率测量」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-009-cross-porting-api-clock；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-009-cross-porting-api-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 与 clock_gpio_init() 分别来自两侧，不能混用外设实例名（本表 R06-009-cross-porting-api-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；RP2040：XOSC 晶振引脚（板载 12 MHz，按板卡原理图）；GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-009-cross-porting-api-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：TIM1_CR1；TIM1_PSC；RP2040：RESETS->RESET / RESET_DONE（外设复位控制）；CLOCKS_CLK_SYS_CTRL；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本表 R06-009-cross-porting-api-clock）。
5. **API/命令与工具链对照**：STM32F1：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；RP2040：sleep_run_from_xosc()；sleep_goto_dormant_until_pin()；命令 `picotool load -x build/blink.uf2`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-009-cross-porting-api-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「时钟输出引脚与频率测量」维度并且列出 STM32F1 与 RP2040 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R06-009-cross-porting-api-clock 定位码；联调前复核 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 与 clock_gpio_init() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-009-cross-porting-api-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-009-cross-porting-api-clock）。
8. **模块接线、探针与保护对照**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RP2040：按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-009-cross-porting-api-clock）。
9. **错误码/现象与定位方法对照**：STM32F1：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；RP2040：panic: ...（assert/内存越界）；XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容故障）；时钟切换时未等待目标时钟稳定导致外设异常；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake --build build --target firmware` 与 RP2040 的 `picotool reboot -u` 留证（本篇 R06-009-cross-porting-api-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：MCO 引脚可用于实测复验；STM32F1 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RP2040：Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；RP2040 默认运行在片内 ROSC/PLL 设置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并运用 clk_gpout 输出到 GPIO 供示波器实测；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-009-cross-porting-api-clock）。
11. **从 STM32F1 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RP2040 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-009-cross-porting-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-porting-api-clock；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-009-cross-porting-api-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_RCC_ClockConfig() | RP2040：sleep_run_from_xosc() | STM32F1 与 RP2040 的差异：MCO 引脚可用于实测验证；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 同步/队列 API | STM32F1：HAL_RCC_GetSysClockFreq() | RP2040：sleep_goto_dormant_until_pin() | STM32F1 与 RP2040 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RP2040 默认运行在片内 ROSC/PLL 配置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 定时/时钟 API | STM32F1：HAL_RCC_GetHCLKFreq() | RP2040：set_sys_clock_khz() / set_sys_clock_pll() | STM32F1 与 RP2040 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；修改系统时钟后必须同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 中断/看门狗 API | STM32F1：HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | RP2040：clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | STM32F1 与 RP2040 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；XOSC 起振失败会阻塞时钟初始化，需检查晶振与负载电容；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 错误处理/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | RP2040：picotool info -a build/blink.uf2 | STM32F1 与 RP2040 的差异：MCO 引脚可用于实测验证；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（时钟输出引脚与频率测量）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（时钟输出引脚与频率测量） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32F1 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-009 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 时钟输出引脚与频率测量
#include "stm32f1xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-009
// 主题: 时钟输出引脚与频率测量
#include "pico/stdlib.h"
#include "hardware/clocks.h"
void r06_clock_init(void) {
    bool ok = set_sys_clock_khz(133000, true);
    (void)ok;
    uint32_t sys_hz = clock_get_hz(clk_sys);
    (void)sys_hz;
}
```

## 使用与核验建议

围绕 STM32F1 ↔ RP2040 的「时钟输出引脚与频率测量」，先在实板或仿真中复验 GPIO10–GPIO13（SPI1），再对照 clock_gpio_init() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-cross-porting-api-clock）。 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-cross-porting-api-clock）。

## 易错点与边界条件

- panic: ...（assert/内存越界）（本篇 R06-009-cross-porting-api-clock 观察项）。
- XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容故障）（本篇 R06-009-cross-porting-api-clock 观察项）。
- 时钟切换时未等待目标时钟稳定导致外设异常（本篇 R06-009-cross-porting-api-clock 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO10–GPIO13（SPI1） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-009-cross-porting-api-clock）。
- 版本边界：R06-009-cross-porting-api-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-cross-porting-api-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-009-cross-porting-api-clock 迁移前先核对「时钟输出引脚与频率测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO10–GPIO13（SPI1） 与 clock_gpio_init()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 RP2040 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 RP2040 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO10–GPIO13（SPI1） 与 clock_gpio_init() 的差异（R06-009-cross-porting-api-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 RP2040 对应寄存器/接口，逐项回读并测节拍（R06-009-cross-porting-api-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_RCC_ClockConfig() 改写为 RP2040 的 sleep_run_from_xosc()，迁移任务/队列/信号量/定时器与配置宏（R06-009-cross-porting-api-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 与 panic: ...（assert/内存越界），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `picotool load -x build/blink.uf2` 留证并定位（R06-009-cross-porting-api-clock）。
- 步骤 5（验证/回归）：在 RP2040 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-009-cross-porting-api-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「时钟输出引脚与频率测量」在 GPIO10–GPIO13（SPI1） 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并比对 `PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）` 的读回值（R06-009-cross-porting-api-clock）。
- 任务 B：以 clock_gpio_init() 作交叉排查，对照 `RESETS->RESET / RESET_DONE（外设复位控制）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-porting-api-clock）。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-porting-api-clock）。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-009｜本篇 R06-009-cross-porting-api-clock｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: 时钟输出引脚与频率测量 | 域: 时钟树与定时源 | 焦点: GPIO10–GPIO13（SPI1）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）；GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | RESETS->RESET / RESET_DONE（外设复位控制） / XOSC 晶振引脚（板载 12 MHz，按板卡原理图） 的复用、电平、调试口与时钟约束 | R06-009-P612 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 9 ms；超时示例 2522 ms | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） / PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）；示例位域 0x1E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-009-R259 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2522 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T201 |
| 保护/恢复与错误项 | 错误示例：PLL 配置超出手册范围/未锁定即切换导致跑飞；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E469 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | STM32F1 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-009-C368 |

- 本页核对顺序：GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） → CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） → PLL 配置超出手册范围/未锁定即切换导致跑飞 → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-porting-api-clock）。
- 本页唯一编号：R06-009-cross-porting-api-clock-2975；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XOSC 晶振引脚（板载 12 MHz，按板卡原理图）（本页 R06-009-cross-porting-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO10–GPIO13（SPI1） | CLOCKS_CLK_SYS_CTRL | sleep_run_from_xosc() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool info -a build/blink.uf2` | R06-009-cross-porting-api-clock-S1-1918 |
| 快照 2（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | sleep_goto_dormant_until_pin() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `picotool load -x build/blink.uf2` | R06-009-cross-porting-api-clock-S2-1950 |
| 快照 3（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | set_sys_clock_khz() / set_sys_clock_pll() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `picotool reboot -u` | R06-009-cross-porting-api-clock-S3-1552 |
| 快照 4（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | clock_get_hz() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-009-cross-porting-api-clock-S4-4644 |
| 快照 5（时钟树与定时源） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | clock_gpio_init() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-009-cross-porting-api-clock-S5-0083 |
| 快照 6（时钟树与定时源） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | sleep_run_from_xosc() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-009-cross-porting-api-clock-S6-2513 |
| 快照 7（时钟树与定时源） | GPIO4/GPIO5（I2C0 SDA/SCL） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | sleep_goto_dormant_until_pin() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool load -x build/blink.uf2` | R06-009-cross-porting-api-clock-S7-8286 |
| 快照 8（时钟树与定时源） | GPIO6–GPIO9（SPI0 常用） | RESETS->RESET / RESET_DONE（外设复位控制） | set_sys_clock_khz() / set_sys_clock_pll() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool reboot -u` | R06-009-cross-porting-api-clock-S8-5526 |
| 快照 9（时钟树与定时源） | GPIO10–GPIO13（SPI1） | CLOCKS_CLK_SYS_CTRL | clock_get_hz() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-009-cross-porting-api-clock-S9-0023 |
| 快照 10（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | clock_gpio_init() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `ninja -C build` | R06-009-cross-porting-api-clock-S10-2962 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=191MHz APB=32MHz TICK=553Hz PPM=-29 TRIM=0xFC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V380 |
| V2 | `SYSCLK=58MHz APB=15MHz TICK=471Hz PPM=-3 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V705 |
| V3 | `SYSCLK=301MHz APB=23MHz TICK=117Hz PPM=36 TRIM=0x18` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V611 |
| V4 | `SYSCLK=219MHz APB=29MHz TICK=136Hz PPM=-18 TRIM=0xCB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V036 |
| V5 | `SYSCLK=165MHz APB=48MHz TICK=582Hz PPM=-14 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V856 |
| V6 | `SYSCLK=284MHz APB=44MHz TICK=386Hz PPM=-10 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V675 |
| V7 | `SYSCLK=230MHz APB=28MHz TICK=830Hz PPM=9 TRIM=0x74` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V773 |
| V8 | `SYSCLK=234MHz APB=22MHz TICK=809Hz PPM=-38 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V942 |
| V9 | `SYSCLK=78MHz APB=91MHz TICK=642Hz PPM=-4 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V895 |
| V10 | `SYSCLK=257MHz APB=14MHz TICK=256Hz PPM=12 TRIM=0xE3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-009-V525 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-009-cross-porting-api-clock）：适用 STM32F1 ↔ RP2040，主题「时钟输出引脚与频率测量」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-cross-porting-api-010.md)
- [上一轮同类速查表 R05](./r05-cross-porting-api-009.md)
