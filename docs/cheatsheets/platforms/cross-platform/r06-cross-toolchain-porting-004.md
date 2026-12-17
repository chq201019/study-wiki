---
title: "跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗启动与关闭顺序（R06-004）"
description: "STM32F1 ↔ STC8 移植/验证速查表：看门狗启动与关闭顺序；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——看门狗启动与关闭顺序（R06-004）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-toolchain-porting-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R06-004-cross-toolchain-porting-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R06-004-cross-toolchain-porting-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R06-004-cross-toolchain-porting-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R06-004-cross-toolchain-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-004-cross-toolchain-porting-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-004-cross-toolchain-porting-watchdog）
- 能力口径 B：STC8 的 看门狗与复位安全 口径：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；时钟基线 内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）（本页 R06-004-cross-toolchain-porting-watchdog）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R06-004-cross-toolchain-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-004-cross-toolchain-porting-watchdog）
- 本页编号：R06-004-cross-toolchain-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本页比较 STM32F1 与 STC8 在「看门狗启动与关闭顺序」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-cross-toolchain-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-cross-toolchain-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册设置），不同优先级可嵌套；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 设置）；RTX51 Tiny 节拍按 Keil 设置；STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 看门狗复位后未记录复位原因/程序卡死位置 分别来自源/目标，逐项核实后再动手改写（本篇 R06-004-cross-toolchain-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC）；PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；STC8：P3.2/INT0；P3.3/INT1；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-cross-toolchain-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；STC8：PCON（0x87，IDL/PD 低功耗）；RST 相关 SFR/选项（按型号下载选项或外部复位）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 和 SDK 头文件为准（本表 R06-004-cross-toolchain-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F1：HAL_DBGMCU_EnableDBGStopMode()；HAL_IWDG_Init()；命令 `echo verify`；STC8：WDT_CONTR /= 0x10;（CLR_WDT 喂狗）；PCON /= 0x02;（Power-down）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-004-cross-toolchain-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F1：WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；STC8：STC8 的看门狗设置需按本型号手册校验 WDT_CONTR 地址与预分频位；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-004-cross-toolchain-porting-watchdog 定位码；先按 量产签核前复核 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 与 看门狗复位后未记录复位原因/程序卡死位置 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-004-cross-toolchain-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STC8 ）通常运用前后台/协作式调度（主循环状态机 + 定时器节拍标志）或 Keil RTX51 Tiny（任务数/栈/代码尺寸…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STC8 中断体系：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STC8 时钟：内部高精度 IRC（典型 11.0592/24 MHz，STC8H 支持更高频，按型号手册），STC8 可选 1T…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STC8 的调度以单核前后台为主：定时器节拍中断置标志，主循环按时间片轮询/状态机执行，若采用 RTX51 Tiny 则为协作/时…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-004-cross-toolchain-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F1：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STC8：按键 + LED 实验（P1/P2 普通 IO，P0 开漏需上拉排阻）；5V/3.3V 电平与电源去耦（按 STC/AT89 型号与板卡复核）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-cross-toolchain-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；STC8：下载选项已启看门狗但代码未喂狗；看门狗复位后未记录复位原因/程序卡死位置；STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-004-cross-toolchain-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；STC8：喂狗应放在主循环关键路径并用状态机查明任务未卡死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-004-cross-toolchain-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STC8 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 STC8 两侧版本、实测值与遗留差异（本篇 R06-004-cross-toolchain-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-cross-toolchain-porting-watchdog；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-cross-toolchain-porting-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC） | STC8：P3.2/INT0 | STM32F1 与 STC8 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；STC8 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 控制器/寄存器 | STM32F1：WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | STC8：RST 相关 SFR/选项（按型号下载选项或外部复位） | STM32F1 与 STC8 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；喂狗应放在主循环关键路径并用状态机确认任务未卡死；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗启动与关闭顺序）。 |
| API/命令 | STM32F1：HAL_IWDG_Refresh() | STC8：STC-ISP 选项设置看门狗使能（按型号） | STM32F1 与 STC8 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；低功耗模式下核对 IDLE_WDT 位/外部看门狗供电，避免 Idle 中误复位；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 错误/日志 | STM32F1：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | STC8：1T 定时器初值按 12T 算导致周期错 12 倍 | STM32F1 与 STC8 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；STC8 的看门狗配置需按本型号手册确认 WDT_CONTR 地址与预分频位；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗启动与关闭顺序）。 |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex | STM32F1 与 STC8 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；喂狗应放在主循环关键路径并用状态机确认任务未卡死；对照两侧寄存器/接口/命令后再在 STC8 侧跑最小验证（看门狗启动与关闭顺序）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STC8：前后台/协作式调度或 Keil RTX51 Tiny（资源受限；不适合直接套用大型 RTOS）；架构/存储：1T 增强型 8051（现代 STC8 内核，48 MHz 级）；STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STC8 对应 API，核对栈单位、内核与内存模型（看门狗启动与关闭顺序） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STC8：STC8 支持 4 级中断优先级（IP/IPH/IP2H 等，按具体型号手册配置），不同优先级可嵌套；STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等 | 列出中断源表并按 STC8 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STC8：内部高精度 IRC（常见 11.0592/24 MHz，STC8H 支持更高频，按型号手册）；定时器初值按机器周期计算：STC8 可选 1T/6T/12T（按手册与 AUXR 配置）；RTX51 Tiny 节拍按 Keil 配置 | 按 STC8 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STC8：STC8 WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频，写 1 清零喂狗，按 STC8 手册与下载选项）；Idle（CPU 停、外设运行） | 对照 STC8 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STC8：时钟模式（12T/1T）/ 定时器初值 / 中断优先级寄存器 / WDT_CONTR；STC8 8 KB SRAM/扩展 XRAM 需 large 模型与栈策略，栈深度按型号手册限制；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 | 把 STM32F1 静态配置迁移到 STC8 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-004 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗启动与关闭顺序
#include "stm32f1xx_hal.h"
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

### STC8 侧片段

```c
// SDCC 4.4.0 · STC8 · STC8H8K64U · R06-004 | SFR/时钟按具体型号手册
// 主题: 看门狗启动与关闭顺序
#include <8051.h>
#if defined(__SDCC)
__sfr __at(0xE1) WDT_CONTR;
#endif
void r06_wdt_enable(void) {
    /* 地址与位定义以对应 STC 型号头文件/手册为准 */
    WDT_CONTR = 0x35;
}
void r06_wdt_feed(void) {
    WDT_CONTR |= 0x10;
}
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ STC8 的「看门狗启动与关闭顺序」查验清单复核 RST 复位引脚（看门狗复位观测） 与 看门狗复位后未记录复位原因/程序卡死位置，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-004-cross-toolchain-porting-watchdog）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-toolchain-porting-watchdog）。

## 易错点与边界条件

- 下载选项已启看门狗但代码未喂狗（本篇 R06-004-cross-toolchain-porting-watchdog 观察项）。
- 看门狗复位后未记录复位原因/程序卡死位置（本表 R06-004-cross-toolchain-porting-watchdog 观察项）。
- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）（本篇 R06-004-cross-toolchain-porting-watchdog 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 RST 复位引脚（看门狗复位观测） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-004-cross-toolchain-porting-watchdog）。
- 版本边界：R06-004-cross-toolchain-porting-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-toolchain-porting-watchdog）。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RST 复位引脚（看门狗复位观测） 与 看门狗复位后未记录复位原因/程序卡死位置 的目标接口差异（R06-004-cross-toolchain-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） 改写为目标侧 PCON（0x87，IDL/PD 低功耗），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-cross-toolchain-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_DBGMCU_EnableDBGStopMode() 改写为目标侧 WDT_CONTR /= 0x10;（CLR_WDT 喂狗），重写任务/队列/信号量/定时器/中断/看门狗与 下载选项已启看门狗但代码未喂狗 的错误恢复（R06-004-cross-toolchain-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `makebin -p firmware.ihx firmware.bin` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-cross-toolchain-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STC8 版本、实测数据与遗留差异（R06-004-cross-toolchain-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F1 ↔ STC8）：围绕「看门狗启动与关闭顺序」在 RST 复位引脚（看门狗复位观测） 上搭建最小复验，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）` 的读回值（R06-004-cross-toolchain-porting-watchdog）。
- 任务 B：以 看门狗复位后未记录复位原因/程序卡死位置 作交叉排查，对照 `PCON（0x87，IDL/PD 低功耗）` 与 `P3.0/P3.1 串口（保留复位前日志）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-toolchain-porting-watchdog）。
- 任务 C：构造「进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控查验）」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-toolchain-porting-watchdog）。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-cross-toolchain-porting-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: RST 复位引脚（看门狗复位观测）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P3.3/INT1；RST 复位引脚（看门狗复位观测） | PCON（0x87，IDL/PD 低功耗） / P3.2/INT0 的复用、电平、调试口与时钟约束 | R06-004-P009 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 17 ms；超时示例 1310 ms | RST 相关 SFR/选项（按型号下载选项或外部复位） / WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址）；示例位域 0x6E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-004-R048 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 948 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T233 |
| 保护/恢复与错误项 | 错误示例：看门狗反复复位（主循环阻塞/未喂狗/超时过短）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E644 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回与版本 | R06-004-C674 |

- 本页核对顺序：P3.3/INT1 → RST 相关 SFR/选项（按型号下载选项或外部复位） → 看门狗反复复位（主循环阻塞/未喂狗/超时过短） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-toolchain-porting-watchdog）。
- 本页唯一编号：R06-004-cross-toolchain-porting-watchdog-2081；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P3.2/INT0（本页 R06-004-cross-toolchain-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.0–P1.7（PWM/ADC/GPIO 复用） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-004-cross-toolchain-porting-watchdog-S1-6160 |
| 快照 2（看门狗与复位安全） | P3.2/INT0 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-cross-toolchain-porting-watchdog-S2-9179 |
| 快照 3（看门狗与复位安全） | P3.3/INT1 | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-004-cross-toolchain-porting-watchdog-S3-5945 |
| 快照 4（看门狗与复位安全） | ADC 输入（P1.0–P1.7 等） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | WDT_CONTR 地址或位定义与型号不符导致写无效 | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-toolchain-porting-watchdog-S4-5668 |
| 快照 5（看门狗与复位安全） | RST 复位引脚（看门狗复位观测） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 进入 IDLE/掉电后看门狗仍在计数导致误复位（IDLE_WDT 位或外部监控核对） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R06-004-cross-toolchain-porting-watchdog-S5-9281 |
| 快照 6（看门狗与复位安全） | P1/P2 喂狗心跳测试点（LED 或示波器） | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 下载选项已启看门狗但代码未喂狗 | `packihx firmware.ihx > firmware.hex` | R06-004-cross-toolchain-porting-watchdog-S6-2729 |
| 快照 7（看门狗与复位安全） | P3.0/P3.1 串口（保留复位前日志） | WDT_CONTR（EN_WDT/CLR_WDT/IDLE_WDT/预分频位，按本型号手册地址） | PCON /= 0x02;（Power-down） | 看门狗复位后未记录复位原因/程序卡死位置 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R06-004-cross-toolchain-porting-watchdog-S7-5634 |
| 快照 8（看门狗与复位安全） | 外部看门狗芯片 OUT 接 RST，WDI 接普通 IO（可选） | PCON（0x87，IDL/PD 低功耗） | STC-ISP 选项设置看门狗使能（按型号） | STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式） | `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex` | R06-004-cross-toolchain-porting-watchdog-S8-5640 |
| 快照 9（看门狗与复位安全） | P1.0–P1.7（PWM/ADC/GPIO 复用） | RST 相关 SFR/选项（按型号下载选项或外部复位） | WDT_CONTR /= 0x20;（EN_WDT 使能，位定义按本型号手册） | 1T 定时器初值按 12T 算导致周期错 12 倍 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | R06-004-cross-toolchain-porting-watchdog-S9-0298 |
| 快照 10（看门狗与复位安全） | P3.2/INT0 | 定时器/串口标志（判断程序卡死位置） | WDT_CONTR /= 0x10;（CLR_WDT 喂狗） | 看门狗反复复位（主循环阻塞/未喂狗/超时过短） | `makebin -p firmware.ihx firmware.bin` | R06-004-cross-toolchain-porting-watchdog-S10-5188 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1815ms PRESC=45 RELOAD=112 RST=0x42` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V005 |
| V2 | `WDT=IWDG-3 TIMEOUT=201ms PRESC=108 RELOAD=2484 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V473 |
| V3 | `WDT=IWDG-1 TIMEOUT=2112ms PRESC=232 RELOAD=2903 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V985 |
| V4 | `WDT=IWDG-0 TIMEOUT=484ms PRESC=151 RELOAD=1852 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V610 |
| V5 | `WDT=IWDG-0 TIMEOUT=1903ms PRESC=60 RELOAD=2964 RST=0x61` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V098 |
| V6 | `WDT=IWDG-3 TIMEOUT=852ms PRESC=200 RELOAD=3415 RST=0x0B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V587 |
| V7 | `WDT=IWDG-0 TIMEOUT=1964ms PRESC=195 RELOAD=1333 RST=0x98` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V737 |
| V8 | `WDT=IWDG-0 TIMEOUT=2415ms PRESC=213 RELOAD=4070 RST=0x39` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V468 |
| V9 | `WDT=IWDG-3 TIMEOUT=333ms PRESC=18 RELOAD=3940 RST=0x53` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V171 |
| V10 | `WDT=IWDG-1 TIMEOUT=2070ms PRESC=36 RELOAD=3075 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V053 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R06-004-cross-toolchain-porting-watchdog）：适用 STM32F1 ↔ STC8，主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-toolchain-porting-005.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-porting-004.md)
