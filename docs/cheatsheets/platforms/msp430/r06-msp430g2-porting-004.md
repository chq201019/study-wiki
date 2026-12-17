---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——速率单调调度 RMS（STM32L4/L4+ → MSP430G2 LaunchPad · R06-004）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——速率单调调度 RMS；适用 MSP430G2955 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → MSP430G2 LaunchPad / MSP430G2955 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——速率单调调度 RMS（STM32L4/L4+ → MSP430G2 LaunchPad · R06-004）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-msp430g2-porting-scheduling

## 适用范围与版本

- 适用型号：MSP430G2955（本页 R06-004-msp430g2-porting-scheduling）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-004-msp430g2-porting-scheduling）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-004-msp430g2-porting-scheduling）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-004-msp430g2-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：速率单调调度 RMS（本页 R06-004-msp430g2-porting-scheduling）
- 源平台口径：STM32L4/L4+ 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-004-msp430g2-porting-scheduling）
- 目标平台口径：MSP430G2 LaunchPad 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-004-msp430g2-porting-scheduling）
- 表型/平台组：移植/验证（msp430 / msp430g2）（本页 R06-004-msp430g2-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-004-msp430g2-porting-scheduling）
- 本页编号：R06-004-msp430g2-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台**：本页比较 STM32L4/L4+ 与 MSP430G2 LaunchPad 在「速率单调调度 RMS」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-msp430g2-porting-scheduling；源 SDK/RTOS 基线 STM32CubeL4 v1.18.x，目标 SDK/RTOS 基线 TI MSP430 GCC 14.2，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 MSP430G2553 Datasheet SLAS735；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-msp430g2-porting-scheduling）。
2. **源/目标能力口径总览**：STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 与 msp430-size firmware.elf（RAM 预算） 分别来自源/目标，逐项核实后再动手改写（本表 R06-004-msp430g2-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：STM32L4/L4+：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器）；SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪；MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；P1.0 任务心跳/LED 测试点；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-msp430g2-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32L4/L4+：RCC_AHB2ENR；RCC_APB1ENR1；MSP430G2 LaunchPad：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 MSP430G2553 Datasheet SLAS735 和 SDK 头文件为准（本篇 R06-004-msp430g2-porting-scheduling）。
5. **API/命令/工具链迁移**：STM32L4/L4+：vTaskDelay()；vTaskDelayUntil()；命令 `echo verify`；MSP430G2 LaunchPad：__bic_SR_register_on_exit(LPM3_bits)；TA0CTL = TASSEL_1 / MC_1 / TACLR;；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-004-msp430g2-porting-scheduling）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32L4/L4+：STM32L4/L4+ 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-004-msp430g2-porting-scheduling 定位码；先按 先比对 SWO/ITM 或 GPIO 翻转测量点用于任务切换/中断追踪 与 msp430-size firmware.elf（RAM 预算） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-004-msp430g2-porting-scheduling）。
7. **五类主题跨平台迁移交叉复核**：除本域 调度与实时性（调度）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32L4/L4+ ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；看门狗与复位安全（看门狗）：STM32L4/L4+ 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430G2 LaunchPad 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-msp430g2-porting-scheduling）。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；MSP430G2 LaunchPad：USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；逻辑分析仪/电流探头（LPM3/LPM4 唤醒电流与中断延迟测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-msp430g2-porting-scheduling）。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位）；栈溢出（configCHECK_FOR_STACK_OVERFLOW=2 触发钩子或 HardFault）；浮点上下文保存/FPU 栈增长未计入任务栈导致溢出（M4F/M7/M33 带 FPU 型号）；MSP430G2 LaunchPad：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；SBW 接线错误（RST/NMI 与 TEST 接反或未接）；任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-004-msp430g2-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；MSP430G2 LaunchPad：FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 MSP430G2553 Datasheet SLAS735 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-004-msp430g2-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 MSP430G2 LaunchPad 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32L4/L4+ 与 MSP430G2 LaunchPad 两侧版本、实测值与遗留差异（本表 R06-004-msp430g2-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-004-msp430g2-porting-scheduling；源侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-004-msp430g2-porting-scheduling）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430G2 LaunchPad 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：普通 GPIO 任务心跳/周期测量点（逻辑分析仪或示波器） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按「速率单调调度 RMS」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | STM32L4/L4+：RCC_AHB2ENR | MSP430G2 LaunchPad：FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | 按「速率单调调度 RMS」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | STM32L4/L4+：vTaskDelay() | MSP430G2 LaunchPad：__bic_SR_register_on_exit(LPM3_bits) | 按「速率单调调度 RMS」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | STM32L4/L4+：高优先级任务忙等导致低优先级任务/IDLE 饥饿（含看门狗复位） | MSP430G2 LaunchPad：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | 按「速率单调调度 RMS」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | STM32L4/L4+：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | MSP430G2 LaunchPad：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 按「速率单调调度 RMS」逐项改写并回归；先对照 STM32L4/L4+ 与 MSP430G2 LaunchPad 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
// STM32L4/L4+ · STM32L476RGT6 · R06-004 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
// 主题: 速率单调调度 RMS
#include "stm32l4xx_hal.h"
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

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP430G2955 · R06-004
// 主题: 速率单调调度 RMS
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

处理 MSP430G2 LaunchPad（MSP430G2955）的「速率单调调度 RMS」时，把 Timer_A 比较/端口中断唤醒（无 RTC 模块） 作为入口、msp430-size firmware.elf（RAM 预算） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-004-msp430g2-porting-scheduling）。 本页给出从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-msp430g2-porting-scheduling）。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）（本表 R06-004-msp430g2-porting-scheduling 观察项）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本篇 R06-004-msp430g2-porting-scheduling 观察项）。
- 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标（本篇 R06-004-msp430g2-porting-scheduling 观察项）。
- 电气与实时边界：STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「速率单调调度 RMS」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-004-msp430g2-porting-scheduling）。
- 版本边界：R06-004-msp430g2-porting-scheduling 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-msp430g2-porting-scheduling）。

## 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 Timer_A 比较/端口中断唤醒（无 RTC 模块） 与 msp430-size firmware.elf（RAM 预算） 的目标接口差异（R06-004-msp430g2-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_AHB2ENR 改写为目标侧 FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-msp430g2-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 vTaskDelay() 改写为目标侧 __bic_SR_register_on_exit(LPM3_bits)，重写任务/队列/信号量/定时器/中断/看门狗与 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 的错误恢复（R06-004-msp430g2-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-msp430g2-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R06-004-msp430g2-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（MSP430G2955）：围绕「速率单调调度 RMS」在 Timer_A 比较/端口中断唤醒（无 RTC 模块） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits` 的读回值（R06-004-msp430g2-porting-scheduling）。
- 任务 B：以 msp430-size firmware.elf（RAM 预算） 作交叉排查，对照 `TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍）` 与 `P1.1（TA0.1/UCA0RXD/A1）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-msp430g2-porting-scheduling）。
- 任务 C：构造「tickless/低功耗模式下唤醒延迟与定时误差未实测」边界场景，按本表定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 复验，保留修改前后寄存器/日志/波形截图（R06-004-msp430g2-porting-scheduling）。
- 验收记录：型号 MSP430G2955｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：调度与实时性（交叉五类）｜R06-004｜本表 R06-004-msp430g2-porting-scheduling｜核验人/日期：______。

```bash
# R06-004 复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 速率单调调度 RMS | 域: 调度与实时性 | 焦点: Timer_A 比较/端口中断唤醒（无 RTC 模块）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0 任务心跳/LED 测试点；逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE / P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的复用、电平、调试口与时钟约束 | R06-004-P862 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 2 ms；超时示例 2452 ms | Timer_A 比较/端口中断唤醒（无 RTC 模块） / WDTCTL（调度卡死保护）；示例位域 0x48，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R06-004-R258 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1269 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T403 |
| 保护/恢复与错误项 | 错误示例：RAM 不足导致任务栈/堆溢出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E821 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | STM32L4/L4+ → MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-004-C464 |

- 本页核对顺序：P1.0 任务心跳/LED 测试点 → Timer_A 比较/端口中断唤醒（无 RTC 模块） → RAM 不足导致任务栈/堆溢出 → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-msp430g2-porting-scheduling）。
- 本页唯一编号：R06-004-msp430g2-porting-scheduling-9204；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）（本页 R06-004-msp430g2-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | Timer_A 比较/端口中断唤醒（无 RTC 模块） | msp430-size firmware.elf（RAM 预算） | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug rf2500 'prog firmware.elf'` | R06-004-msp430g2-porting-scheduling-S1-4801 |
| 快照 2（调度与实时性） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | P1IFG/P2IFG（事件输入） | vTaskDelay() / vTaskDelayUntil() | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `mspdebug rf2500 'erase'` | R06-004-msp430g2-porting-scheduling-S2-9897 |
| 快照 3（调度与实时性） | P1.0 任务心跳/LED 测试点 | WDTCTL（调度卡死保护） | xTaskGetTickCount() | RAM 不足导致任务栈/堆溢出 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-004-msp430g2-porting-scheduling-S3-2651 |
| 快照 4（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | uxTaskGetStackHighWaterMark() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-004-msp430g2-porting-scheduling-S4-6296 |
| 快照 5（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | __bis_SR_register(LPM3_bits / GIE) | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-msp430g2-porting-scheduling-S5-6913 |
| 快照 6（调度与实时性） | P1.0（LED1/TA0.0/A0/普通 IO） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-size firmware.elf` | R06-004-msp430g2-porting-scheduling-S6-9307 |
| 快照 7（调度与实时性） | P1.1（TA0.1/UCA0RXD/A1） | Timer_A 比较/端口中断唤醒（无 RTC 模块） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'prog firmware.elf'` | R06-004-msp430g2-porting-scheduling-S7-8026 |
| 快照 8（调度与实时性） | P1.2（TA0.1/UCA0TXD/A2） | P1IFG/P2IFG（事件输入） | P1OUT ^= BIT0;（心跳） | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug rf2500 'erase'` | R06-004-msp430g2-porting-scheduling-S8-0214 |
| 快照 9（调度与实时性） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | WDTCTL（调度卡死保护） | msp430-size firmware.elf（RAM 预算） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-004-msp430g2-porting-scheduling-S9-8210 |
| 快照 10（调度与实时性） | P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | RAM 不足导致任务栈/堆溢出 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-004-msp430g2-porting-scheduling-S10-4372 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=42ms JITTER=175us LOAD=35% SWITCH=4us DL=0x58` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V014 |
| V2 | `PERIOD=25ms JITTER=191us LOAD=8% SWITCH=15us DL=0x1B` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V778 |
| V3 | `PERIOD=41ms JITTER=54us LOAD=19% SWITCH=9us DL=0x6A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V200 |
| V4 | `PERIOD=4ms JITTER=185us LOAD=43% SWITCH=21us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V724 |
| V5 | `PERIOD=35ms JITTER=79us LOAD=25% SWITCH=4us DL=0x2C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V733 |
| V6 | `PERIOD=29ms JITTER=31us LOAD=8% SWITCH=30us DL=0xAB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V577 |
| V7 | `PERIOD=31ms JITTER=44us LOAD=64% SWITCH=4us DL=0xD6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V754 |
| V8 | `PERIOD=44ms JITTER=150us LOAD=38% SWITCH=27us DL=0x39` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V345 |
| V9 | `PERIOD=50ms JITTER=84us LOAD=91% SWITCH=20us DL=0xCA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V740 |
| V10 | `PERIOD=34ms JITTER=87us LOAD=54% SWITCH=24us DL=0xF2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-004-V042 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-004-msp430g2-porting-scheduling）：适用 MSP430G2955，主题「速率单调调度 RMS」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-msp430g2-porting-005.md)
- [上一轮同类速查表 R05](./r05-msp430g2-porting-004.md)
