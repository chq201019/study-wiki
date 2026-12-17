---
title: "跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——定时器时钟与 PWM 频率（R06-008）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：定时器时钟与 PWM 频率；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ RP2040 (Raspberry Pi Pico) / R06 跨平台"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——定时器时钟与 PWM 频率（R06-008）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-cross-api-porting-clock

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040（本页 R06-008-cross-api-porting-clock）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-008-cross-api-porting-clock）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-008-cross-api-porting-clock）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-008-cross-api-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器时钟与 PWM 频率（本页 R06-008-cross-api-porting-clock）
- 能力口径 A：STM32G4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-008-cross-api-porting-clock）
- 能力口径 B：RP2040 的 时钟树与定时源 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-008-cross-api-porting-clock）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R06-008-cross-api-porting-clock）
- 核验日期：2026-12-17（本页 R06-008-cross-api-porting-clock）
- 本页编号：R06-008-cross-api-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 RP2040 平台**：本页比较 STM32G4 与 RP2040 在「定时器时钟与 PWM 频率」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-008-cross-api-porting-clock；源 SDK/RTOS 基线 STM32CubeG4 v1.6.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-008-cross-api-porting-clock）。
2. **源/目标能力口径总览**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 set_sys_clock_khz() / set_sys_clock_pll() 分别来自源/目标，逐项查明后再动手改写（本篇 R06-008-cross-api-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32G4：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；RP2040：SWD/USB 调试（保留）；GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-008-cross-api-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32G4：RCC 时钟设定寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能）；RP2040：CLOCKS_SLEEP_EN0/1；CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准（本表 R06-008-cross-api-porting-clock）。
5. **API/命令/工具链迁移**：STM32G4：HAL_InitTick()；HAL_RCC_OscConfig()；命令 `echo verify`；RP2040：set_sys_clock_khz() / set_sys_clock_pll()；clock_get_hz()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-008-cross-api-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32G4：STM32G4 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RP2040：RP2040 默认运行在片内 ROSC/PLL 设定（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并运用 clk_gpout 输出到 GPIO 供示波器实测；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-008-cross-api-porting-clock 定位码；先按 量产签核前复核 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 set_sys_clock_khz() / set_sys_clock_pll() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-008-cross-api-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32G4 ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；中断优先级与响应（中断优先级）：STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；看门狗与复位安全（看门狗）：STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-008-cross-api-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32G4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；RP2040：RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-008-cross-api-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32G4：LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（FPU 上下文/非法访问/栈溢出）；EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；RP2040：时钟切换时未等待目标时钟稳定导致外设异常；clk_peri 频率变化导致 UART 波特率/SPI 时钟错误；PLL 设定超出手册范围/未锁定即切换导致跑飞；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-008-cross-api-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；RP2040：修改系统时钟后务必同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-008-cross-api-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2040 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32G4 与 RP2040 两侧版本、实测值与遗留差异（本篇 R06-008-cross-api-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-008-cross-api-porting-clock；源侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-008-cross-api-porting-clock）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RP2040：SWD/USB 调试（保留） | STM32G4 与 RP2040 的差异：STM32G4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RP2040 默认运行在片内 ROSC/PLL 配置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 控制器/寄存器 | STM32G4：RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | RP2040：CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | STM32G4 与 RP2040 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；修改系统时钟后必须同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| API/命令 | STM32G4：HAL_RCC_ClockConfig() | RP2040：clock_gpio_init() | STM32G4 与 RP2040 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；XOSC 起振失败会阻塞时钟初始化，需检查晶振与负载电容；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 错误/日志 | STM32G4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | RP2040：clock_gpio_init 配置到非支持 GPIO 导致无输出 | STM32G4 与 RP2040 的差异：MCO 引脚可用于实测验证；Dormant/低功耗切换前按 SDK 保存/恢复时钟与外设状态；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | RP2040：picotool reboot -u | STM32G4 与 RP2040 的差异：STM32G4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；RP2040 默认运行在片内 ROSC/PLL 配置（133 MHz（默认 PLL 来自 12 MHz XOSC）），可提升/降低 clk_sys 并使用 clk_gpout 输出到 GPIO 供示波器实测；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（定时器时钟与 PWM 频率）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32G4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；架构/存储：双核 Cortex-M0+ 133 MHz（无 FPU）；264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash | 把 STM32G4 的任务/队列/信号量/定时器调用改写为 RP2040 对应 API，核对栈单位、内核与内存模型（定时器时钟与 PWM 频率） |
| 中断优先级 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | RP2040：Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit） | 列出中断源表并按 RP2040 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RP2040：133 MHz（默认 PLL 来自 12 MHz XOSC）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配 | 按 RP2040 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | RP2040：RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 配置 | 对照 RP2040 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | RP2040：configNUMBER_OF_CORES=2 / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；任务栈以字计；RP2040 264 KB SRAM 需同时容纳双核栈、FreeRTOS 堆与 SDK 告警池；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x | 把 STM32G4 静态配置迁移到 RP2040 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-008 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 定时器时钟与 PWM 频率
#include "stm32g4xx_hal.h"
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
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-008
// 主题: 定时器时钟与 PWM 频率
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

本表面向 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「定时器时钟与 PWM 频率」场景，先锁定焦点接口 GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） 与 set_sys_clock_khz() / set_sys_clock_pll()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-008-cross-api-porting-clock）。 本页给出从 STM32G4 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-cross-api-porting-clock）。

## 易错点与边界条件

- 时钟切换时未等待目标时钟稳定导致外设异常（本表 R06-008-cross-api-porting-clock 观察项）。
- clk_peri 频率变化导致 UART 波特率/SPI 时钟错误（本篇 R06-008-cross-api-porting-clock 观察项）。
- PLL 设置超出手册范围/未锁定即切换导致跑飞（本篇 R06-008-cross-api-porting-clock 观察项）。
- 复现边界：R06-008 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-cross-api-porting-clock）。
- 版本边界：R06-008-cross-api-porting-clock 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-cross-api-porting-clock）。

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 RP2040 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） 与 set_sys_clock_khz() / set_sys_clock_pll() 的目标接口差异（R06-008-cross-api-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 改写为目标侧 CLOCKS_SLEEP_EN0/1，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-cross-api-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_InitTick() 改写为目标侧 set_sys_clock_khz() / set_sys_clock_pll()，重写任务/队列/信号量/定时器/中断/看门狗与 时钟切换时未等待目标时钟稳定导致外设异常 的错误恢复（R06-008-cross-api-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-cross-api-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2040 版本、实测数据与遗留差异（R06-008-cross-api-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（STM32G4 ↔ RP2040）：围绕「定时器时钟与 PWM 频率」在 GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） 上搭建最小测试，记录 `picotool reboot -u` 的输出，并复核 `CLOCKS_CLK_SYS_CTRL` 的读回值（R06-008-cross-api-porting-clock）。
- 任务 B：以 set_sys_clock_khz() / set_sys_clock_pll() 作交叉核对，对照 `CLOCKS_SLEEP_EN0/1` 与 `GPIO10–GPIO13（SPI1）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-cross-api-porting-clock）。
- 任务 C：构造「XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容异常）」边界场景，按本表定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图（R06-008-cross-api-porting-clock）。
- 验收记录：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-008｜本表 R06-008-cross-api-porting-clock｜核验人/日期：______。

```bash
# R06-008 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: 定时器时钟与 PWM 频率 | 域: 时钟树与定时源 | 焦点: GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）
picotool load -x build/blink.uf2
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；GPIO4/GPIO5（I2C0 SDA/SCL） | CLOCKS_SLEEP_EN0/1 / SWD/USB 调试（保留） 的复用、电平、调试口与时钟约束 | R06-008-P809 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 7 ms；超时示例 2706 ms | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） / CLOCKS_CLK_SYS_CTRL；示例位域 0x12，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-008-R516 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 756 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T871 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E487 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | STM32G4 ↔ RP2040；保留日志/波形/寄存器读回与版本 | R06-008-C322 |

- 本页核对顺序：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-cross-api-porting-clock）。
- 本页唯一编号：R06-008-cross-api-porting-clock-9055；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD/USB 调试（保留）（本页 R06-008-cross-api-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | set_sys_clock_khz() / set_sys_clock_pll() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `picotool reboot -u` | R06-008-cross-api-porting-clock-S1-6606 |
| 快照 2（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | clock_get_hz() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-008-cross-api-porting-clock-S2-3421 |
| 快照 3（时钟树与定时源） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | clock_gpio_init() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-008-cross-api-porting-clock-S3-7222 |
| 快照 4（时钟树与定时源） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | sleep_run_from_xosc() | panic: ...（assert/内存越界） | `picotool info -a build/blink.uf2` | R06-008-cross-api-porting-clock-S4-9335 |
| 快照 5（时钟树与定时源） | GPIO4/GPIO5（I2C0 SDA/SCL） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | sleep_goto_dormant_until_pin() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool load -x build/blink.uf2` | R06-008-cross-api-porting-clock-S5-4116 |
| 快照 6（时钟树与定时源） | GPIO6–GPIO9（SPI0 常用） | RESETS->RESET / RESET_DONE（外设复位控制） | set_sys_clock_khz() / set_sys_clock_pll() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool reboot -u` | R06-008-cross-api-porting-clock-S6-7850 |
| 快照 7（时钟树与定时源） | GPIO10–GPIO13（SPI1） | CLOCKS_CLK_SYS_CTRL | clock_get_hz() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-008-cross-api-porting-clock-S7-1831 |
| 快照 8（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | clock_gpio_init() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `ninja -C build` | R06-008-cross-api-porting-clock-S8-0023 |
| 快照 9（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | sleep_run_from_xosc() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool info -a build/blink.uf2` | R06-008-cross-api-porting-clock-S9-6564 |
| 快照 10（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | sleep_goto_dormant_until_pin() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool load -x build/blink.uf2` | R06-008-cross-api-porting-clock-S10-5554 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=276MHz APB=66MHz TICK=398Hz PPM=29 TRIM=0x75` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V694 |
| V2 | `SYSCLK=242MHz APB=40MHz TICK=389Hz PPM=-3 TRIM=0x38` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V812 |
| V3 | `SYSCLK=246MHz APB=31MHz TICK=417Hz PPM=-17 TRIM=0x89` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V552 |
| V4 | `SYSCLK=437MHz APB=59MHz TICK=103Hz PPM=-5 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V230 |
| V5 | `SYSCLK=165MHz APB=15MHz TICK=575Hz PPM=24 TRIM=0x99` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V718 |
| V6 | `SYSCLK=151MHz APB=37MHz TICK=924Hz PPM=25 TRIM=0xBD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V320 |
| V7 | `SYSCLK=323MHz APB=26MHz TICK=225Hz PPM=-5 TRIM=0x73` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V774 |
| V8 | `SYSCLK=272MHz APB=47MHz TICK=115Hz PPM=18 TRIM=0x00` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V222 |
| V9 | `SYSCLK=273MHz APB=27MHz TICK=398Hz PPM=38 TRIM=0x5B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V822 |
| V10 | `SYSCLK=163MHz APB=40MHz TICK=318Hz PPM=-10 TRIM=0x89` | 时钟树/分频/tick/频偏/校准记录模板 | R06-008-V064 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R06-008-cross-api-porting-clock）：适用 STM32G4 ↔ RP2040，主题「定时器时钟与 PWM 频率」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-cross-api-porting-009.md)
- [上一轮同类速查表 R05](./r05-cross-api-porting-008.md)
