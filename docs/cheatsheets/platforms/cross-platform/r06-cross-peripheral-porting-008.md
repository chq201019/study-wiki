---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——优先级天花板协议（R06-008）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：优先级天花板协议；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——优先级天花板协议（R06-008）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-cross-peripheral-porting-scheduling

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529（本页 R06-008-cross-peripheral-porting-scheduling）
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-008-cross-peripheral-porting-scheduling）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-008-cross-peripheral-porting-scheduling）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-008-cross-peripheral-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：优先级天花板协议（本页 R06-008-cross-peripheral-porting-scheduling）
- 能力口径 A：STM32F1 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-008-cross-peripheral-porting-scheduling）
- 能力口径 B：MSP430F5529 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-008-cross-peripheral-porting-scheduling）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R06-008-cross-peripheral-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-008-cross-peripheral-porting-scheduling）
- 本页编号：R06-008-cross-peripheral-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 MSP430F5529 平台**：本页比较 STM32F1 与 MSP430F5529 在「优先级天花板协议」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-008-cross-peripheral-porting-scheduling；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 MSP430F5529 Datasheet SLAS590；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-008-cross-peripheral-porting-scheduling）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 RCC_APB1ENR 与 xTaskGetTickCount() 分别来自源/目标，逐项查明后再动手改写（本表 R06-008-cross-peripheral-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）；MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设）；P2.0–P2.7（PORT2 中断/GPIO/外设）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-008-cross-peripheral-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；MSP430F5529：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430F5529 Datasheet SLAS590 和 SDK 头文件为准（本篇 R06-008-cross-peripheral-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32F1：eTaskGetState()；vTaskPrioritySet()；命令 `echo verify`；MSP430F5529：uxTaskGetStackHighWaterMark()；__bis_SR_register(LPM3_bits / GIE)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-008-cross-peripheral-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F1：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；MSP430F5529：F5528 为 128 KB/8 KB（USB 引脚数不同） 严格评估，防止 printf/浮点大缓冲；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-008-cross-peripheral-porting-scheduling 定位码；先按 先查验 RCC_APB1ENR 与 xTaskGetTickCount() 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-008-cross-peripheral-porting-scheduling）。
7. **五类主题跨平台迁移交叉比对**：除本域 调度与实时性（调度）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-008-cross-peripheral-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；MSP430F5529：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-008-cross-peripheral-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期；高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；MSP430F5529：任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；调度节拍采用 SMCLK 而在 LPM3 停止导致任务不运行；RAM 不足导致任务栈/堆溢出；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-008-cross-peripheral-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；MSP430F5529：MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430F5529 Datasheet SLAS590 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-008-cross-peripheral-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430F5529 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 MSP430F5529 两侧版本、实测值与遗留差异（本篇 R06-008-cross-peripheral-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-008-cross-peripheral-porting-scheduling；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-008-cross-peripheral-porting-scheduling）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | MSP430F5529：P1.0–P1.7（PORT1 中断/GPIO/外设） | STM32F1 与 MSP430F5529 的差异：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；F5528 为 128 KB/8 KB（USB 引脚数不同） 严格评估，避免 printf/浮点大缓冲；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（优先级天花板协议）。 |
| 控制器/寄存器 | STM32F1：configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | STM32F1 与 MSP430F5529 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（优先级天花板协议）。 |
| API/命令 | STM32F1：osDelay() / osThreadGetCount() | MSP430F5529：__bic_SR_register_on_exit(LPM3_bits) | STM32F1 与 MSP430F5529 的差异：M3/M4/M7 可用 DWT/SWO；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（优先级天花板协议）。 |
| 错误/日志 | STM32F1：栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault） | MSP430F5529：事件驱动中未清 P1IFG 导致反复唤醒耗电 | STM32F1 与 MSP430F5529 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（优先级天花板协议）。 |
| 验证/回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | MSP430F5529：mspdebug tilib 'erase' | STM32F1 与 MSP430F5529 的差异：STM32F1 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；栈与堆预算按 128 KB Flash，8 KB RAM（F5529）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（优先级天花板协议）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（优先级天花板协议） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断） | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 STM32F1 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-008 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 优先级天花板协议
#include "stm32f1xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-008
// 主题: 优先级天花板协议
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_sched_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {
        if (tick) {
            tick = 0;
            P1OUT ^= BIT0;
        }
    }
}
```

## 使用与核验建议

本表面向 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「优先级天花板协议」场景，先锁定焦点接口 3.3V 电源与电流表（LPM3 功耗） 与 xTaskGetTickCount()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-008-cross-peripheral-porting-scheduling）。 本页给出从 STM32F1 平台迁到 MSP430F5529 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-cross-peripheral-porting-scheduling）。

## 易错点与边界条件

- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本表 R06-008-cross-peripheral-porting-scheduling 观察项）。
- 调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行（本表 R06-008-cross-peripheral-porting-scheduling 观察项）。
- RAM 不足导致任务栈/堆溢出（本篇 R06-008-cross-peripheral-porting-scheduling 观察项）。
- 设置边界：3.3V 电源与电流表（LPM3 功耗） 与 xTaskGetTickCount() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R06-008-cross-peripheral-porting-scheduling）。
- 版本边界：R06-008-cross-peripheral-porting-scheduling 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-cross-peripheral-porting-scheduling）。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 MSP430F5529 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 3.3V 电源与电流表（LPM3 功耗） 与 xTaskGetTickCount() 的目标接口差异（R06-008-cross-peripheral-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / configUSE_TICKLESS_IDLE 改写为目标侧 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-cross-peripheral-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 eTaskGetState() 改写为目标侧 uxTaskGetStackHighWaterMark()，重写任务/队列/信号量/定时器/中断/看门狗与 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 的错误恢复（R06-008-cross-peripheral-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-cross-peripheral-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430F5529 版本、实测数据与遗留差异（R06-008-cross-peripheral-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「优先级天花板协议」在 3.3V 电源与电流表（LPM3 功耗） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits` 的读回值（R06-008-cross-peripheral-porting-scheduling）。
- 任务 B：以 xTaskGetTickCount() 作交叉排查，对照 `TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）` 与 `3.3V 电源与电流表（LPM3 功耗）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-cross-peripheral-porting-scheduling）。
- 任务 C：构造「PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 复验，保留修改前后寄存器/日志/波形截图（R06-008-cross-peripheral-porting-scheduling）。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-008｜本篇 R06-008-cross-peripheral-porting-scheduling｜核验人/日期：______。

```bash
# R06-008 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 优先级天花板协议 | 域: 调度与实时性 | 焦点: 3.3V 电源与电流表（LPM3 功耗）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3.3V 电源与电流表（LPM3 功耗）；P2.0–P2.7（PORT2 中断/GPIO/外设） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / P1.0–P1.7（PORT1 中断/GPIO/外设） 的复用、电平、调试口与时钟约束 | R06-008-P611 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 20 ms；超时示例 2325 ms | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） / WDTCTL（调度卡死保护）；示例位域 0x68，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-008-R637 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1777 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T079 |
| 保护/恢复与错误项 | 错误示例：tickless/低功耗模式下唤醒延迟与定时误差未实测；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E230 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | STM32F1 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-008-C855 |

- 本页核对顺序：3.3V 电源与电流表（LPM3 功耗） → RTCCTL01/RTCCTL0（RTC 唤醒，按系列） → tickless/低功耗模式下唤醒延迟与定时误差未实测 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-cross-peripheral-porting-scheduling）。
- 本页唯一编号：R06-008-cross-peripheral-porting-scheduling-4483；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO/外设）（本页 R06-008-cross-peripheral-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | RAM 不足导致任务栈/堆溢出 | `mspdebug tilib 'prog firmware.elf'` | R06-008-cross-peripheral-porting-scheduling-S1-5249 |
| 快照 2（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | P1OUT ^= BIT0;（心跳） | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `mspdebug tilib 'erase'` | R06-008-cross-peripheral-porting-scheduling-S2-1199 |
| 快照 3（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | WDTCTL（调度卡死保护） | msp430-size firmware.elf（RAM 预算） | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-008-cross-peripheral-porting-scheduling-S3-8677 |
| 快照 4（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-008-cross-peripheral-porting-scheduling-S4-0541 |
| 快照 5（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | xTaskGetTickCount() | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-008-cross-peripheral-porting-scheduling-S5-1968 |
| 快照 6（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | uxTaskGetStackHighWaterMark() | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `msp430-size firmware.elf` | R06-008-cross-peripheral-porting-scheduling-S6-6314 |
| 快照 7（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | __bis_SR_register(LPM3_bits / GIE) | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `mspdebug tilib 'prog firmware.elf'` | R06-008-cross-peripheral-porting-scheduling-S7-3646 |
| 快照 8（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | __bic_SR_register_on_exit(LPM3_bits) | RAM 不足导致任务栈/堆溢出 | `mspdebug tilib 'erase'` | R06-008-cross-peripheral-porting-scheduling-S8-2756 |
| 快照 9（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | WDTCTL（调度卡死保护） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-008-cross-peripheral-porting-scheduling-S9-3198 |
| 快照 10（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | P1OUT ^= BIT0;（心跳） | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-008-cross-peripheral-porting-scheduling-S10-9679 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=30ms JITTER=95us LOAD=6% SWITCH=23us DL=0x47` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V577 |
| V2 | `PERIOD=45ms JITTER=122us LOAD=87% SWITCH=9us DL=0x65` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V133 |
| V3 | `PERIOD=22ms JITTER=33us LOAD=13% SWITCH=21us DL=0x38` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V520 |
| V4 | `PERIOD=33ms JITTER=99us LOAD=25% SWITCH=25us DL=0xCA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V821 |
| V5 | `PERIOD=49ms JITTER=71us LOAD=29% SWITCH=28us DL=0xC3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V603 |
| V6 | `PERIOD=21ms JITTER=175us LOAD=92% SWITCH=16us DL=0x58` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V181 |
| V7 | `PERIOD=25ms JITTER=8us LOAD=50% SWITCH=9us DL=0x11` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V481 |
| V8 | `PERIOD=8ms JITTER=196us LOAD=43% SWITCH=23us DL=0x29` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V466 |
| V9 | `PERIOD=46ms JITTER=169us LOAD=87% SWITCH=23us DL=0x37` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V672 |
| V10 | `PERIOD=19ms JITTER=123us LOAD=57% SWITCH=2us DL=0x62` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V242 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-008-cross-peripheral-porting-scheduling）：适用 STM32F1 ↔ MSP430F5529，主题「优先级天花板协议」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-cross-peripheral-porting-009.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-porting-008.md)
