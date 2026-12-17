---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——Tickless Idle 低功耗节拍（R06-002）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：Tickless Idle 低功耗节拍；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 (STM32H743ZIT6) ↔ STM32G0 (STM32G030F6P6) / R06 跨平台"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——Tickless Idle 低功耗节拍（R06-002）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-cross-porting-rtos

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0（本页 R06-002-stm32-cross-porting-rtos）
- 芯片/内核：Cortex-M7 480–550 MHz / Cortex-M0+ 64 MHz（本页 R06-002-stm32-cross-porting-rtos）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-002-stm32-cross-porting-rtos）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R06-002-stm32-cross-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：Tickless Idle 低功耗节拍（本页 R06-002-stm32-cross-porting-rtos）
- 能力口径 A：STM32H7 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-002-stm32-cross-porting-rtos）
- 能力口径 B：STM32G0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz（本页 R06-002-stm32-cross-porting-rtos）
- 表型/平台组：移植/验证（stm32 / stm32-cross）（本页 R06-002-stm32-cross-porting-rtos）
- 核验日期：2026-12-17（本页 R06-002-stm32-cross-porting-rtos）
- 本页编号：R06-002-stm32-cross-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H7 平台迁到 STM32G0 平台**：本页比较 STM32H7 与 STM32G0 在「Tickless Idle 低功耗节拍」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-stm32-cross-porting-rtos；源 SDK/RTOS 基线 STM32CubeH7 v1.11.x，目标 SDK/RTOS 基线 STM32CubeG0 v1.6.x，源文档 ST RM0433 STM32H742/743/750 Reference Manual，目标文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-stm32-cross-porting-rtos）。
2. **源/目标能力口径总览**：STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 PA13/PA14（SWD） 与 xEventGroupCreate() 分别来自源/目标，逐项核实后再动手改写（本表 R06-002-stm32-cross-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32H7：PD12–PD15（TIM4_CH1–4）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；STM32G0：PD0/PD1（HSE）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-stm32-cross-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32H7：RCC_APB1LENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；STM32G0：RCC_APB1ENR；FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 和 SDK 头文件为准（本篇 R06-002-stm32-cross-porting-rtos）。
5. **API/命令/工具链迁移**：STM32H7：xSemaphoreCreateBinary() / osSemaphoreNew()；xEventGroupCreate()；命令 `echo verify`；STM32G0：xSemaphoreCreateBinary() / osSemaphoreNew()；xEventGroupCreate()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-stm32-cross-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32H7：STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32G0：STM32G0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-002-stm32-cross-porting-rtos 定位码；先按 评审与测试时重点看 PA13/PA14（SWD） 与 xEventGroupCreate() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-stm32-cross-porting-rtos）。
7. **五类主题跨平台迁移交叉比对**：除本域 RTOS 内核与并发（RTOS）外，迁移还要比对 中断优先级与响应（中断优先级）：STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；STM32G0 中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 0–31 支…；时钟树与定时源（时钟）：STM32H7 时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型…；STM32G0 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz，系统时钟 SYSCLK 经 …；看门狗与复位安全（看门狗）：STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32H7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-002-stm32-cross-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32H7：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32G0：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-stm32-cross-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32H7：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；STM32G0：Stop 唤醒后时钟未恢复导致 UART 乱码；IWDG 复位（喂狗超时）；HAL_GPIO_Init 参数非法返回 HAL_ERROR；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-002-stm32-cross-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32H7：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32G0：Tickless 在 M0/M0+ 上需采用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-002-stm32-cross-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32G0 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32H7 与 STM32G0 两侧版本、实测值与遗留差异（本篇 R06-002-stm32-cross-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-stm32-cross-porting-rtos；源侧 STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32G0 根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-stm32-cross-porting-rtos）。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32H7：PD12–PD15（TIM4_CH1–4） | STM32G0：PD0/PD1（HSE） | STM32H7 与 STM32G0 的差异：STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32G0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 控制器/寄存器 | STM32H7：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | STM32G0：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | STM32H7 与 STM32G0 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| API/命令 | STM32H7：xTaskNotifyGive() | STM32G0：xTaskNotifyGive() | STM32H7 与 STM32G0 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 错误/日志 | STM32H7：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | STM32G0：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | STM32H7 与 STM32G0 的差异：STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32G0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Tickless Idle 低功耗节拍）。 |
| 验证/回归 | STM32H7：STM32CubeMX -q project.ioc | STM32G0：STM32CubeMX -q project.ioc | STM32H7 与 STM32G0 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Tickless 在 M0/M0+ 上需使用 configUSE_TICKLESS_IDLE=1 与对应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；对照两侧寄存器/接口/命令后再在 STM32G0 侧跑最小验证（Tickless Idle 低功耗节拍）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32H7 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M7 480–550 MHz；128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） | STM32G0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M0+ 64 MHz；16–512 KB Flash，8–144 KB SRAM | 把 STM32H7 的任务/队列/信号量/定时器调用改写为 STM32G0 对应 API，核对栈单位、内核与内存模型（Tickless Idle 低功耗节拍） |
| 中断优先级 | STM32H7：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU | STM32G0：Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit） | 列出中断源表并按 STM32G0 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32H7：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G0：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G0 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32H7：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源 | STM32G0：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 核心域掉电 | 对照 STM32G0 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32H7：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | STM32G0：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32H7 静态配置迁移到 STM32G0 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
// STM32H7 · STM32H743ZIT6 · R06-002 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: Tickless Idle 低功耗节拍
#include "stm32h7xx_hal.h"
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

### STM32G0 侧片段

```c
// STM32G0 · STM32G030F6P6 · R06-002 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: Tickless Idle 低功耗节拍
#include "stm32g0xx_hal.h"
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

本篇面向 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「Tickless Idle 低功耗节拍」场景，先锁定焦点接口 PA13/PA14（SWD） 与 xEventGroupCreate()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-002-stm32-cross-porting-rtos）。 本页给出从 STM32H7 平台迁到 STM32G0 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-cross-porting-rtos）。

## 易错点与边界条件

- Stop 唤醒后时钟未恢复导致 UART 乱码（本篇 R06-002-stm32-cross-porting-rtos 观察项）。
- IWDG 复位（喂狗超时）（本表 R06-002-stm32-cross-porting-rtos 观察项）。
- HAL_GPIO_Init 参数非法返回 HAL_ERROR（本表 R06-002-stm32-cross-porting-rtos 观察项）。
- 复现边界：R06-002 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-stm32-cross-porting-rtos）。
- 版本边界：R06-002-stm32-cross-porting-rtos 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-cross-porting-rtos）。

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32G0 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA13/PA14（SWD） 与 xEventGroupCreate() 的目标接口差异（R06-002-stm32-cross-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB1LENR 改写为目标侧 RCC_APB1ENR，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-stm32-cross-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xSemaphoreCreateBinary() / osSemaphoreNew() 改写为目标侧 xSemaphoreCreateBinary() / osSemaphoreNew()，重写任务/队列/信号量/定时器/中断/看门狗与 Stop 唤醒后时钟未恢复导致 UART 乱码 的错误恢复（R06-002-stm32-cross-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-stm32-cross-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32G0 版本、实测数据与遗留差异（R06-002-stm32-cross-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「Tickless Idle 低功耗节拍」在 PA13/PA14（SWD） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并查验 `TIM1_CR1` 的读回值（R06-002-stm32-cross-porting-rtos）。
- 任务 B：以 xEventGroupCreate() 作交叉排查，对照 `TIM1_PSC` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-cross-porting-rtos）。
- 任务 C：构造「xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-cross-porting-rtos）。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-002｜本篇 R06-002-stm32-cross-porting-rtos｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: Tickless Idle 低功耗节拍 | 域: RTOS 内核与并发 | 焦点: PA13/PA14（SWD）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USART1 TX/RX 或板载 VCP（日志打印）；PA0（WKUP/EXTI0/TIM2_CH1/ADC） | RCC_APB1ENR / PD0/PD1（HSE） 的复用、电平、调试口与时钟约束 | R06-002-P934 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 3 ms；超时示例 2836 ms | TIM1_ARR / RCC_AHBENR；示例位域 0x5A，按 ST RM0433 STM32H742/743/750 Reference Manual 读回 | R06-002-R820 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1045 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T443 |
| 保护/恢复与错误项 | 错误示例：GPIO 复用 AF 编号错误导致 TIM3 通道无输出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E440 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32H7 ↔ STM32G0；保留日志/波形/寄存器读回与版本 | R06-002-C951 |

- 本页核对顺序：USART1 TX/RX 或板载 VCP（日志打印） → TIM1_ARR → GPIO 复用 AF 编号错误导致 TIM3 通道无输出 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-cross-porting-rtos）。
- 本页唯一编号：R06-002-stm32-cross-porting-rtos-1274；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PD0/PD1（HSE）（本页 R06-002-stm32-cross-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM1_ARR | vTaskDelay() / osDelay() | RCC 外设时钟未使能，寄存器写入无效 | `cmake --build build --target firmware` | R06-002-stm32-cross-porting-rtos-S1-9080 |
| 快照 2（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM1_CCMR1 | vTaskDelayUntil() | GPIO 复用 AF 编号错误导致 TIM3 通道无输出 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-cross-porting-rtos-S2-6717 |
| 快照 3（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | RCC_AHBENR | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后时钟未恢复导致 UART 乱码 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-002-stm32-cross-porting-rtos-S3-1679 |
| 快照 4（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | RCC_APB1ENR | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-002-stm32-cross-porting-rtos-S4-1665 |
| 快照 5（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateBinary() / osSemaphoreNew() | HAL_GPIO_Init 参数非法返回 HAL_ERROR | `arm-none-eabi-size build/firmware.elf` | R06-002-stm32-cross-porting-rtos-S5-7280 |
| 快照 6（RTOS 内核与并发） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `STM32CubeMX -q project.ioc` | R06-002-stm32-cross-porting-rtos-S6-3039 |
| 快照 7（RTOS 内核与并发） | PA13/PA14（SWD） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `arm-none-eabi-gcc --version` | R06-002-stm32-cross-porting-rtos-S7-9024 |
| 快照 8（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4/ADC） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-cross-porting-rtos-S8-4734 |
| 快照 9（RTOS 内核与并发） | PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | vTaskStartScheduler() / osKernelStart() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `cmake --build build --target firmware` | R06-002-stm32-cross-porting-rtos-S9-9694 |
| 快照 10（RTOS 内核与并发） | PB12–PB15（SPI2/TIM1 互补） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | uxTaskGetStackHighWaterMark() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-cross-porting-rtos-S10-0949 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-884 PRIO=7 STACK=2530 QUEUE=14 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V104 |
| V2 | `TASK=ctrl-846 PRIO=11 STACK=920 QUEUE=4 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V574 |
| V3 | `TASK=ctrl-350 PRIO=13 STACK=1300 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V028 |
| V4 | `TASK=ctrl-472 PRIO=13 STACK=1694 QUEUE=5 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V208 |
| V5 | `TASK=ctrl-612 PRIO=11 STACK=443 QUEUE=22 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V211 |
| V6 | `TASK=ctrl-670 PRIO=4 STACK=3480 QUEUE=26 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V003 |
| V7 | `TASK=ctrl-703 PRIO=1 STACK=4334 QUEUE=8 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V422 |
| V8 | `TASK=ctrl-480 PRIO=15 STACK=2514 QUEUE=19 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V756 |
| V9 | `TASK=ctrl-874 PRIO=7 STACK=2667 QUEUE=27 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V586 |
| V10 | `TASK=ctrl-586 PRIO=8 STACK=3327 QUEUE=6 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-002-V243 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-002-stm32-cross-porting-rtos）：适用 STM32H7 ↔ STM32G0，主题「Tickless Idle 低功耗节拍」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-cross-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-porting-002.md)
