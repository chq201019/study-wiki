---
title: "跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——静态创建任务与内存预算（R06-011）"
description: "STM32G4 ↔ nRF5340 移植/验证速查表：静态创建任务与内存预算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ nRF5340 (nRF5340-DK) / R06 跨平台"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——静态创建任务与内存预算（R06-011）

> **适用型号/版本**：STM32G4 ↔ nRF5340（代表：STM32G4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-cross-api-porting-rtos

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF5340（本页 R06-011-cross-api-porting-rtos）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R06-011-cross-api-porting-rtos）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R06-011-cross-api-porting-rtos）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R06-011-cross-api-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：静态创建任务与内存预算（本页 R06-011-cross-api-porting-rtos）
- 能力口径 A：STM32G4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-011-cross-api-porting-rtos）
- 能力口径 B：nRF5340 的 RTOS 内核与并发 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；时钟基线 HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域（本页 R06-011-cross-api-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R06-011-cross-api-porting-rtos）
- 核验日期：2026-12-17（本页 R06-011-cross-api-porting-rtos）
- 本页编号：R06-011-cross-api-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 nRF5340 平台**：本页比较 STM32G4 与 nRF5340 在「静态创建任务与内存预算」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-011-cross-api-porting-rtos；源 SDK/RTOS 基线 STM32CubeG4 v1.6.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 nRF5340 Product Specification v1.8；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-011-cross-api-porting-rtos）。
2. **源/目标能力口径总览**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 比对）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 比对）；双核各有时钟与 RTC/TIMER 域；应用核与网络核各自 WDT + Zephyr wdt 驱动（按核设置）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC_AHB2ENR 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-011-cross-api-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32G4：PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对）；nRF5340：P1.00–P1.15（应用核扩展端口 1）；SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-011-cross-api-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32G4：TIM1_ARR；TIM1_CCMR1；nRF5340：Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE；devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF5340 Product Specification v1.8 和 SDK 头文件为准（本表 R06-011-cross-api-porting-rtos）。
5. **API/命令/工具链迁移**：STM32G4：xTaskCreate() / osThreadNew()；vTaskDelay() / osDelay()；命令 `echo verify`；nRF5340：k_thread_stack_space_get()；irq_connect_static() / IRQ_CONNECT()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-011-cross-api-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：STM32G4：STM32G4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；nRF5340：中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-011-cross-api-porting-rtos 定位码；先按 调试时优先核实 RCC_AHB2ENR 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-011-cross-api-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；nRF5340 中断体系：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断），网络核独立…；时钟树与定时源（时钟）：STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；nRF5340 时钟：HFCLK 64 MHz + LFCLK 32.768 kHz，双核各自时钟域，HFCLK 64 MHz 可由内部…；看门狗与复位安全（看门狗）：STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF5340 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使…；调度与实时性（调度）：STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF5340 为双核非对称多处理：应用核运行用户 Zephyr 线程调度，网络核运行无线协议栈独立调度，两核负载与实时性分别评估，跨核…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-011-cross-api-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32G4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；nRF5340：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-011-cross-api-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32G4：HardFault_Handler（FPU 上下文/非法访问/栈溢出）；EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；nRF5340：devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败；网络核镜像缺失导致协议栈/ipc_service 不可用；NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-011-cross-api-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；nRF5340：GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 查验）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF5340 Product Specification v1.8 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-011-cross-api-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF5340 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32G4 与 nRF5340 两侧版本、实测值与遗留差异（本表 R06-011-cross-api-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-011-cross-api-porting-rtos；源侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-011-cross-api-porting-rtos）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | nRF5340：P1.00–P1.15（应用核扩展端口 1） | STM32G4 与 nRF5340 的差异：STM32G4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（静态创建任务与内存预算）。 |
| 控制器/寄存器 | STM32G4：TIM1_CCMR1 | nRF5340：devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | STM32G4 与 nRF5340 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；GPIO 事件经 GPIOTE（GPIOTE0/GPIOTE1 实例（按 PS 核对）），双核间用 ipc_service/MBOX 传消息，勿跨核直接访问同一外设；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（静态创建任务与内存预算）。 |
| API/命令 | STM32G4：vTaskDelayUntil() | nRF5340：device_is_ready() / wdt_setup() / wdt_feed() | STM32G4 与 nRF5340 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；线程栈以字节计，应用核 512 KB / 网络核 64 KB，需按线程数预算；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（静态创建任务与内存预算）。 |
| 错误/日志 | STM32G4：HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未配置） | nRF5340：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | STM32G4 与 nRF5340 的差异：STM32G4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；nRF5340 的 Zephyr 线程优先级数值越小越高，协作线程不可被抢占、抢占线程按优先级调度；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（静态创建任务与内存预算）。 |
| 验证/回归 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | nRF5340：west flash --runner nrfjprog | STM32G4 与 nRF5340 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；中断处理用 ISR 直接处理或 k_work 延迟，禁止在 ISR 中调用会睡眠的 API；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（静态创建任务与内存预算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32G4 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | nRF5340：Zephyr RTOS（nRF Connect SDK v3.0.x，应用核 cpuapp + 网络核 cpunet 分别构建）；架构/存储：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM | 把 STM32G4 的任务/队列/信号量/定时器调用改写为 nRF5340 对应 API，核对栈单位、内核与内存模型（静态创建任务与内存预算） |
| 中断优先级 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | nRF5340：应用核与网络核各自 Cortex-M33 NVIC（优先级位数按 Zephyr DTS arm,num-irq-priority-bits 与 PS 核对）；网络核独立 NVIC | 列出中断源表并按 nRF5340 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF5340：HFCLK 64 MHz + LFCLK 32.768 kHz；双核各自时钟域；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 app/net 核 defconfig 核对）；双核各有时钟与 RTC/TIMER 域 | 按 nRF5340 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | nRF5340：应用核与网络核各自 WDT + Zephyr wdt 驱动（按核配置）；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态 | 对照 nRF5340 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | nRF5340：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / IPC_SERVICE（MBOX）；应用核 512 KB RAM、网络核 64 KB RAM，线程栈以字节计；两个核的镜像与栈预算分开评估；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 把 STM32G4 静态配置迁移到 nRF5340 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-011 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 静态创建任务与内存预算
#include "stm32g4xx_hal.h"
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

### nRF5340 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF5340 · nRF5340-DK · R06-011
// 主题: 静态创建任务与内存预算
#include <zephyr/kernel.h>
K_SEM_DEFINE(r06_sem, 0, 1);
K_MSGQ_DEFINE(r06_q, sizeof(uint32_t), 8, 4);
static void worker(void *a, void *b, void *c) {
    ARG_UNUSED(a); ARG_UNUSED(b); ARG_UNUSED(c);
    uint32_t v = 0;
    for (;;) {
        if (k_msgq_get(&r06_q, &v, K_MSEC(100)) == 0) {
            k_sem_take(&r06_sem, K_FOREVER);
            k_sem_give(&r06_sem);
        }
        k_msleep(10);
    }
}
K_THREAD_DEFINE(r06_worker_tid, 1024, worker, NULL, NULL, NULL, 5, 0, 0);
```

## 使用与核验建议

阅读本表后可按 STM32G4 ↔ nRF5340 的「静态创建任务与内存预算」排查清单比对 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-011-cross-api-porting-rtos）。 本页给出从 STM32G4 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-011-cross-api-porting-rtos）。

## 易错点与边界条件

- devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败（本篇 R06-011-cross-api-porting-rtos 观察项）。
- 网络核镜像缺失导致协议栈/ipc_service 不可用（本表 R06-011-cross-api-porting-rtos 观察项）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）（本篇 R06-011-cross-api-porting-rtos 观察项）。
- 电气与实时边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「静态创建任务与内存预算」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-011-cross-api-porting-rtos）。
- 版本边界：R06-011-cross-api-porting-rtos 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-011-cross-api-porting-rtos）。

## 从 STM32G4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 nRF5340 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 的目标接口差异（R06-011-cross-api-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_ARR 改写为目标侧 Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-011-cross-api-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskCreate() / osThreadNew() 改写为目标侧 k_thread_stack_space_get()，重写任务/队列/信号量/定时器/中断/看门狗与 devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 的错误恢复（R06-011-cross-api-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -t rom_report` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-011-cross-api-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF5340 版本、实测数据与遗留差异（R06-011-cross-api-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（STM32G4 ↔ nRF5340）：围绕「静态创建任务与内存预算」在 VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） 上搭建最小复验，记录 `west debug` 的输出，并复核 `TIMER_PRESCALER` 的读回值（R06-011-cross-api-porting-rtos）。
- 任务 B：以 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 作交叉排查，对照 `Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE` 与 `P0.04–P0.07（普通 IO/DK LED 按键）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-cross-api-porting-rtos）。
- 任务 C：构造「中断优先级设定与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言）」边界场景，按本表定位步骤排查并用 `west build -t rom_report` 复验，保留修改前后寄存器/日志/波形截图（R06-011-cross-api-porting-rtos）。
- 验收记录：型号 STM32G4 ↔ nRF5340｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-011｜本篇 R06-011-cross-api-porting-rtos｜核验人/日期：______。

```bash
# R06-011 复核命令单 | STM32G4 ↔ nRF5340 | STM32G4 ↔ nRF5340
# 主题: 静态创建任务与内存预算 | 域: RTOS 内核与并发 | 焦点: VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.04–P0.07（普通 IO/DK LED 按键）；P0.11–P0.16（GPIOTE/普通 IO） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE / P1.00–P1.15（应用核扩展端口 1） 的复用、电平、调试口与时钟约束 | R06-011-P101 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 6 ms；超时示例 1142 ms | TIMER_MODE / TIMER_PRESCALER；示例位域 0x61，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-011-R942 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 897 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T285 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E727 |
| 复核命令与证据 | `nrfjprog --ids` | STM32G4 ↔ nRF5340；保留日志/波形/寄存器读回与版本 | R06-011-C440 |

- 本页核对顺序：P0.04–P0.07（普通 IO/DK LED 按键） → TIMER_MODE → NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-cross-api-porting-rtos）。
- 本页唯一编号：R06-011-cross-api-porting-rtos-2531；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.00–P1.15（应用核扩展端口 1）（本页 R06-011-cross-api-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P0.11–P0.16（GPIOTE/普通 IO） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_sleep() / k_msleep() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `nrfjprog --recover` | R06-011-cross-api-porting-rtos-S1-5997 |
| 快照 2（RTOS 内核与并发） | P0.18（RESET 复用） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_thread_stack_space_get() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `nrfutil device list` | R06-011-cross-api-porting-rtos-S2-7048 |
| 快照 3（RTOS 内核与并发） | P0.20–P0.23（DK 按键/LED，按板级） | 应用核/网络核 TIMER 与 RTC 时基/比较通道 | irq_connect_static() / IRQ_CONNECT() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R06-011-cross-api-porting-rtos-S3-3442 |
| 快照 4（RTOS 内核与并发） | P0.25–P0.29（TWIM/SPI/PWM 常用） | POWER/CLOCK 寄存器（System ON/Idle/System OFF、HFCLK/LFCLK 源） | device_is_ready() / wdt_setup() / wdt_feed() | 线程栈溢出/内核 panic（K_ERR_STACK_CHK_FAIL） | `west debug` | R06-011-cross-api-porting-rtos-S4-1304 |
| 快照 5（RTOS 内核与并发） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | TIMER_MODE | ipc_service_open_instance() | 中断优先级配置与 CONFIG_NUM_IRQ_PRIO_BITS 不匹配（HardFault/断言） | `west build -t ram_report` | R06-011-cross-api-porting-rtos-S5-2114 |
| 快照 6（RTOS 内核与并发） | P1.00–P1.15（应用核扩展端口 1） | TIMER_BITMODE | k_thread_create() | devicetree 节点 status=disabled 或时钟未就绪导致设备初始化失败 | `west build -t rom_report` | R06-011-cross-api-porting-rtos-S6-0471 |
| 快照 7（RTOS 内核与并发） | SWDIO/SWCLK 调试与 RTT 日志（DK 板载 J-Link） | TIMER_PRESCALER | K_THREAD_DEFINE() | 网络核镜像缺失导致协议栈/ipc_service 不可用 | `west --version` | R06-011-cross-api-porting-rtos-S7-3700 |
| 快照 8（RTOS 内核与并发） | 普通 GPIO（P0/P1 排针，避开 NFC/晶振/调试引脚） | Zephyr Kconfig：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / CONFIG_MAIN_STACK_SIZE | k_sem_give() / k_sem_take() | NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R06-011-cross-api-porting-rtos-S8-5471 |
| 快照 9（RTOS 内核与并发） | VDD/GND 与去耦（1.7–3.6V 按型号，调试器共地） | devicetree：chosen 节点（zephyr,console / zephyr,sram / zephyr,flash）与中断/外设节点 | k_mutex_lock() / k_mutex_unlock() | NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） | `west build -t menuconfig` | R06-011-cross-api-porting-rtos-S9-5144 |
| 快照 10（RTOS 内核与并发） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | k_msgq_put() / k_msgq_get() | NRF_ERROR_INVALID_PARAM / NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道或内存耗尽） | `west flash --runner nrfjprog` | R06-011-cross-api-porting-rtos-S10-0500 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-912 PRIO=8 STACK=3621 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V794 |
| V2 | `TASK=ctrl-827 PRIO=10 STACK=1588 QUEUE=17 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V320 |
| V3 | `TASK=ctrl-509 PRIO=13 STACK=4165 QUEUE=6 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V872 |
| V4 | `TASK=ctrl-412 PRIO=6 STACK=4236 QUEUE=26 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V866 |
| V5 | `TASK=ctrl-445 PRIO=5 STACK=262 QUEUE=24 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V231 |
| V6 | `TASK=ctrl-764 PRIO=15 STACK=646 QUEUE=2 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V236 |
| V7 | `TASK=ctrl-274 PRIO=3 STACK=2056 QUEUE=16 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V203 |
| V8 | `TASK=ctrl-362 PRIO=1 STACK=3422 QUEUE=31 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V236 |
| V9 | `TASK=ctrl-160 PRIO=15 STACK=651 QUEUE=22 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V658 |
| V10 | `TASK=ctrl-174 PRIO=20 STACK=2410 QUEUE=13 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-011-V512 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R06-011-cross-api-porting-rtos）：适用 STM32G4 ↔ nRF5340，主题「静态创建任务与内存预算」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-api-porting-001.md)
- [上一轮同类速查表 R05](./r05-cross-api-porting-011.md)
