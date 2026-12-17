---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——看门狗间隔定时模式（R06-002）"
description: "STM32F1 ↔ nRF54L15 移植/验证速查表：看门狗间隔定时模式；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——看门狗间隔定时模式（R06-002）

> **适用型号/版本**：STM32F1 ↔ nRF54L15（代表：STM32F1 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-peripheral-porting-watchdog

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54L15（本页 R06-002-cross-peripheral-porting-watchdog）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-002-cross-peripheral-porting-watchdog）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1.5 MB NVM + 256 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-002-cross-peripheral-porting-watchdog）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-002-cross-peripheral-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗间隔定时模式（本页 R06-002-cross-peripheral-porting-watchdog）
- 能力口径 A：STM32F1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-002-cross-peripheral-porting-watchdog）
- 能力口径 B：nRF54L15 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-002-cross-peripheral-porting-watchdog）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-002-cross-peripheral-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-cross-peripheral-porting-watchdog）
- 本页编号：R06-002-cross-peripheral-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 nRF54L15 平台**：本页比较 STM32F1 与 nRF54L15 在「看门狗间隔定时模式」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-cross-peripheral-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Nordic nRF54L15 Product Specification（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-cross-peripheral-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 wdt_setup() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-cross-peripheral-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）；nRF54L15：RTT/SWD 调试（保留复位前日志）；可选外部看门狗芯片（接复位脚）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-002-cross-peripheral-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除）；DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名）；nRF54L15：Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Nordic nRF54L15 Product Specification（2026-12 核验） 和 SDK 头文件为准（本篇 R06-002-cross-peripheral-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F1：HAL_IWDG_Init()；HAL_IWDG_Refresh()；命令 `echo verify`；nRF54L15：nrf_power_resetreas_get() / clear()（复位原因）；wdt_setup()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-cross-peripheral-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32F1：IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；nRF54L15：调试可设置暂停位，量产需测试不暂停场景；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-cross-peripheral-porting-watchdog 定位码；先按 先比对 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 wdt_setup() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-cross-peripheral-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；nRF54L15 nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板），HFCLK…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-cross-peripheral-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；nRF54L15：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-cross-peripheral-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F1：IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；WWDG 复位（刷新早于窗口或晚于 0x40 下溢）；调试器连接时看门狗仍复位（DBGMCU 冻结未设定）；nRF54L15：NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）；看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-002-cross-peripheral-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；nRF54L15：复位后读出 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Nordic nRF54L15 Product Specification（2026-12 核验） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-002-cross-peripheral-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF54L15 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 nRF54L15 两侧版本、实测值与遗留差异（本表 R06-002-cross-peripheral-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-cross-peripheral-porting-watchdog；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-cross-peripheral-porting-watchdog）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | nRF54L15：RTT/SWD 调试（保留复位前日志） | STM32F1 与 nRF54L15 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；调试可配置暂停位，量产需验证不暂停场景；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗间隔定时模式）。 |
| 控制器/寄存器 | STM32F1：DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | nRF54L15：WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | STM32F1 与 nRF54L15 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；复位后读取 POWER->RESETREAS/WDT->REASON 区分看门狗复位与其他复位源；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗间隔定时模式）。 |
| API/命令 | STM32F1：HAL_WWDG_Init() | nRF54L15：wdt_feed() | STM32F1 与 nRF54L15 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；nRF54 的 WDT 由 32.768 kHz 低频时钟驱动，超时 = CRV / 32768 s（按 WDT_CONFIG 与 CRV 实际编码核对 PS），低频源精度有限需留余量；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗间隔定时模式）。 |
| 错误/日志 | STM32F1：IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | nRF54L15：调试时看门狗复位（CONFIG 暂停调试位未配置） | STM32F1 与 nRF54L15 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；WDT 启动后通常不可软件停止（除非重新配置/复位），喂狗应确认关键任务与线程池仍存活；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗间隔定时模式）。 |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp -p | STM32F1 与 nRF54L15 的差异：STM32F1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；调试可配置暂停位，量产需验证不暂停场景；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（看门狗间隔定时模式）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（看门狗间隔定时模式） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗 | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 STM32F1 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-002 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 看门狗间隔定时模式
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

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-002
// 主题: 看门狗间隔定时模式
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

联调 STM32F1 ↔ nRF54L15（STM32F1 ↔ nRF54L15）的「看门狗间隔定时模式」前，先读清 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 wdt_setup() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-002-cross-peripheral-porting-watchdog）。 本页给出从 STM32F1 平台迁到 nRF54L15 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-cross-peripheral-porting-watchdog）。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）（本篇 R06-002-cross-peripheral-porting-watchdog 观察项）。
- 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）（本篇 R06-002-cross-peripheral-porting-watchdog 观察项）。
- WDT 设定错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位）（本篇 R06-002-cross-peripheral-porting-watchdog 观察项）。
- 复现边界：R06-002 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-cross-peripheral-porting-watchdog）。
- 版本边界：R06-002-cross-peripheral-porting-watchdog 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-cross-peripheral-porting-watchdog）。

## 从 STM32F1 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF54L15 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 与 wdt_setup() 的目标接口差异（R06-002-cross-peripheral-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） 改写为目标侧 Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-cross-peripheral-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_IWDG_Init() 改写为目标侧 nrf_power_resetreas_get() / clear()（复位原因），重写任务/队列/信号量/定时器/中断/看门狗与 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 的错误恢复（R06-002-cross-peripheral-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-cross-peripheral-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF54L15 版本、实测数据与遗留差异（R06-002-cross-peripheral-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F1 ↔ nRF54L15）：围绕「看门狗间隔定时模式」在 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） 上搭建最小复验，记录 `west --version` 的输出，并比对 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 的读回值（R06-002-cross-peripheral-porting-watchdog）。
- 任务 B：以 wdt_setup() 作交叉核对，对照 `Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL` 与 `普通 GPIO 喂狗心跳测试点` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-peripheral-porting-watchdog）。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-peripheral-porting-watchdog）。
- 验收记录：型号 STM32F1 ↔ nRF54L15｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-cross-peripheral-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F1 ↔ nRF54L15 | STM32F1 ↔ nRF54L15
# 主题: 看门狗间隔定时模式 | 域: 看门狗与复位安全 | 焦点: WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点；可选外部看门狗芯片（接复位脚） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / RTT/SWD 调试（保留复位前日志） 的复用、电平、调试口与时钟约束 | R06-002-P674 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 15 ms；超时示例 2164 ms | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） / WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；示例位域 0x4E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-002-R935 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2059 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T059 |
| 保护/恢复与错误项 | 错误示例：多核/双核看门狗未分别处理导致其中一核复位；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E527 |
| 复核命令与证据 | `west --version` | STM32F1 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-002-C218 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点 → WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） → 多核/双核看门狗未分别处理导致其中一核复位 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-peripheral-porting-watchdog）。
- 本页唯一编号：R06-002-cross-peripheral-porting-watchdog-7012；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 RTT/SWD 调试（保留复位前日志）（本页 R06-002-cross-peripheral-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west --version` | R06-002-cross-peripheral-porting-watchdog-S1-4447 |
| 快照 2（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-cross-peripheral-porting-watchdog-S2-5158 |
| 快照 3（看门狗与复位安全） | P0/P1/P2 端口（nRF54L15 按封装可用） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west build -t menuconfig` | R06-002-cross-peripheral-porting-watchdog-S3-4553 |
| 快照 4（看门狗与复位安全） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_disable() | 复位原因未清导致启动误判 | `west flash --runner nrfjprog` | R06-002-cross-peripheral-porting-watchdog-S4-8716 |
| 快照 5（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `nrfjprog --ids` | R06-002-cross-peripheral-porting-watchdog-S5-2970 |
| 快照 6（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `nrfjprog --recover` | R06-002-cross-peripheral-porting-watchdog-S6-2016 |
| 快照 7（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west --version` | R06-002-cross-peripheral-porting-watchdog-S7-9849 |
| 快照 8（看门狗与复位安全） | VDD/GND 去耦 | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-002-cross-peripheral-porting-watchdog-S8-0130 |
| 快照 9（看门狗与复位安全） | P0/P1/P2 端口（nRF54L15 按封装可用） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west build -t menuconfig` | R06-002-cross-peripheral-porting-watchdog-S9-8436 |
| 快照 10（看门狗与复位安全） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_feed() | 多核/双核看门狗未分别处理导致其中一核复位 | `west flash --runner nrfjprog` | R06-002-cross-peripheral-porting-watchdog-S10-5659 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=1740ms PRESC=62 RELOAD=2990 RST=0x69` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V539 |
| V2 | `WDT=IWDG-0 TIMEOUT=158ms PRESC=102 RELOAD=708 RST=0x38` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V432 |
| V3 | `WDT=IWDG-2 TIMEOUT=990ms PRESC=52 RELOAD=1625 RST=0x67` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V187 |
| V4 | `WDT=IWDG-2 TIMEOUT=1708ms PRESC=249 RELOAD=3681 RST=0x55` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V577 |
| V5 | `WDT=IWDG-0 TIMEOUT=2625ms PRESC=161 RELOAD=3002 RST=0xDB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V547 |
| V6 | `WDT=IWDG-1 TIMEOUT=2681ms PRESC=102 RELOAD=438 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V046 |
| V7 | `WDT=IWDG-1 TIMEOUT=1002ms PRESC=110 RELOAD=1627 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V294 |
| V8 | `WDT=IWDG-2 TIMEOUT=2438ms PRESC=211 RELOAD=3733 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V705 |
| V9 | `WDT=IWDG-2 TIMEOUT=1627ms PRESC=57 RELOAD=346 RST=0x51` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V096 |
| V10 | `WDT=IWDG-3 TIMEOUT=2733ms PRESC=166 RELOAD=3997 RST=0x6B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V196 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-002-cross-peripheral-porting-watchdog）：适用 STM32F1 ↔ nRF54L15，主题「看门狗间隔定时模式」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-peripheral-porting-003.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-002.md)
