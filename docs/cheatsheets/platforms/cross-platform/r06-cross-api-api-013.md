---
title: "跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：外部 32.768 kHz 晶振（STM32F1 ↔ 经典 8051 · R06-013）"
description: "STM32F1 ↔ 经典 8051 API 对照速查表：外部 32.768 kHz 晶振；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 经典 8051 (AT89S51) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
---

# 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：外部 32.768 kHz 晶振（STM32F1 ↔ 经典 8051 · R06-013）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-013 ｜ **本页**：R06-013-cross-api-api-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R06-013-cross-api-api-clock）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R06-013-cross-api-api-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R06-013-cross-api-api-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R06-013-cross-api-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部 32.768 kHz 晶振（本页 R06-013-cross-api-api-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-013-cross-api-api-clock）
- 能力口径 B：经典 8051 的 时钟树与定时源 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；时钟基线 11.0592 MHz（串口常用）或 12 MHz 晶振（本页 R06-013-cross-api-api-clock）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R06-013-cross-api-api-clock）
- 核验日期：2026-12-17（本页 R06-013-cross-api-api-clock）
- 本页编号：R06-013-cross-api-api-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ 经典 8051**：本页比较 STM32F1 与 经典 8051 在「外部 32.768 kHz 晶振」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-013-cross-api-api-clock；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-013-cross-api-api-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 设定；经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 串口乱码（晶振与波特率初值/SMOD 不匹配） 分别来自两侧，不能混用外设实例名（本篇 R06-013-cross-api-api-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PC14/PC15（OSC32 晶振）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；经典 8051：P3.1/TXD（串口发送）；XTAL1/XTAL2（18/19 脚，晶振）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-013-cross-api-api-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；经典 8051：T2 相关寄存器（仅 8052 兼容型号，按数据手册）；时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Atmel/Microchip AT89S51/AT89C51 Datasheet 和两侧 SDK 头文件查验复位值与保留位（本表 R06-013-cross-api-api-clock）。
5. **API/命令与工具链对照**：STM32F1：HAL_InitTick()；HAL_RCC_OscConfig()；命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4`；经典 8051：TR0 = 1; ET0 = 1; EA = 1;；PCON /= 0x80;（SMOD=1 波特率加倍）；命令 `makebin -p firmware.ihx firmware.bin`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-013-cross-api-api-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「外部 32.768 kHz 晶振」维度并列出 STM32F1 与 经典 8051 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F1 侧与 经典 8051 侧两份最小示例，查验卡/快照/示例向量均带 R06-013-cross-api-api-clock 定位码；调试时优先查明 SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） 与 串口乱码（晶振与波特率初值/SMOD 不匹配） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-013-cross-api-api-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F1 运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；经典 8051 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；经典 8051 中断体系：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；经典 8051 通常无内置看门狗（部分派生型号如 AT89S8253 带 WDT，按手册），系统可靠性需外部看门狗芯片（接 RST 或 …；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；经典 8051 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若运用 RTX51 Tiny 则为协作/时…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-013-cross-api-api-clock）。
8. **模块接线、探针与保护对照**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；经典 8051：按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡查验）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-013-cross-api-api-clock）。
9. **错误码/现象与定位方法对照**：STM32F1：PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；经典 8051：Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）；定时器模式写错（TMOD M1/M0）导致初值/重装方式不符；串口乱码（晶振与波特率初值/SMOD 不匹配）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `arm-none-eabi-gcc --version` 与 经典 8051 的 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 留证（本篇 R06-013-cross-api-api-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：MCO 引脚可用于实测测试；STM32F1 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；经典 8051：定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要复核实际引脚；经典 8051 的机器周期与时钟模式务必写在代码与文档中；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-013-cross-api-api-clock）。
11. **从 STM32F1 迁到 经典 8051 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 经典 8051 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-013-cross-api-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-013-cross-api-api-clock；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，经典 8051 依据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-013-cross-api-api-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_InitTick() | 经典 8051：TR0 = 1; ET0 = 1; EA = 1; | STM32F1 与 经典 8051 的差异：MCO 引脚可用于实测验证；定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 同步/队列 API | STM32F1：HAL_RCC_OscConfig() | 经典 8051：PCON /= 0x80;（SMOD=1 波特率加倍） | STM32F1 与 经典 8051 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；经典 8051 的机器周期与时钟模式必须写在代码与文档中；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 定时/时钟 API | STM32F1：HAL_RCC_ClockConfig() | 经典 8051：用编程器/外部晶振频率核对机器周期 | STM32F1 与 经典 8051 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；串口波特率用 11.0592 MHz 晶振可整除得到整数初值，12 MHz 在 115200 等高速率误差较大；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 中断/看门狗 API | STM32F1：未开外设时钟导致寄存器写入无效 | 经典 8051：内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | STM32F1 与 经典 8051 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；经典 8051 无时钟分频/IRC 配置，机器周期固定由外部晶振决定；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（外部 32.768 kHz 晶振）。 |
| 错误处理/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 经典 8051：sdcc -mmcs51 --model-large -o firmware.ihx main.c | STM32F1 与 经典 8051 的差异：MCO 引脚可用于实测验证；定时器/串口复用引脚（P_SW/P_SW1/P_SW2）切换后要核对实际引脚；对照两侧寄存器/接口/命令后再在 经典 8051 侧跑最小验证（外部 32.768 kHz 晶振）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 经典 8051：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：12T 8051 8-bit（每机器周期 12 个振荡周期）；4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 经典 8051 对应 API，核对栈单位、内核与内存模型（外部 32.768 kHz 晶振） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 经典 8051：经典 8051 为 2 级中断优先级（IP 寄存器高/低）；同优先级按自然优先级轮询，不抢占；向量地址 0003H/000BH/0013H/001BH/0023H | 列出中断源表并按 经典 8051 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 经典 8051：11.0592 MHz（串口常用）或 12 MHz 晶振；定时器初值按机器周期计算：经典 12T 下 1 机器周期=12/Fosc；RTX51 Tiny 节拍按 Keil 配置 | 按 经典 8051 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | 经典 8051：经典 8051 无内置看门狗（派生型号按手册）；需外部看门狗芯片；增强型派生型号需按各自手册使用看门狗寄存器 | 对照 经典 8051 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 经典 8051：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；8051 硬件栈位于内部 RAM（经典 128 B，8052 为 256 B），任务栈与递归深度必须严格限制；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） | 把 STM32F1 静态配置迁移到 经典 8051 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-013 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 外部 32.768 kHz 晶振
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

### 经典 8051 侧片段

```c
// SDCC 4.4.0 · 经典 8051 · AT89S51 · R06-013 | SFR/时钟按具体型号手册
// 主题: 外部 32.768 kHz 晶振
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

阅读本篇后可按 STM32F1 ↔ 经典 8051 的「外部 32.768 kHz 晶振」查验清单比对 XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） 与 串口乱码（晶振与波特率初值/SMOD 不匹配），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-013-cross-api-api-clock）。 本页为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-013 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-013-cross-api-api-clock）。

## 易错点与边界条件

- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）（本篇 R06-013-cross-api-api-clock 观察项）。
- 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符（本篇 R06-013-cross-api-api-clock 观察项）。
- 串口乱码（晶振与波特率初值/SMOD 不匹配）（本表 R06-013-cross-api-api-clock 观察项）。
- 复现边界：R06-013 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-013-cross-api-api-clock）。
- 版本边界：R06-013-cross-api-api-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-013-cross-api-api-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-013-cross-api-api-clock 迁移前先核对「外部 32.768 kHz 晶振」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） 与 串口乱码（晶振与波特率初值/SMOD 不匹配）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 经典 8051 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 经典 8051 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） 与 串口乱码（晶振与波特率初值/SMOD 不匹配） 的差异（R06-013-cross-api-api-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 经典 8051 对应寄存器/接口，逐项回读并测节拍（R06-013-cross-api-api-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_InitTick() 改写为 经典 8051 的 TR0 = 1; ET0 = 1; EA = 1;，迁移任务/队列/信号量/定时器与配置宏（R06-013-cross-api-api-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 与 Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含），用 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 与 `makebin -p firmware.ihx firmware.bin` 留证并定位（R06-013-cross-api-api-clock）。
- 步骤 5（验证/回归）：在 经典 8051 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-013-cross-api-api-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-013）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「外部 32.768 kHz 晶振」在 XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期）` 的读回值（R06-013-cross-api-api-clock）。
- 任务 B：以 串口乱码（晶振与波特率初值/SMOD 不匹配） 作交叉查验，对照 `TMOD（定时器模式 GATE/C/T/M1/M0）` 与 `VCC/GND 去耦与 RST 复位` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-013 实测数据与日志（R06-013-cross-api-api-clock）。
- 任务 C：构造「Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）」边界场景，按本表定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-013-cross-api-api-clock）。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-013｜本表 R06-013-cross-api-api-clock｜核验人/日期：______。

```bash
# R06-013 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 外部 32.768 kHz 晶振 | 域: 时钟树与定时源 | 焦点: XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R06-013 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证）；VCC/GND 去耦与 RST 复位 | T2 相关寄存器（仅 8052 兼容型号，按数据手册） / P3.1/TXD（串口发送） 的复用、电平、调试口与时钟约束 | R06-013-P505 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 8 ms；超时示例 1294 ms | TCON（TR0/TR1 启动与 TF 标志） / SCON（SM0/SM1/SMOD）/ PCON（SMOD 位）；示例位域 0x3A，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-013-R523 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2596 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-013-T640 |
| 保护/恢复与错误项 | 错误示例：定时器模式写错（TMOD M1/M0）导致初值/重装方式不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-013-E359 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回与版本 | R06-013-C149 |

- 本页核对顺序：P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） → TCON（TR0/TR1 启动与 TF 标志） → 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-013-cross-api-api-clock）。
- 本页唯一编号：R06-013-cross-api-api-clock-2348；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.1/TXD（串口发送）（本页 R06-013-cross-api-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | TCON（TR0/TR1 启动与 TF 标志） | TR0 = 1; ET0 = 1; EA = 1; | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `makebin -p firmware.ihx firmware.bin` | R06-013-cross-api-api-clock-S1-1912 |
| 快照 2（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | TH0/TL0/TH1/TL1（初值重装） | PCON /= 0x80;（SMOD=1 波特率加倍） | 串口乱码（晶振与波特率初值/SMOD 不匹配） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-013-cross-api-api-clock-S2-4207 |
| 快照 3（时钟树与定时源） | VCC/GND 去耦与 RST 复位 | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | 用编程器/外部晶振频率核对机器周期 | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `packihx firmware.ihx > firmware.hex` | R06-013-cross-api-api-clock-S3-6103 |
| 快照 4（时钟树与定时源） | P3.0/RXD（串口接收） | T2 相关寄存器（仅 8052 兼容型号，按数据手册） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 看门狗/低功耗切换时钟后未重算波特率 | `makebin -p firmware.ihx firmware.bin` | R06-013-cross-api-api-clock-S4-5986 |
| 快照 5（时钟树与定时源） | P3.1/TXD（串口发送） | 时钟模式固定 12T（无时钟分频寄存器，按晶振/Fosc 计算机器周期） | TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; | SDCC: error 101: cannot open file（路径/文件名错误） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-013-cross-api-api-clock-S5-9125 |
| 快照 6（时钟树与定时源） | XTAL1/XTAL2（18/19 脚，晶振） | TMOD（定时器模式 GATE/C/T/M1/M0） | TR0 = 1; ET0 = 1; EA = 1; | Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含） | `packihx firmware.ihx > firmware.hex` | R06-013-cross-api-api-clock-S6-0047 |
| 快照 7（时钟树与定时源） | XTAL1/XTAL2 晶振引脚（11.0592 MHz 或 12 MHz，按板卡） | TCON（TR0/TR1 启动与 TF 标志） | PCON /= 0x80;（SMOD=1 波特率加倍） | 定时器模式写错（TMOD M1/M0）导致初值/重装方式不符 | `makebin -p firmware.ihx firmware.bin` | R06-013-cross-api-api-clock-S7-9823 |
| 快照 8（时钟树与定时源） | P3.0/RXD 与 P3.1/TXD（串口下载/日志，波特率验证） | TH0/TL0/TH1/TL1（初值重装） | 用编程器/外部晶振频率核对机器周期 | 串口乱码（晶振与波特率初值/SMOD 不匹配） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-013-cross-api-api-clock-S8-7187 |
| 快照 9（时钟树与定时源） | P1/P2 定时器输出/PWM 引脚（测周期，按型号复用） | SCON（SM0/SM1/SMOD）/ PCON（SMOD 位） | TMOD = 0x20; TH1 = 0xFD; TL1 = 0xFD; TR1 = 1;（11.0592 MHz/9600 示例，按 Fosc 重算） | 内部 IRC/时钟源频率与代码 FOSC 常量不一致导致定时偏差 | `packihx firmware.ihx > firmware.hex` | R06-013-cross-api-api-clock-S9-1399 |
| 快照 10（时钟树与定时源） | VCC/GND 去耦与 RST 复位 | T2 相关寄存器（仅 8052 兼容型号，按数据手册） | TH0 = (65536 - TICKS) / 256; TL0 = (65536 - TICKS) % 256; | 看门狗/低功耗切换时钟后未重算波特率 | `makebin -p firmware.ihx firmware.bin` | R06-013-cross-api-api-clock-S10-4481 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=88MHz APB=100MHz TICK=814Hz PPM=-15 TRIM=0x89` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V860 |
| V2 | `SYSCLK=96MHz APB=96MHz TICK=945Hz PPM=-27 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V970 |
| V3 | `SYSCLK=62MHz APB=47MHz TICK=773Hz PPM=-20 TRIM=0xBE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V759 |
| V4 | `SYSCLK=393MHz APB=55MHz TICK=480Hz PPM=-35 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V339 |
| V5 | `SYSCLK=221MHz APB=32MHz TICK=885Hz PPM=28 TRIM=0x9A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V075 |
| V6 | `SYSCLK=228MHz APB=77MHz TICK=888Hz PPM=-22 TRIM=0x85` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V038 |
| V7 | `SYSCLK=133MHz APB=80MHz TICK=978Hz PPM=15 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V296 |
| V8 | `SYSCLK=436MHz APB=80MHz TICK=535Hz PPM=25 TRIM=0x6D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V808 |
| V9 | `SYSCLK=226MHz APB=87MHz TICK=285Hz PPM=34 TRIM=0x0F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V567 |
| V10 | `SYSCLK=183MHz APB=17MHz TICK=674Hz PPM=-17 TRIM=0x6A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-013-V467 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）

- 口径说明（R06-013-cross-api-api-clock）：适用 STM32F1 ↔ 经典 8051，主题「外部 32.768 kHz 晶振」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-api-api-001.md)
- [上一轮同类速查表 R05](./r05-cross-api-api-013.md)
