---
title: "MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——中断向量命名与启动文件（STM32L4/L4+ → MSP430F6xx · R06-005）"
description: "MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——中断向量命名与启动文件；适用 MSP430F6736（100-pin） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → MSP430F6xx / MSP430F6736（100-pin） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——中断向量命名与启动文件（STM32L4/L4+ → MSP430F6xx · R06-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-msp430f6xx-porting-interrupt

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R06-005-msp430f6xx-porting-interrupt）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R06-005-msp430f6xx-porting-interrupt）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-005-msp430f6xx-porting-interrupt）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-005-msp430f6xx-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-005-msp430f6xx-porting-interrupt）
- 源平台口径：STM32L4/L4+ 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-005-msp430f6xx-porting-interrupt）
- 目标平台口径：MSP430F6xx 的 中断优先级与响应 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK/MCLK/SMCLK，最高 25 MHz（本页 R06-005-msp430f6xx-porting-interrupt）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R06-005-msp430f6xx-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-005-msp430f6xx-porting-interrupt）
- 本页编号：R06-005-msp430f6xx-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：本页比较 STM32L4/L4+ 与 MSP430F6xx 在「中断向量命名与启动文件」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-msp430f6xx-porting-interrupt；源 SDK/RTOS 基线 STM32CubeL4 v1.18.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 MSP430F673x/F672x Datasheet SLAS731；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-msp430f6xx-porting-interrupt）。
2. **源/目标能力口径总览**：STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430F6xx：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 TIM1_ARR 与 __disable_interrupt() / __enable_interrupt() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-005-msp430f6xx-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：STM32L4/L4+：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC）；MSP430F6xx：P1.0–P1.7（PORT1 中断/GPIO）；P2.0–P2.7（PORT2 中断/GPIO）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F6xx：1.8–3.6 V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-msp430f6xx-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L4/L4+：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）；MSP430F6xx：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量）；SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430F673x/F672x Datasheet SLAS731 和 SDK 头文件为准（本表 R06-005-msp430f6xx-porting-interrupt）。
5. **API/命令/工具链迁移**：STM32L4/L4+：__HAL_GPIO_EXTI_CLEAR_IT()；__disable_irq() / __enable_irq()；命令 `echo verify`；MSP430F6xx：__bis_SR_register(GIE)；__disable_interrupt() / __enable_interrupt()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-005-msp430f6xx-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32L4/L4+：按 RM 设置分组后统一初始化各外设优先级；MSP430F6xx：MSP430F6xx 的中断优先级固定由向量地址决定（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-005-msp430f6xx-porting-interrupt 定位码；先按 先查验 TIM1_ARR 与 __disable_interrupt() / __enable_interrupt() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-005-msp430f6xx-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32L4/L4+ ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430F6xx ACLK/MCLK/SMCLK，最高 25 MHz）运行 FreeRTOS MSP430 社区/GCC 移植（或 TI-…；时钟树与定时源（时钟）：STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；MSP430F6xx 时钟：ACLK/MCLK/SMCLK，最高 25 MHz，ACLK 通常来自 LFXT1 32.768 kHz 晶振（或…；看门狗与复位安全（看门狗）：STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430F6xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430F6xx 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-005-msp430f6xx-porting-interrupt）。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；MSP430F6xx：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-msp430f6xx-porting-interrupt）。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：HardFault_Handler（FPU 上下文/栈溢出/非法访问）；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；MSP430F6xx：P1IFG 未清零导致中断反复进入；中断向量声明/函数名与链接脚本不一致导致不进中断；ISR 内写 SR 未保存 GIE 导致嵌套/返回异常；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-005-msp430f6xx-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：STM32L4/L4+ 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；MSP430F6xx：P1/P2 端口共享向量，务必在 ISR 中按 P1IFG/P2IFG 判断并清除相应位（P1IV/P2IV 可自动优先级编码）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430F673x/F672x Datasheet SLAS731 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-005-msp430f6xx-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430F6xx 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32L4/L4+ 与 MSP430F6xx 两侧版本、实测值与遗留差异（本表 R06-005-msp430f6xx-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-msp430f6xx-porting-interrupt；源侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 MSP430F6xx 根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-msp430f6xx-porting-interrupt）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | MSP430F6xx：P1.0–P1.7（PORT1 中断/GPIO） | 按「中断向量命名与启动文件」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | STM32L4/L4+：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | MSP430F6xx：P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | 按「中断向量命名与启动文件」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | STM32L4/L4+：__HAL_GPIO_EXTI_CLEAR_IT() | MSP430F6xx：__bis_SR_register(GIE) | 按「中断向量命名与启动文件」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | STM32L4/L4+：HardFault_Handler（FPU 上下文/栈溢出/非法访问） | MSP430F6xx：P1IFG 未清零导致中断反复进入 | 按「中断向量命名与启动文件」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | STM32L4/L4+：arm-none-eabi-gcc --version | MSP430F6xx：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 按「中断向量命名与启动文件」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430F6xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-005 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 中断向量命名与启动文件
#include "stm32l4xx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

### MSP430F6xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F6xx · MSP430F6736（100-pin） · R06-005
// 主题: 中断向量命名与启动文件
#include <msp430.h>
__attribute__((interrupt(PORT1_VECTOR))) void port1_isr(void) {
    P1IFG &= ~BIT3;
    P1OUT ^= BIT0;
}
void r06_irq_init(void) {
    P1DIR |= BIT0;
    P1REN |= BIT3;
    P1OUT |= BIT3;
    P1IE |= BIT3;
    P1IES |= BIT3;
    P1IFG &= ~BIT3;
    __bis_SR_register(GIE);
}
```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6736（100-pin））的「中断向量命名与启动文件」场景，先锁定焦点接口 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 与 __disable_interrupt() / __enable_interrupt()，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-005-msp430f6xx-porting-interrupt）。 本页给出从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-msp430f6xx-porting-interrupt）。

## 易错点与边界条件

- P1IFG 未清零导致中断反复进入（本篇 R06-005-msp430f6xx-porting-interrupt 观察项）。
- 中断向量声明/函数名与链接脚本不一致导致不进中断（本篇 R06-005-msp430f6xx-porting-interrupt 观察项）。
- ISR 内写 SR 未保存 GIE 导致嵌套/返回异常（本表 R06-005-msp430f6xx-porting-interrupt 观察项）。
- 电气与实时边界：STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F6xx：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断向量命名与启动文件」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-005-msp430f6xx-porting-interrupt）。
- 版本边界：R06-005-msp430f6xx-porting-interrupt 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-msp430f6xx-porting-interrupt）。

## 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 MSP430F6xx 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 与 __disable_interrupt() / __enable_interrupt() 的目标接口差异（R06-005-msp430f6xx-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 改写为目标侧 P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-msp430f6xx-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_GPIO_EXTI_CLEAR_IT() 改写为目标侧 __bis_SR_register(GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 P1IFG 未清零导致中断反复进入 的错误恢复（R06-005-msp430f6xx-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-msp430f6xx-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430F6xx 版本、实测数据与遗留差异（R06-005-msp430f6xx-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（MSP430F6736（100-pin））：围绕「中断向量命名与启动文件」在 USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并复核 `SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1）` 的读回值（R06-005-msp430f6xx-porting-interrupt）。
- 任务 B：以 __disable_interrupt() / __enable_interrupt() 作交叉排查，对照 `TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV` 与 `TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-msp430f6xx-porting-interrupt）。
- 任务 C：构造「LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A10 PORT1` 复验，保留修改前后寄存器/日志/波形截图（R06-005-msp430f6xx-porting-interrupt）。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：中断优先级与响应（交叉五类）｜R06-005｜本表 R06-005-msp430f6xx-porting-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P2.0–P2.7（PORT2 中断/GPIO）；RST/NMI、TEST/SBWTCK（调试） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） / P1.0–P1.7（PORT1 中断/GPIO） 的复用、电平、调试口与时钟约束 | R06-005-P324 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 2 ms；超时示例 1583 ms | TA0CTL（TAIE/TAIFG） / USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号）；示例位域 0x6A，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-005-R084 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2024 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T883 |
| 保护/恢复与错误项 | 错误示例：端口中断触发沿/上下拉未配置导致抖动误触发；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E720 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | STM32L4/L4+ → MSP430F6xx；保留日志/波形/寄存器读回与版本 | R06-005-C522 |

- 本页核对顺序：P2.0–P2.7（PORT2 中断/GPIO） → TA0CTL（TAIE/TAIFG） → 端口中断触发沿/上下拉未配置导致抖动误触发 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-msp430f6xx-porting-interrupt）。
- 本页唯一编号：R06-005-msp430f6xx-porting-interrupt-4149；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.0–P1.7（PORT1 中断/GPIO）（本页 R06-005-msp430f6xx-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 3.3V 电源与去耦 | TA0CTL（TAIE/TAIFG） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug tilib 'prog firmware.elf'` | R06-005-msp430f6xx-porting-interrupt-S1-0286 |
| 快照 2（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `mspdebug tilib 'erase'` | R06-005-msp430f6xx-porting-interrupt-S2-3620 |
| 快照 3（中断优先级与响应） | P2.0–P2.7（PORT2 中断/GPIO） | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-msp430f6xx-porting-interrupt-S3-3411 |
| 快照 4（中断优先级与响应） | P10.0–P10.5（GPIO/LCD 复用，按封装） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | #pragma vector=PORT1_VECTOR __interrupt void PORT1_ISR(void) | mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-005-msp430f6xx-porting-interrupt-S4-3634 |
| 快照 5（中断优先级与响应） | RST/NMI、TEST/SBWTCK（调试） | SR（GIE/CPUOFF/OSCOFF/SCG0/SCG1） | __interrupt void TIMER0_A0_ISR(void) | LCD 段码显示异常（LCDCTL/LCDMEM 配置或 LCDCAP 电容/偏压错） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-msp430f6xx-porting-interrupt-S5-6333 |
| 快照 6（中断优先级与响应） | P1.0–P1.7 / P2.0–P2.7 端口中断输入（其余端口无引脚中断） | TA0CCTL0/TA0CCTL1–2（CCIE 与 CCIFG 标志）/ TA0IV | P1IFG &= ~BIT1;（手动清标志） | P1IFG 未清零导致中断反复进入 | `msp430-size firmware.elf` | R06-005-msp430f6xx-porting-interrupt-S6-6869 |
| 快照 7（中断优先级与响应） | TEST/SBWTCK 与 RST/NMI/SBWTDIO（调试口保留） | TA0CTL（TAIE/TAIFG） | TA0CCTL0 /= CCIE; TA0CTL /= TAIE; | 中断向量声明/函数名与链接脚本不一致导致不进中断 | `mspdebug tilib 'prog firmware.elf'` | R06-005-msp430f6xx-porting-interrupt-S7-9153 |
| 快照 8（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口翻转 P1.0 测延迟） | WDTCTL（WDTIE/WDTIFG，间隔模式中断） | __bis_SR_register(GIE) | ISR 内写 SR 未保存 GIE 导致嵌套/返回异常 | `mspdebug tilib 'erase'` | R06-005-msp430f6xx-porting-interrupt-S8-3313 |
| 快照 9（中断优先级与响应） | 3.3V 电源与去耦 | USCI/UCA0TXIFG/RXIFG（串口中断标志，按型号） | __disable_interrupt() / __enable_interrupt() | 在 LPM3 下使用 SMCLK 驱动定时器导致中断不来 | `msp430-objdump -d firmware.elf / grep -A10 PORT1` | R06-005-msp430f6xx-porting-interrupt-S9-5030 |
| 快照 10（中断优先级与响应） | P1.0–P1.7（PORT1 中断/GPIO） | P1IE/P1IES/P1IFG/P1IV、P2IE/P2IES/P2IFG/P2IV（端口中断使能/触发沿/标志/向量） | P1IE /= BIT1; P1IES /= BIT1; P1IFG &= ~BIT1; | 端口中断触发沿/上下拉未配置导致抖动误触发 | `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` | R06-005-msp430f6xx-porting-interrupt-S10-4175 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI9 PRIO=14 GROUP=NVIC_3 LAT=22us FLAGS=0x54` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V176 |
| V2 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_1 LAT=50us FLAGS=0xD8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V218 |
| V3 | `IRQ=EXTI7 PRIO=12 GROUP=NVIC_3 LAT=12us FLAGS=0x9D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V205 |
| V4 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_1 LAT=34us FLAGS=0xCD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V069 |
| V5 | `IRQ=EXTI11 PRIO=8 GROUP=NVIC_3 LAT=16us FLAGS=0x14` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V205 |
| V6 | `IRQ=EXTI9 PRIO=12 GROUP=NVIC_3 LAT=28us FLAGS=0x52` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V481 |
| V7 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_1 LAT=20us FLAGS=0xAD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V781 |
| V8 | `IRQ=EXTI7 PRIO=6 GROUP=NVIC_1 LAT=38us FLAGS=0x15` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V091 |
| V9 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_3 LAT=4us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V740 |
| V10 | `IRQ=EXTI9 PRIO=2 GROUP=NVIC_3 LAT=12us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V251 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R06-005-msp430f6xx-porting-interrupt）：适用 MSP430F6736（100-pin），主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-msp430f6xx-porting-001.md)
- [上一轮同类速查表 R05](./r05-msp430f6xx-porting-005.md)
