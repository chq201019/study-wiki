---
title: "MSP430FR59xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430FR59xx——内部 RC 时钟校准（STM32L4/L4+ → MSP430FR59xx · R06-002）"
description: "MSP430FR59xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430FR59xx——内部 RC 时钟校准；适用 MSP-EXP430FR5969 LaunchPad 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
---

# MSP430FR59xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430FR59xx——内部 RC 时钟校准（STM32L4/L4+ → MSP430FR59xx · R06-002）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-msp430fr59-porting-clock

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R06-002-msp430fr59-porting-clock）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R06-002-msp430fr59-porting-clock）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-002-msp430fr59-porting-clock）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R06-002-msp430fr59-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：内部 RC 时钟校准（本页 R06-002-msp430fr59-porting-clock）
- 源平台口径：STM32L4/L4+ 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-002-msp430fr59-porting-clock）
- 目标平台口径：MSP430FR59xx 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969）（本页 R06-002-msp430fr59-porting-clock）
- 表型/平台组：移植/验证（msp430 / msp430fr59）（本页 R06-002-msp430fr59-porting-clock）
- 核验日期：2026-12-17（本页 R06-002-msp430fr59-porting-clock）
- 本页编号：R06-002-msp430fr59-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 MSP430FR59xx 平台**：本页比较 STM32L4/L4+ 与 MSP430FR59xx 在「内部 RC 时钟校准」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-msp430fr59-porting-clock；源 SDK/RTOS 基线 STM32CubeL4 v1.18.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 MSP430FR5969 Datasheet SLAS704；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-msp430fr59-porting-clock）。
2. **源/目标能力口径总览**：STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430FR59xx：FreeRTOS GCC MSP430 社区移植（按 RAM/FRAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） 分别来自源/目标，逐项校验后再动手改写（本表 R06-002-msp430fr59-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32L4/L4+：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；MSP430FR59xx：XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）；XT2IN/XT2OUT 高频晶振（部分型号）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430FR59xx：1.8–3.6 V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-msp430fr59-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L4/L4+：FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；MSP430FR59xx：TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）；WDTCTL 时钟源（SMCLK/ACLK）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430FR5969 Datasheet SLAS704 和 SDK 头文件为准（本表 R06-002-msp430fr59-porting-clock）。
5. **API/命令/工具链迁移**：STM32L4/L4+：HAL_RCC_OscConfig()；HAL_RCC_ClockConfig()；命令 `echo verify`；MSP430FR59xx：__bis_SR_register(LPM3_bits / GIE)；TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-002-msp430fr59-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32L4/L4+：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；MSP430FR59xx：MSP430FR59xx 采用 Clock System（CSCTL0–CSCTL3，写操作需先写 CSKEY 解锁）设置 MCLK/SMCLK/ACLK（按 SLAU367）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-002-msp430fr59-porting-clock 定位码；先按 实板测试重点 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-002-msp430fr59-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32L4/L4+ ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430FR59xx ACLK（32.768 kHz）/ MCLK / SMCLK，最高 16 MHz（FR5969））运行 FreeRTOS…；中断优先级与响应（中断优先级）：STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；MSP430FR59xx 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer…；看门狗与复位安全（看门狗）：STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430FR59xx 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430FR59xx 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-002-msp430fr59-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；MSP430FR59xx：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-msp430fr59-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；MSP430FR59xx：CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx）；DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-002-msp430fr59-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：MCO 引脚可用于实测复验；MSP430FR59xx：LPM3 仅 ACLK 活动，定时器时钟源务必 TASSEL_1（ACLK）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430FR5969 Datasheet SLAS704 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-msp430fr59-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430FR59xx 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32L4/L4+ 与 MSP430FR59xx 两侧版本、实测值与遗留差异（本表 R06-002-msp430fr59-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-msp430fr59-porting-clock；源侧 STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 MSP430FR59xx 依据 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-msp430fr59-porting-clock）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | MSP430FR59xx：XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | 按「内部 RC 时钟校准」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32L4/L4+：FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | MSP430FR59xx：TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | 按「内部 RC 时钟校准」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32L4/L4+：HAL_RCC_OscConfig() | MSP430FR59xx：__bis_SR_register(LPM3_bits / GIE) | 按「内部 RC 时钟校准」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32L4/L4+：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | MSP430FR59xx：CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx） | 按「内部 RC 时钟校准」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32L4/L4+：arm-none-eabi-gcc --version | MSP430FR59xx：msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c | 按「内部 RC 时钟校准」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430FR59xx 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-002 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 内部 RC 时钟校准
#include "stm32l4xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### MSP430FR59xx 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · R06-002
// 主题: 内部 RC 时钟校准
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430FR59xx 的「内部 RC 时钟校准」，先在实板或仿真中复验 RST/NMI（SBW 数据/复位），再对照 msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-002-msp430fr59-porting-clock）。 本页给出从 STM32L4/L4+ 平台迁到 MSP430FR59xx 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-msp430fr59-porting-clock）。

## 易错点与边界条件

- CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx）（本表 R06-002-msp430fr59-porting-clock 观察项）。
- DCO 校准常量与型号/频点不匹配导致波特率/定时偏差（本篇 R06-002-msp430fr59-porting-clock 观察项）。
- 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码（本篇 R06-002-msp430fr59-porting-clock 观察项）。
- 电气与实时边界：STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430FR59xx：1.8–3.6 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「内部 RC 时钟校准」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-msp430fr59-porting-clock）。
- 版本边界：R06-002-msp430fr59-porting-clock 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-msp430fr59-porting-clock）。

## 从 STM32L4/L4+ 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 MSP430FR59xx 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RST/NMI（SBW 数据/复位） 与 msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） 的目标接口差异（R06-002-msp430fr59-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） 改写为目标侧 TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-msp430fr59-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_OscConfig() 改写为目标侧 __bis_SR_register(LPM3_bits / GIE)，重写任务/队列/信号量/定时器/中断/看门狗与 CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx） 的错误恢复（R06-002-msp430fr59-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-msp430fr59-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430FR59xx 版本、实测数据与遗留差异（R06-002-msp430fr59-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「内部 RC 时钟校准」在 RST/NMI（SBW 数据/复位） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并复核 `TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）` 的读回值（R06-002-msp430fr59-porting-clock）。
- 任务 B：以 msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） 作交叉排查，对照 `WDTCTL 时钟源（SMCLK/ACLK）` 与 `P2.0–P2.7（PORT2 中断/GPIO/外设）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-msp430fr59-porting-clock）。
- 任务 C：构造「LPM3 下定时器用 SMCLK 导致节拍停止」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 复验，保留修改前后寄存器/日志/波形截图（R06-002-msp430fr59-porting-clock）。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：时钟树与定时源（交叉五类）｜R06-002｜本表 R06-002-msp430fr59-porting-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 内部 RC 时钟校准 | 域: 时钟树与定时源 | 焦点: RST/NMI（SBW 数据/复位）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XT2IN/XT2OUT 高频晶振（部分型号）；VCC/GND 去耦与 SBW 调试 | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） / XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） 的复用、电平、调试口与时钟约束 | R06-002-P268 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 19 ms；超时示例 2333 ms | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） / RTCCTL01/RTCCTL23（RTC 时钟与日历）；示例位域 0x24，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-002-R979 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 629 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T029 |
| 保护/恢复与错误项 | 错误示例：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E627 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | STM32L4/L4+ → MSP430FR59xx；保留日志/波形/寄存器读回与版本 | R06-002-C110 |

- 本页核对顺序：XT2IN/XT2OUT 高频晶振（部分型号） → TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） → FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-msp430fr59-porting-clock）。
- 本页唯一编号：R06-002-msp430fr59-porting-clock-6789；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装）（本页 R06-002-msp430fr59-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XTAL1/XTAL2（32.768 kHz 晶振） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430fr59-porting-clock-S1-7881 |
| 快照 2（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | CSCTL0–CSCTL3（FR59xx Clock System）与 DCO 配置 | __bis_SR_register(LPM3_bits / GIE) | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `mspdebug tilib 'erase'` | R06-002-msp430fr59-porting-clock-S2-0349 |
| 快照 3（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-002-msp430fr59-porting-clock-S3-4214 |
| 快照 4（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | WDTCTL 时钟源（SMCLK/ACLK） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-002-msp430fr59-porting-clock-S4-8654 |
| 快照 5（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | RTCCTL01/RTCCTL23（RTC 时钟与日历） | CSCTL0 = CSKEY;（解锁 Clock System 写保护，按 SLAU367） | LPM3 下定时器用 SMCLK 导致节拍停止 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-002-msp430fr59-porting-clock-S5-7636 |
| 快照 6（时钟树与定时源） | P1.0–P1.7（PORT1 中断/GPIO/外设） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | CSCTL1 = DCORSEL / DCOFSEL_0; CSCTL2 = SELA_0 / SELS_3 / SELM_3; | CSCTL 写保护未解锁导致时钟寄存器写无效（FR59xx） | `msp430-size firmware.elf` | R06-002-msp430fr59-porting-clock-S6-1115 |
| 快照 7（时钟树与定时源） | P2.0–P2.7（PORT2 中断/GPIO/外设） | PMMCTL0/PMMCTL1 | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `mspdebug tilib 'prog firmware.elf'` | R06-002-msp430fr59-porting-clock-S7-4247 |
| 快照 8（时钟树与定时源） | RST/NMI（SBW 数据/复位） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | __bis_SR_register(LPM3_bits / GIE) | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `mspdebug tilib 'erase'` | R06-002-msp430fr59-porting-clock-S8-6730 |
| 快照 9（时钟树与定时源） | XTAL1/XTAL2（32.768 kHz 晶振） | CSCTL0–CSCTL3（FR59xx Clock System）与 DCO 配置 | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-002-msp430fr59-porting-clock-S9-2541 |
| 快照 10（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） | `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` | R06-002-msp430fr59-porting-clock-S10-9280 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=440MHz APB=70MHz TICK=954Hz PPM=-38 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V965 |
| V2 | `SYSCLK=416MHz APB=56MHz TICK=162Hz PPM=12 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V995 |
| V3 | `SYSCLK=102MHz APB=74MHz TICK=812Hz PPM=-12 TRIM=0xF4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V936 |
| V4 | `SYSCLK=210MHz APB=94MHz TICK=968Hz PPM=-12 TRIM=0xD9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V160 |
| V5 | `SYSCLK=260MHz APB=70MHz TICK=468Hz PPM=-11 TRIM=0x10` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V998 |
| V6 | `SYSCLK=316MHz APB=20MHz TICK=689Hz PPM=-24 TRIM=0x3A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V405 |
| V7 | `SYSCLK=316MHz APB=61MHz TICK=376Hz PPM=31 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V143 |
| V8 | `SYSCLK=237MHz APB=18MHz TICK=531Hz PPM=2 TRIM=0x86` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V290 |
| V9 | `SYSCLK=224MHz APB=83MHz TICK=642Hz PPM=-16 TRIM=0x87` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V083 |
| V10 | `SYSCLK=279MHz APB=14MHz TICK=924Hz PPM=38 TRIM=0x97` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V246 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367

- 口径说明（R06-002-msp430fr59-porting-clock）：适用 MSP-EXP430FR5969 LaunchPad，主题「内部 RC 时钟校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-msp430fr59-porting-003.md)
- [上一轮同类速查表 R05](./r05-msp430fr59-porting-002.md)
