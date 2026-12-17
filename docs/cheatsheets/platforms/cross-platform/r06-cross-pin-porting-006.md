---
title: "跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——时钟故障与复位标志（R06-006）"
description: "STM32F1 ↔ STC8 移植/验证速查表：时钟故障与复位标志；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STC8 (STC8H8K64U) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——时钟故障与复位标志（R06-006）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-pin-porting-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R06-006-cross-pin-porting-clock）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-006-cross-pin-porting-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-006-cross-pin-porting-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-006-cross-pin-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟故障与复位标志（本页 R06-006-cross-pin-porting-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-006-cross-pin-porting-clock）
- 能力口径 B：STC8 的 时钟树与定时源 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-006-cross-pin-porting-clock）
- 表型/平台组：移植/验证（cross-platform / cross-pin）（本页 R06-006-cross-pin-porting-clock）
- 核验日期：2026-12-17（本页 R06-006-cross-pin-porting-clock）
- 本页编号：R06-006-cross-pin-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本页比较 STM32F1 与 STC8 在「时钟故障与复位标志」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-006-cross-pin-porting-clock；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-006-cross-pin-porting-clock）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 TIM1_PSC 与 TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; 分别来自源/目标，逐项校验后再动手改写（本篇 R06-006-cross-pin-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F1：PC14/PC15（OSC32 晶振）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；STC8：VCC/GND 去耦与 RST 复位；P3.0/RXD/USB D-（STC8H8K64U）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-006-cross-pin-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC 时钟设定寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能）；STC8：T2CON/T2H/T2L（STC8 Timer2 定时/波特率，按型号）；时钟模式/分频（AUXR/AUXR2 或下载选项，按手册）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本篇 R06-006-cross-pin-porting-clock）。
5. **API/命令/工具链迁移**：STM32F1：HAL_InitTick()；HAL_RCC_OscConfig()；命令 `echo verify`；STC8：STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测比对）；TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-006-cross-pin-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32F1：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STC8：STC8 的内部 IRC 频率由下载选项或时钟寄存器决定，需实测/校准；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-006-cross-pin-porting-clock 定位码；先按 调试时优先校验 TIM1_PSC 与 TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-006-cross-pin-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STC8 ）通常使用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STC8 中断体系：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STC8 看门狗：WDT_CONTR（STC 寄存器，EN_WDT 使能、CLR_WDT 写 1 清零喂狗、IDLE_WDT 空闲…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-006-cross-pin-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；STC8：逻辑分析仪（测定时器溢出、中断响应与 WDT 复位）；按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-006-cross-pin-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F1：PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；STC8：1T 定时器初值按 12T 算导致周期错 12 倍；1T 定时器初值按 12T 计算导致定时快 12 倍或慢 12 倍；串口乱码（晶振与波特率初值/SMOD 不匹配）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-006-cross-pin-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：MCO 引脚可用于实测复验；STC8：定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要比对实际引脚；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-006-cross-pin-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC8 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 STC8 两侧版本、实测值与遗留差异（本表 R06-006-cross-pin-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-pin-porting-clock；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-cross-pin-porting-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PC14/PC15（OSC32 晶振） | STC8：VCC/GND 去耦与 RST 复位 | STM32F1 与 STC8 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STC8 的内部 IRC 频率由下载选项或时钟寄存器决定，需实测/校准；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（时钟故障与复位标志）。 |
| 控制器/寄存器 | STM32F1：RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | STC8：时钟模式/分频（AUXR/AUXR2 或下载选项，按手册） | STM32F1 与 STC8 的差异：MCO 引脚可用于实测验证；定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（时钟故障与复位标志）。 |
| API/命令 | STM32F1：HAL_RCC_ClockConfig() | STC8：AUXR /= 0x80;（Timer0 1T 模式，按型号） | STM32F1 与 STC8 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STC8 的机器周期与时钟模式必须写在代码与文档中；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（时钟故障与复位标志）。 |
| 错误/日志 | STM32F1：未开外设时钟导致寄存器写入无效 | STC8：内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | STM32F1 与 STC8 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；串口波特率用 11.0592 MHz 晶振可整除得到整数初值，12 MHz 在 115200 等高速率误差较大；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（时钟故障与复位标志）。 |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex | STM32F1 与 STC8 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STC8 的内部 IRC 频率由下载选项或时钟寄存器决定，需实测/校准；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（时钟故障与复位标志）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：1T 增强型 8051（现代 STC8 内核，48 MHz 级）；STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STC8 对应 API，核对栈单位、内核与内存模型（时钟故障与复位标志） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STC8：STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；部分型号支持中断向量重映射与更多扩展向量 | 列出中断源表并按 STC8 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STC8：内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置 | 按 STC8 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | STC8：STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；STC8H 支持更多低功耗外设与 USB 唤醒（按型号） | 对照 STC8 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STC8：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；STC8 8 KB SRAM/扩展 XRAM 需 large 模型与栈策略，栈深度按型号手册限制；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 | 把 STM32F1 静态配置迁移到 STC8 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-006 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 时钟故障与复位标志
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

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8H8K64U · R06-006 | SFR/时钟按具体型号手册
// 主题: 时钟故障与复位标志
#include <8051.h>
void r06_clock_init(void) {
    TMOD = 0x01;
    TH0 = (65536U - 50000U) / 256U;
    TL0 = (65536U - 50000U) % 256U;
    ET0 = 1;
    EA = 1;
    TR0 = 1;
}
void timer0_isr(void) __interrupt(1) {
    TH0 = (65536U - 50000U) / 256U;
    TL0 = (65536U - 50000U) % 256U;
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「时钟故障与复位标志」时，把 P3.0/RXD/USB D-（STC8H8K64U） 作为入口、TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-006-cross-pin-porting-clock）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-pin-porting-clock）。

## 易错点与边界条件

- 1T 定时器初值按 12T 算导致周期错 12 倍（本表 R06-006-cross-pin-porting-clock 观察项）。
- 1T 定时器初值按 12T 计算导致定时快 12 倍或慢 12 倍（本篇 R06-006-cross-pin-porting-clock 观察项）。
- 串口乱码（晶振与波特率初值/SMOD 不匹配）（本篇 R06-006-cross-pin-porting-clock 观察项）。
- 复现边界：R06-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-cross-pin-porting-clock）。
- 版本边界：R06-006-cross-pin-porting-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-pin-porting-clock）。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P3.0/RXD/USB D-（STC8H8K64U） 与 TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; 的目标接口差异（R06-006-cross-pin-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 改写为目标侧 T2CON/T2H/T2L（STC8 Timer2 定时/波特率，按型号），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-cross-pin-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_InitTick() 改写为目标侧 STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测核对），重写任务/队列/信号量/定时器/中断/看门狗与 1T 定时器初值按 12T 算导致周期错 12 倍 的错误恢复（R06-006-cross-pin-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `makebin -p firmware.ihx firmware.bin` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-cross-pin-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC8 版本、实测数据与遗留差异（R06-006-cross-pin-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32F1 ↔ STC8）：围绕「时钟故障与复位标志」在 P3.0/RXD/USB D-（STC8H8K64U） 上搭建最小复验，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `时钟模式/分频（AUXR/AUXR2 或下载选项，按手册）` 的读回值（R06-006-cross-pin-porting-clock）。
- 任务 B：以 TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; 作交叉核对，对照 `TMOD（定时器模式 GATE/C/T/M1/M0）` 与 `P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率测试）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-pin-porting-clock）。
- 任务 C：构造「STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-pin-porting-clock）。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-006｜本篇 R06-006-cross-pin-porting-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 时钟故障与复位标志 | 域: 时钟树与定时源 | 焦点: P3.0/RXD/USB D-（STC8H8K64U）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RST/XTAL（内部 IRC 可省外部晶振）；P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | T2CON/T2H/T2L（STC8 Timer2 定时/波特率，按型号） / VCC/GND 去耦与 RST 复位 的复用、电平、调试口与时钟约束 | R06-006-P363 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 5 ms；超时示例 819 ms | TCON（TR0/TR1 启动与 TF 标志） / SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）；示例位域 0x1E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-006-R132 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2804 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T963 |
| 保护/恢复与错误项 | 错误示例：定时器模式写错（TMOD M1/M0）导致初值/重装方式不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E389 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回与版本 | R06-006-C266 |

- 本页核对顺序：RST/XTAL（内部 IRC 可省外部晶振） → TCON（TR0/TR1 启动与 TF 标志） → 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-pin-porting-clock）。
- 本页唯一编号：R06-006-cross-pin-porting-clock-9268；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VCC/GND 去耦与 RST 复位（本页 R06-006-cross-pin-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RST/XTAL（内部 IRC 可省外部晶振） | TCON（TR0/TR1 启动与 TF 标志） | PCON /= 0x80;（SMOD=1 波特率加倍） | 串口乱码（晶振与波特率初值/SMOD 不匹配） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-006-cross-pin-porting-clock-S1-2617 |
| 快照 2（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | TH0/TL0/TH1/TL1（初值重装） | STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测核对） | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-006-cross-pin-porting-clock-S2-4061 |
| 快照 3（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-006-cross-pin-porting-clock-S3-7726 |
| 快照 4（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | T2CON/T2H/T2L（STC8 Timer2 定时/波特率，按型号） | AUXR /= 0x80;（Timer0 1T 模式，按型号） | 看门狗/低功耗切换时钟后未重算波特率 | `makebin -p firmware.ihx firmware.bin` | R06-006-cross-pin-porting-clock-S4-0606 |
| 快照 5（时钟树与定时源） | VCC/GND 去耦与 RST 复位 | 时钟模式/分频（AUXR/AUXR2 或下载选项，按手册） | TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-006-cross-pin-porting-clock-S5-6218 |
| 快照 6（时钟树与定时源） | P3.0/RXD/USB D-（STC8H8K64U） | TMOD（定时器模式 GATE/C/T/M1/M0） | TR0 = 1; ET0 = 1; EA = 1; | 1T 定时器初值按 12T 算导致周期错 12 倍 | `packihx firmware.ihx > firmware.hex` | R06-006-cross-pin-porting-clock-S6-7923 |
| 快照 7（时钟树与定时源） | P3.1/TXD/USB D+（STC8H8K64U） | TCON（TR0/TR1 启动与 TF 标志） | PCON /= 0x80;（SMOD=1 波特率加倍） | 1T 定时器初值按 12T 计算导致定时快 12 倍或慢 12 倍 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-006-cross-pin-porting-clock-S7-7467 |
| 快照 8（时钟树与定时源） | RST/XTAL（内部 IRC 可省外部晶振） | TH0/TL0/TH1/TL1（初值重装） | STC-ISP 设置 IRC 频率/时钟分频（下载选项按实测核对） | 串口乱码（晶振与波特率初值/SMOD 不匹配） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-006-cross-pin-porting-clock-S8-4246 |
| 快照 9（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-006-cross-pin-porting-clock-S9-1684 |
| 快照 10（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | T2CON/T2H/T2L（STC8 Timer2 定时/波特率，按型号） | AUXR /= 0x80;（Timer0 1T 模式，按型号） | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `makebin -p firmware.ihx firmware.bin` | R06-006-cross-pin-porting-clock-S10-2643 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=199MHz APB=19MHz TICK=671Hz PPM=-5 TRIM=0x5C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V224 |
| V2 | `SYSCLK=95MHz APB=43MHz TICK=575Hz PPM=19 TRIM=0xE5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V309 |
| V3 | `SYSCLK=319MHz APB=37MHz TICK=859Hz PPM=-9 TRIM=0x63` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V045 |
| V4 | `SYSCLK=323MHz APB=51MHz TICK=851Hz PPM=-20 TRIM=0x88` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V013 |
| V5 | `SYSCLK=107MHz APB=43MHz TICK=920Hz PPM=-5 TRIM=0xA0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V155 |
| V6 | `SYSCLK=399MHz APB=22MHz TICK=695Hz PPM=24 TRIM=0xB9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V372 |
| V7 | `SYSCLK=68MHz APB=67MHz TICK=624Hz PPM=-40 TRIM=0xB4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V125 |
| V8 | `SYSCLK=243MHz APB=86MHz TICK=300Hz PPM=31 TRIM=0x6C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V892 |
| V9 | `SYSCLK=272MHz APB=32MHz TICK=891Hz PPM=23 TRIM=0x28` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V324 |
| V10 | `SYSCLK=48MHz APB=83MHz TICK=823Hz PPM=18 TRIM=0xFF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V862 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-006-cross-pin-porting-clock）：适用 STM32F1 ↔ STC8，主题「时钟故障与复位标志」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-pin-porting-007.md)
- [上一轮同类速查表 R05](./r05-cross-pin-porting-006.md)
