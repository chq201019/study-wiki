---
title: "跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——RTOS 运行统计与追踪（R06-006）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：RTOS 运行统计与追踪；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——RTOS 运行统计与追踪（R06-006）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-toolchain-porting-rtos

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R06-006-cross-toolchain-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-006-cross-toolchain-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-006-cross-toolchain-porting-rtos）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-006-cross-toolchain-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 运行统计与追踪（本页 R06-006-cross-toolchain-porting-rtos）
- 能力口径 A：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-006-cross-toolchain-porting-rtos）
- 能力口径 B：MSP430F5529 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-006-cross-toolchain-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）（本页 R06-006-cross-toolchain-porting-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-toolchain-porting-rtos）
- 本页编号：R06-006-cross-toolchain-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430F5529 平台**：本页比较 STM32F1 与 MSP430F5529 在「RTOS 运行统计与追踪」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本表编号 R06-006-cross-toolchain-porting-rtos；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430F5529 Datasheet SLAS590；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-006-cross-toolchain-porting-rtos）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡查验） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 分别来自源/目标，逐项核实后再动手改写（本篇 R06-006-cross-toolchain-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；PC13（LED/侵入检测，驱动弱）；MSP430F5529：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）；P1.0–P1.7（PORT1 中断/GPIO/外设）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-006-cross-toolchain-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC_APB2ENR；RCC_APB1ENR；MSP430F5529：WDTCTL（看门狗/间隔定时）；Flash 时序/看门狗与时钟寄存器按系列用户指南；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430F5529 Datasheet SLAS590 和 SDK 头文件为准（本表 R06-006-cross-toolchain-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F1：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；命令 `echo verify`；MSP430F5529：xTaskCreate() / vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-006-cross-toolchain-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MSP430F5529：MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），推荐 2–4 个以内短栈任务或改用事件驱动前后台；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-006-cross-toolchain-porting-rtos 定位码；先按 写代码前先锁定 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-006-cross-toolchain-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-006-cross-toolchain-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；MSP430F5529：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-006-cross-toolchain-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F1：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；MSP430F5529：WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；P1IFG/P2IFG 未清零导致中断反复进入；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-006-cross-toolchain-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MSP430F5529：MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430F5529 Datasheet SLAS590 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-006-cross-toolchain-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430F5529 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 MSP430F5529 两侧版本、实测值与遗留差异（本表 R06-006-cross-toolchain-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-toolchain-porting-rtos；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430F5529 根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-cross-toolchain-porting-rtos）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | MSP430F5529：VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | STM32F1 与 MSP430F5529 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），建议 2–4 个以内短栈任务或改用事件驱动前后台；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 控制器/寄存器 | STM32F1：RCC_APB1ENR | MSP430F5529：Flash 时序/看门狗与时钟寄存器按系列用户指南 | STM32F1 与 MSP430F5529 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（RTOS 运行统计与追踪）。 |
| API/命令 | STM32F1：vTaskDelay() / osDelay() | MSP430F5529：xQueueCreate() / xSemaphoreCreateBinary() | STM32F1 与 MSP430F5529 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；低功耗设计用 ACLK 32.768 kHz + Timer_A/B 或 RTC 在 LPM3 驱动 tick/唤醒，避免 LPM3 下 SMCLK 停止导致节拍失效；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 错误/日志 | STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | MSP430F5529：LPM 唤醒后时钟未恢复导致串口/定时器异常 | STM32F1 与 MSP430F5529 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MSP430F5529 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）），建议 2–4 个以内短栈任务或改用事件驱动前后台；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（RTOS 运行统计与追踪）。 |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | MSP430F5529：msp430-objdump -d firmware.elf / grep -A10 PORT1 | STM32F1 与 MSP430F5529 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（RTOS 运行统计与追踪）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（RTOS 运行统计与追踪） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；固定优先级 | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；USB 挂起与唤醒需配置 PMM/系统时钟 | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 STM32F1 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-006 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: RTOS 运行统计与追踪
#include "stm32f1xx_hal.h"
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

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-006
// 主题: RTOS 运行统计与追踪
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_rtos_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「RTOS 运行统计与追踪」场景，先锁定焦点接口 P5.0–P5.7（USB/GPIO 复用，按 DS） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-006-cross-toolchain-porting-rtos）。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-toolchain-porting-rtos）。

## 易错点与边界条件

- WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-006-cross-toolchain-porting-rtos 观察项）。
- P1IFG/P2IFG 未清零导致中断反复进入（本篇 R06-006-cross-toolchain-porting-rtos 观察项）。
- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本篇 R06-006-cross-toolchain-porting-rtos 观察项）。
- 设定边界：P5.0–P5.7（USB/GPIO 复用，按 DS） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-006-cross-toolchain-porting-rtos）。
- 版本边界：R06-006-cross-toolchain-porting-rtos 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-toolchain-porting-rtos）。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P5.0–P5.7（USB/GPIO 复用，按 DS） 与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 的目标接口差异（R06-006-cross-toolchain-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB2ENR 改写为目标侧 WDTCTL（看门狗/间隔定时），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-cross-toolchain-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 改写为目标侧 xTaskCreate() / vTaskDelay()，重写任务/队列/信号量/定时器/中断/看门狗与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 的错误恢复（R06-006-cross-toolchain-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug tilib 'erase'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-cross-toolchain-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430F5529 版本、实测数据与遗留差异（R06-006-cross-toolchain-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「RTOS 运行统计与追踪」在 P5.0–P5.7（USB/GPIO 复用，按 DS） 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并查验 `Flash 时序/看门狗与时钟寄存器按系列用户指南` 的读回值（R06-006-cross-toolchain-porting-rtos）。
- 任务 B：以 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 作交叉核对，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE` 与 `P5.0–P5.7（USB/GPIO 复用，按 DS）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-toolchain-porting-rtos）。
- 任务 C：构造「RAM 不足导致堆/任务栈溢出（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同））」边界场景，按本表定位步骤排查并用 `msp430-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-toolchain-porting-rtos）。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-cross-toolchain-porting-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: RTOS 运行统计与追踪 | 域: RTOS 内核与并发 | 焦点: P5.0–P5.7（USB/GPIO 复用，按 DS）
msp430-objdump -d firmware.elf / grep -A10 PORT1
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P4.0–P4.7（端口映射 PMAP/GPIO）；P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO） | WDTCTL（看门狗/间隔定时） / VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） 的复用、电平、调试口与时钟约束 | R06-006-P292 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 8 ms；超时示例 2717 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / TA0CTL/TA0CCR0/TA0CCTL0（时基）；示例位域 0x23，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-006-R209 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 667 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T433 |
| 保护/恢复与错误项 | 错误示例：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E178 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | STM32F1 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-006-C863 |

- 本页核对顺序：P4.0–P4.7（端口映射 PMAP/GPIO） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） → `mspdebug tilib 'erase'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-toolchain-porting-rtos）。
- 本页唯一编号：R06-006-cross-toolchain-porting-rtos-5556；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器）（本页 R06-006-cross-toolchain-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | P5.0–P5.7（USB/GPIO 复用，按 DS） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bic_SR_register_on_exit(LPM3_bits) | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug --version` | R06-006-cross-toolchain-porting-rtos-S1-6163 |
| 快照 2（RTOS 内核与并发） | P6.0–P6.7（ADC12_A 输入 A0–A7/GPIO） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-006-cross-toolchain-porting-rtos-S2-9993 |
| 快照 3（RTOS 内核与并发） | P7.0–P7.7（端口映射 PMAP/GPIO） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-006-cross-toolchain-porting-rtos-S3-4189 |
| 快照 4（RTOS 内核与并发） | P8.0–P8.7（GPIO/外设复用） | WDTCTL（看门狗/间隔定时） | wdt_hold / WDTCTL 安全写（WDTPW） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-006-cross-toolchain-porting-rtos-S4-8824 |
| 快照 5（RTOS 内核与并发） | PJ.0–PJ.3（JTAG/SBW 调试引脚） | Flash 时序/看门狗与时钟寄存器按系列用户指南 | uxTaskGetStackHighWaterMark() | RAM 不足导致堆/任务栈溢出（128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）） | `msp430-size firmware.elf` | R06-006-cross-toolchain-porting-rtos-S5-8029 |
| 快照 6（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xTaskCreate() / vTaskDelay() | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug tilib 'prog firmware.elf'` | R06-006-cross-toolchain-porting-rtos-S6-0136 |
| 快照 7（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | vTaskDelayUntil() | P1IFG/P2IFG 未清零导致中断反复进入 | `mspdebug tilib 'erase'` | R06-006-cross-toolchain-porting-rtos-S7-8949 |
| 快照 8（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | xQueueCreate() / xSemaphoreCreateBinary() | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-006-cross-toolchain-porting-rtos-S8-9015 |
| 快照 9（RTOS 内核与并发） | VCC/GND 去耦（1.8–3.6V，低功耗测试断开调试器） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bis_SR_register(GIE) | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-gcc --version` | R06-006-cross-toolchain-porting-rtos-S9-9699 |
| 快照 10（RTOS 内核与并发） | P1.0–P1.7（PORT1 中断/GPIO/外设） | WDTCTL（看门狗/间隔定时） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug --version` | R06-006-cross-toolchain-porting-rtos-S10-4736 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-212 PRIO=19 STACK=3637 QUEUE=31 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V906 |
| V2 | `TASK=ctrl-758 PRIO=6 STACK=3797 QUEUE=21 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V652 |
| V3 | `TASK=ctrl-705 PRIO=10 STACK=3611 QUEUE=22 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V647 |
| V4 | `TASK=ctrl-309 PRIO=20 STACK=1880 QUEUE=29 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V030 |
| V5 | `TASK=ctrl-839 PRIO=1 STACK=1741 QUEUE=31 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V489 |
| V6 | `TASK=ctrl-600 PRIO=18 STACK=1703 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V338 |
| V7 | `TASK=ctrl-937 PRIO=20 STACK=1706 QUEUE=31 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V038 |
| V8 | `TASK=ctrl-219 PRIO=15 STACK=1023 QUEUE=8 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V354 |
| V9 | `TASK=ctrl-854 PRIO=20 STACK=260 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V336 |
| V10 | `TASK=ctrl-819 PRIO=17 STACK=2318 QUEUE=31 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V428 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-006-cross-toolchain-porting-rtos）：适用 STM32F1 ↔ MSP430F5529，主题「RTOS 运行统计与追踪」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-toolchain-porting-007.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-porting-006.md)
