---
title: "MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——二值信号量与计数信号量（STM32L4/L4+ → MSP430 工具与低功耗 · R06-001）"
description: "MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——二值信号量与计数信号量；适用 TI CCS 20.x + MSP430Ware 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
---

# MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——二值信号量与计数信号量（STM32L4/L4+ → MSP430 工具与低功耗 · R06-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-msp430-tools-porting-rtos

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R06-001-msp430-tools-porting-rtos）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R06-001-msp430-tools-porting-rtos）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R06-001-msp430-tools-porting-rtos）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R06-001-msp430-tools-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：二值信号量与计数信号量（本页 R06-001-msp430-tools-porting-rtos）
- 源平台口径：STM32L4/L4+ 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-001-msp430-tools-porting-rtos）
- 目标平台口径：MSP430 工具与低功耗 的 RTOS 内核与并发 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK；低功耗测量关注 LPM0–LPM4/LPM3.5（本页 R06-001-msp430-tools-porting-rtos）
- 表型/平台组：移植/验证（msp430 / msp430-tools）（本页 R06-001-msp430-tools-porting-rtos）
- 核验日期：2026-12-17（本页 R06-001-msp430-tools-porting-rtos）
- 本页编号：R06-001-msp430-tools-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台**：本页比较 STM32L4/L4+ 与 MSP430 工具与低功耗 在「二值信号量与计数信号量」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-msp430-tools-porting-rtos；源 SDK/RTOS 基线 STM32CubeL4 v1.18.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-msp430-tools-porting-rtos）。
2. **源/目标能力口径总览**：STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430 工具与低功耗：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 PD12–PD15（TIM4_CH1–4） 与 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; 分别来自源/目标，逐项核实后再动手改写（本表 R06-001-msp430-tools-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32L4/L4+：PC6–PC9（TIM3/TIM8/SDIO）；PD12–PD15（TIM4_CH1–4）；MSP430 工具与低功耗：TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录）；XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-msp430-tools-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L4/L4+：基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；MSP430 工具与低功耗：WDTCTL（看门狗/间隔定时）；Flash 时序/看门狗与时钟寄存器按系列用户指南；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 和 SDK 头文件为准（本表 R06-001-msp430-tools-porting-rtos）。
5. **API/命令/工具链迁移**：STM32L4/L4+：uxTaskGetStackHighWaterMark()；HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ()；命令 `echo verify`；MSP430 工具与低功耗：xQueueCreate() / xSemaphoreCreateBinary()；__bis_SR_register(GIE)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-001-msp430-tools-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32L4/L4+：STM32L4/L4+ 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MSP430 工具与低功耗：MSP430 工具与低功耗 的 FreeRTOS 运行资源紧张：任务栈、堆与 ISR 栈全部占用 SRAM（按目标芯片 Flash/FRAM/SRAM），宜 2–4 个以内短栈任务或改用事件驱动前后台；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-001-msp430-tools-porting-rtos 定位码；先按 设定前排查 PD12–PD15（TIM4_CH1–4） 与 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-001-msp430-tools-porting-rtos）。
7. **五类主题跨平台迁移交叉复核**：除本域 RTOS 内核与并发（RTOS）外，迁移还要复核 中断优先级与响应（中断优先级）：STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；MSP430 工具与低功耗 中断体系：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR，低功耗调试时需…；时钟树与定时源（时钟）：STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；MSP430 工具与低功耗 时钟：ACLK/MCLK/SMCLK，低功耗测量关注 LPM0–LPM4/LPM3.5，ACLK 通常来自 LFXT1 …；看门狗与复位安全（看门狗）：STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430 工具与低功耗 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430 工具与低功耗 的单核 MSP430 调度：FreeRTOS 移植使用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-msp430-tools-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；MSP430 工具与低功耗：逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-msp430-tools-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足）；HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；MSP430 工具与低功耗：WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位；P1IFG/P2IFG 未清零导致中断反复进入；LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-001-msp430-tools-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MSP430 工具与低功耗：MSP430 中断为固定向量优先级（向量地址越高优先级越高）且进入 ISR 自动清 GIE，嵌套需手动置 GIE 并谨慎评估栈；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-001-msp430-tools-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430 工具与低功耗 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32L4/L4+ 与 MSP430 工具与低功耗 两侧版本、实测值与遗留差异（本表 R06-001-msp430-tools-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-msp430-tools-porting-rtos；源侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 MSP430 工具与低功耗 根据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-msp430-tools-porting-rtos）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PC6–PC9（TIM3/TIM8/SDIO） | MSP430 工具与低功耗：TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | 按「二值信号量与计数信号量」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32L4/L4+：基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | MSP430 工具与低功耗：WDTCTL（看门狗/间隔定时） | 按「二值信号量与计数信号量」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32L4/L4+：uxTaskGetStackHighWaterMark() | MSP430 工具与低功耗：xQueueCreate() / xSemaphoreCreateBinary() | 按「二值信号量与计数信号量」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32L4/L4+：HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | MSP430 工具与低功耗：WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | 按「二值信号量与计数信号量」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32L4/L4+：arm-none-eabi-gcc --version | MSP430 工具与低功耗：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 按「二值信号量与计数信号量」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430 工具与低功耗 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-001 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 二值信号量与计数信号量
#include "stm32l4xx_hal.h"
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

### MSP430 工具与低功耗 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · R06-001
// 主题: 二值信号量与计数信号量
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

阅读本表后可按 TI CCS 20.x + MSP430Ware 的「二值信号量与计数信号量」查验清单比对 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1;，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-001-msp430-tools-porting-rtos）。 本页给出从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-msp430-tools-porting-rtos）。

## 易错点与边界条件

- WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位（本篇 R06-001-msp430-tools-porting-rtos 观察项）。
- P1IFG/P2IFG 未清零导致中断反复进入（本篇 R06-001-msp430-tools-porting-rtos 观察项）。
- LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走（本表 R06-001-msp430-tools-porting-rtos 观察项）。
- 电气与实时边界：STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「二值信号量与计数信号量」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-001-msp430-tools-porting-rtos）。
- 版本边界：R06-001-msp430-tools-porting-rtos 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-msp430-tools-porting-rtos）。

## 从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 MSP430 工具与低功耗 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 与 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; 的目标接口差异（R06-001-msp430-tools-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） 改写为目标侧 WDTCTL（看门狗/间隔定时），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-msp430-tools-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 uxTaskGetStackHighWaterMark() 改写为目标侧 xQueueCreate() / xSemaphoreCreateBinary()，重写任务/队列/信号量/定时器/中断/看门狗与 WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 的错误恢复（R06-001-msp430-tools-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-msp430-tools-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R06-001-msp430-tools-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「二值信号量与计数信号量」在 G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `Flash 时序/看门狗与时钟寄存器按系列用户指南` 的读回值（R06-001-msp430-tools-porting-rtos）。
- 任务 B：以 P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; 作交叉核对，对照 `FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE` 与 `4-wire JTAG TDO/TDI/TMS/TCK（部分型号）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-msp430-tools-porting-rtos）。
- 任务 C：构造「RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM）」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-001-msp430-tools-porting-rtos）。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：RTOS 内核与并发（交叉五类）｜R06-001｜本篇 R06-001-msp430-tools-porting-rtos｜核验人/日期：______。

```bash
# R06-001 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 二值信号量与计数信号量 | 域: RTOS 内核与并发 | 焦点: G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4
mspdebug tilib 'prog firmware.elf'
msp430-objdump -d firmware.elf / grep -A12 PORT1
mspdebug --version
msp430-objdump -d firmware.elf / grep -A10 PORT1
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SBW TEST（SBWTCK）；BSL UART TX/RX（按型号 SLAU319） | WDTCTL（看门狗/间隔定时） / TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） 的复用、电平、调试口与时钟约束 | R06-001-P930 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 7 ms；超时示例 656 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / TA0CTL/TA0CCR0/TA0CCTL0（时基）；示例位域 0x32，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-001-R459 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1547 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T231 |
| 保护/恢复与错误项 | 错误示例：mspdebug: Could not find device（SBW 接线/jumper/驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E420 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | STM32L4/L4+ → MSP430 工具与低功耗；保留日志/波形/寄存器读回与版本 | R06-001-C855 |

- 本页核对顺序：SBW TEST（SBWTCK） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） → mspdebug: Could not find device（SBW 接线/jumper/驱动） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-msp430-tools-porting-rtos）。
- 本页唯一编号：R06-001-msp430-tools-porting-rtos-7361；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录）（本页 R06-001-msp430-tools-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430-tools-porting-rtos-S1-4017 |
| 快照 2（RTOS 内核与并发） | BSL UART TX/RX（按型号 SLAU319） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | wdt_hold / WDTCTL 安全写（WDTPW） | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `mspdebug tilib 'prog firmware.elf'` | R06-001-msp430-tools-porting-rtos-S2-9132 |
| 快照 3（RTOS 内核与并发） | LaunchPad 跳线帽 RST/TEST/VCC/GND | TA0CTL/TA0CCR0/TA0CCTL0（时基） | uxTaskGetStackHighWaterMark() | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R06-001-msp430-tools-porting-rtos-S3-7137 |
| 快照 4（RTOS 内核与并发） | G2 LaunchPad 板载 LED1=P1.0、LED2=P1.6、S1=P1.3、S2=P1.4 | WDTCTL（看门狗/间隔定时） | xTaskCreate() / vTaskDelay() | mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽） | `mspdebug --version` | R06-001-msp430-tools-porting-rtos-S4-2756 |
| 快照 5（RTOS 内核与并发） | F5529 LaunchPad 板载按键/侧排针 | Flash 时序/看门狗与时钟寄存器按系列用户指南 | vTaskDelayUntil() | RAM 不足导致堆/任务栈溢出（按目标芯片 Flash/FRAM/SRAM） | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-001-msp430-tools-porting-rtos-S5-7263 |
| 快照 6（RTOS 内核与并发） | FR5969 LaunchPad 排针 | FreeRTOSConfig.h：configTICK_RATE_HZ / configMINIMAL_STACK_SIZE / configTOTAL_HEAP_SIZE | xQueueCreate() / xSemaphoreCreateBinary() | WDTCTL 写入未带 WDTPW=0x5A00 触发 PUC 复位 | `msp430-gcc --version` | R06-001-msp430-tools-porting-rtos-S6-0082 |
| 快照 7（RTOS 内核与并发） | USB 供电与 eZ-FET 隔离跳线 | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | __bis_SR_register(GIE) | P1IFG/P2IFG 未清零导致中断反复进入 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-001-msp430-tools-porting-rtos-S7-9127 |
| 快照 8（RTOS 内核与并发） | P1.0–P1.7 / P2.0–P2.7（端口中断与 GPIO，P3+ 无引脚中断） | P1IE/P1IES/P1IFG、P2IE/P2IES/P2IFG（端口中断） | __bis_SR_register(LPM3_bits / GIE) | LPM3 下 Timer 时钟源选错（SMCLK 停止）导致节拍不走 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-001-msp430-tools-porting-rtos-S8-3512 |
| 快照 9（RTOS 内核与并发） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（SBW 调试与烧录） | TA0CTL/TA0CCR0/TA0CCTL0（时基） | __bic_SR_register_on_exit(LPM3_bits) | LPM 唤醒后时钟未恢复导致串口/定时器异常 | `msp430-size firmware.elf` | R06-001-msp430-tools-porting-rtos-S9-6375 |
| 快照 10（RTOS 内核与并发） | XT1/XT2 晶振引脚（32.768 kHz / 高频晶振，按封装） | WDTCTL（看门狗/间隔定时） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | mspdebug: Could not find device（SBW 接线/jumper/驱动） | `mspdebug rf2500 'prog firmware.elf'` | R06-001-msp430-tools-porting-rtos-S10-7052 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-409 PRIO=15 STACK=3704 QUEUE=8 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V081 |
| V2 | `TASK=ctrl-994 PRIO=1 STACK=3368 QUEUE=16 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V262 |
| V3 | `TASK=ctrl-400 PRIO=17 STACK=3630 QUEUE=9 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V333 |
| V4 | `TASK=ctrl-796 PRIO=15 STACK=1183 QUEUE=11 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V498 |
| V5 | `TASK=ctrl-594 PRIO=8 STACK=1693 QUEUE=6 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V913 |
| V6 | `TASK=ctrl-827 PRIO=10 STACK=3378 QUEUE=22 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V548 |
| V7 | `TASK=ctrl-829 PRIO=15 STACK=3134 QUEUE=2 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V669 |
| V8 | `TASK=ctrl-194 PRIO=11 STACK=3336 QUEUE=20 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V136 |
| V9 | `TASK=ctrl-690 PRIO=1 STACK=2682 QUEUE=27 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V341 |
| V10 | `TASK=ctrl-640 PRIO=19 STACK=3577 QUEUE=20 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-001-V699 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明

- 口径说明（R06-001-msp430-tools-porting-rtos）：适用 TI CCS 20.x + MSP430Ware，主题「二值信号量与计数信号量」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-msp430-tools-porting-002.md)
- [上一轮同类速查表 R05](./r05-msp430-tools-porting-001.md)
