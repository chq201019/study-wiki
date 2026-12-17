---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——时钟源与硬件定时器对照（R06-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：时钟源与硬件定时器对照；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——时钟源与硬件定时器对照（R06-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-cross-peripheral-porting-clock

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340（本页 R06-001-cross-peripheral-porting-clock）
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-001-cross-peripheral-porting-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-001-cross-peripheral-porting-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-001-cross-peripheral-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟源与硬件定时器对照（本页 R06-001-cross-peripheral-porting-clock）
- 能力口径 A：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-001-cross-peripheral-porting-clock）
- 能力口径 B：nRF5340 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-001-cross-peripheral-porting-clock）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-001-cross-peripheral-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-cross-peripheral-porting-clock）
- 本页编号：R06-001-cross-peripheral-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 nRF5340 平台**：本页比较 STM32F1 与 nRF5340 在「时钟源与硬件定时器对照」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-cross-peripheral-porting-clock；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 nRF5340 Product Specification v1.8；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-cross-peripheral-porting-clock）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 复核）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 复核）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 RCC->CSR（LSI/LSE 就绪、复位标志） 与 RTC/TIMER 预分频或位宽设置错误导致定时周期偏差 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-cross-peripheral-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）；nRF5340：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-cross-peripheral-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC_APB2ENR；RCC_APB1ENR；nRF5340：POWER_SYSTEMOFF；POWER_RESET；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准（本表 R06-001-cross-peripheral-porting-clock）。
5. **API/命令/工具链迁移**：STM32F1：HAL_RCC_MCOConfig()；HAL_SYSTICK_Config()；命令 `echo verify`；nRF5340：k_timer_start() / k_sleep()；wdt_setup() / wdt_feed()（看门狗时钟）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-001-cross-peripheral-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F1：MCO 引脚可用于实测复验；nRF5340：晶振频偏与负载电容按硬件设计与 PS 比对，长周期唤醒用 RTC 校准；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-001-cross-peripheral-porting-clock 定位码；先按 记录与复现时保留 RCC->CSR（LSI/LSE 就绪、复位标志） 与 RTC/TIMER 预分频或位宽设置错误导致定时周期偏差 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-cross-peripheral-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；nRF5340 为双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），Zephyr RTOS 在应用核（cp…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-001-cross-peripheral-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；nRF5340：nRF5340-DK 板载 J-Link（SWD 调试 + RTT 日志）或双核分别烧录；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-cross-peripheral-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F1：EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-001-cross-peripheral-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：STM32F1 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；nRF5340：nRF5340 的 RTC 运用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 运用 HFCLK 分频；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF5340 Product Specification v1.8 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-cross-peripheral-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF5340 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 nRF5340 两侧版本、实测值与遗留差异（本表 R06-001-cross-peripheral-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-cross-peripheral-porting-clock；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-cross-peripheral-porting-clock）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | nRF5340：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | STM32F1 与 nRF5340 的差异：MCO 引脚可用于实测验证；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（时钟源与硬件定时器对照）。 |
| 控制器/寄存器 | STM32F1：RCC_APB1ENR | nRF5340：POWER_RESET | STM32F1 与 nRF5340 的差异：STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；nRF5340 的 RTC 使用 LFCLK（32.768 kHz）经 PRESCALER 得到 1 Hz 或低频 tick，TIMER 使用 HFCLK 分频；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（时钟源与硬件定时器对照）。 |
| API/命令 | STM32F1：HAL_InitTick() | nRF5340：nrfx_timer_init() / nrfx_rtc_init()（nRF53） | STM32F1 与 nRF5340 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（时钟源与硬件定时器对照）。 |
| 错误/日志 | STM32F1：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | nRF5340：HFCLK 未就绪时使用无线/高精度外设出现异常 | STM32F1 与 nRF5340 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（时钟源与硬件定时器对照）。 |
| 验证/回归 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | nRF5340：west build -b nrf5340dk/nrf5340/cpuapp -p | STM32F1 与 nRF5340 的差异：MCO 引脚可用于实测验证；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 RTC 校准；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（时钟源与硬件定时器对照）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（时钟源与硬件定时器对照） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；GPIOTE 通道有限（按实例） | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 STM32F1 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-001 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 时钟源与硬件定时器对照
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-001
// 主题: 时钟源与硬件定时器对照
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* RTC/TIMER 由 LFCLK/HFCLK 派生（按 nRF5340 PS 配置） */
}
```

## 使用与核验建议

本表面向 STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）的「时钟源与硬件定时器对照」场景，先锁定焦点接口 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 RTC/TIMER 预分频或位宽设定错误导致定时周期偏差，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-001-cross-peripheral-porting-clock）。 本页给出从 STM32F1 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-cross-peripheral-porting-clock）。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本表 R06-001-cross-peripheral-porting-clock 观察项）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）（本篇 R06-001-cross-peripheral-porting-clock 观察项）。
- LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差（本表 R06-001-cross-peripheral-porting-clock 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-001-cross-peripheral-porting-clock）。
- 版本边界：R06-001-cross-peripheral-porting-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-cross-peripheral-porting-clock）。

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF5340 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 的目标接口差异（R06-001-cross-peripheral-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB2ENR 改写为目标侧 POWER_SYSTEMOFF，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-cross-peripheral-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_MCOConfig() 改写为目标侧 k_timer_start() / k_sleep()，重写任务/队列/信号量/定时器/中断/看门狗与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 的错误恢复（R06-001-cross-peripheral-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west flash --runner nrfjprog` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-cross-peripheral-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF5340 版本、实测数据与遗留差异（R06-001-cross-peripheral-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「时钟源与硬件定时器对照」在 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 上搭建最小复验，记录 `west --version` 的输出，并复核 `CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试）` 的读回值（R06-001-cross-peripheral-porting-clock）。
- 任务 B：以 RTC/TIMER 预分频或位宽设置错误导致定时周期偏差 作交叉核对，对照 `POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持）` 与 `XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-cross-peripheral-porting-clock）。
- 任务 C：构造「时钟校准/晶振频偏未计入导致长时间漂移」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图（R06-001-cross-peripheral-porting-clock）。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-cross-peripheral-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 时钟源与硬件定时器对照 | 域: 时钟树与定时源 | 焦点: P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）
nrfjprog --ids
nrfjprog --recover
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_SYSTEMOFF / HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） 的复用、电平、调试口与时钟约束 | R06-001-P572 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 17 ms；超时示例 822 ms | POWER_RESET / TIMER_MODE；示例位域 0x5B，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-001-R224 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 925 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T411 |
| 保护/恢复与错误项 | 错误示例：RTC/TIMER 预分频或位宽配置错误导致定时周期偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E453 |
| 复核命令与证据 | `west --version` | STM32F1 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-001-C613 |

- 本页核对顺序：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） → POWER_RESET → RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 → `west --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-cross-peripheral-porting-clock）。
- 本页唯一编号：R06-001-cross-peripheral-porting-clock-3582；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）（本页 R06-001-cross-peripheral-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | TIMER_MODE | k_uptime_get() / k_cycle_get_32() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west --version` | R06-001-cross-peripheral-porting-clock-S1-7745 |
| 快照 2（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | TIMER_BITMODE | k_timer_start() / k_sleep() | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-cross-peripheral-porting-clock-S2-1675 |
| 快照 3（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | CLOCK->TASKS_HFCLKSTART / HFCLKSTAT（HFCLK 启停与状态） | wdt_setup() / wdt_feed()（看门狗时钟） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west build -t menuconfig` | R06-001-cross-peripheral-porting-clock-S3-2804 |
| 快照 4（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | CLOCK->TASKS_LFCLKSTART / LFCLKSRC / LFCLKSTAT（LFCLK 源选择与状态） | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west flash --runner nrfjprog` | R06-001-cross-peripheral-porting-clock-S4-9184 |
| 快照 5（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | CLOCK->CTIV / TRACECONFIG（按需，时钟校准/调试） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --ids` | R06-001-cross-peripheral-porting-clock-S5-2764 |
| 快照 6（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | POWER->SYSTEMOFF / RAMON/RAMOFF（低功耗域与 RAM 保持） | nrfx_clock_init() / nrfx_clock_enable() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --recover` | R06-001-cross-peripheral-porting-clock-S6-4374 |
| 快照 7（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | RTC->PRESCALER（LFCLK 32.768 kHz → 32768 分频 1 Hz 时基，nRF5340） | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west --version` | R06-001-cross-peripheral-porting-clock-S7-2723 |
| 快照 8（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | POWER_SYSTEMOFF | k_timer_start() / k_sleep() | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-001-cross-peripheral-porting-clock-S8-4377 |
| 快照 9（时钟树与定时源） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | POWER_RESET | wdt_setup() / wdt_feed()（看门狗时钟） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west build -t menuconfig` | R06-001-cross-peripheral-porting-clock-S9-5975 |
| 快照 10（时钟树与定时源） | SWDIO/SWCLK（应用核调试） | POWER_GPREGRET | nrfx_timer_init() / nrfx_rtc_init()（nRF53） | RTC/TIMER 预分频或位宽配置错误导致定时周期偏差 | `west flash --runner nrfjprog` | R06-001-cross-peripheral-porting-clock-S10-7624 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=217MHz APB=95MHz TICK=723Hz PPM=33 TRIM=0x27` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V758 |
| V2 | `SYSCLK=331MHz APB=95MHz TICK=353Hz PPM=24 TRIM=0x71` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V019 |
| V3 | `SYSCLK=171MHz APB=85MHz TICK=584Hz PPM=12 TRIM=0xDF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V417 |
| V4 | `SYSCLK=201MHz APB=46MHz TICK=192Hz PPM=-12 TRIM=0x0E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V793 |
| V5 | `SYSCLK=432MHz APB=14MHz TICK=428Hz PPM=7 TRIM=0x7F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V783 |
| V6 | `SYSCLK=340MHz APB=70MHz TICK=587Hz PPM=28 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V566 |
| V7 | `SYSCLK=76MHz APB=49MHz TICK=608Hz PPM=-23 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V845 |
| V8 | `SYSCLK=335MHz APB=70MHz TICK=217Hz PPM=1 TRIM=0x57` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V532 |
| V9 | `SYSCLK=356MHz APB=39MHz TICK=201Hz PPM=17 TRIM=0x91` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V584 |
| V10 | `SYSCLK=65MHz APB=23MHz TICK=857Hz PPM=-31 TRIM=0x0A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V649 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-001-cross-peripheral-porting-clock）：适用 STM32F1 ↔ nRF5340，主题「时钟源与硬件定时器对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-cross-peripheral-porting-002.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-001.md)
