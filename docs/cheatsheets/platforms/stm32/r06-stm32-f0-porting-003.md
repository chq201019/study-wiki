---
title: "STM32F0 移植/验证速查表：从 STM32F1 迁到 STM32F0——SysTick/TIM 时基与 RTC 对照（STM32F1 → STM32F0 · R06-003）"
description: "STM32F0 移植/验证速查表：从 STM32F1 迁到 STM32F0——SysTick/TIM 时基与 RTC 对照；适用 Nucleo-F030R8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → STM32F0 / Nucleo-F030R8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
---

# STM32F0 移植/验证速查表：从 STM32F1 迁到 STM32F0——SysTick/TIM 时基与 RTC 对照（STM32F1 → STM32F0 · R06-003）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-f0-porting-clock

## 适用范围与版本

- 适用型号：Nucleo-F030R8（本页 R06-003-stm32-f0-porting-clock）
- 芯片/内核：Cortex-M0 48 MHz（本页 R06-003-stm32-f0-porting-clock）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-003-stm32-f0-porting-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R06-003-stm32-f0-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：SysTick/TIM 时基与 RTC 对照（本页 R06-003-stm32-f0-porting-clock）
- 源平台口径：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-003-stm32-f0-porting-clock）
- 目标平台口径：STM32F0 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz（本页 R06-003-stm32-f0-porting-clock）
- 表型/平台组：移植/验证（stm32 / stm32-f0）（本页 R06-003-stm32-f0-porting-clock）
- 核验日期：2026-12-17（本页 R06-003-stm32-f0-porting-clock）
- 本页编号：R06-003-stm32-f0-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STM32F0 平台**：本页比较 STM32F1 与 STM32F0 在「SysTick/TIM 时基与 RTC 对照」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-stm32-f0-porting-clock；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 STM32CubeF0 v1.11.x，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-stm32-f0-porting-clock）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 HAL_RCC_OscConfig() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-003-stm32-f0-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F1：PC14/PC15（OSC32 晶振）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；STM32F0：SWDIO/SWCLK（PA13/PA14 调试）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-003-stm32-f0-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：RCC->CSR（LSI/LSE 就绪、复位标志）；FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；STM32F0：RCC->CSR（LSI/LSE 就绪、复位标志）；FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 和 SDK 头文件为准（本表 R06-003-stm32-f0-porting-clock）。
5. **API/命令/工具链迁移**：STM32F1：HAL_RCC_GetHCLKFreq()；HAL_RCC_GetPCLK1Freq()；命令 `echo verify`；STM32F0：HAL_RCC_GetHCLKFreq()；HAL_RCC_GetPCLK1Freq()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-stm32-f0-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：STM32F1：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；STM32F0：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟高发 ×2，H7 另有 TIMPRE）；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-003-stm32-f0-porting-clock 定位码；先按 实板测试重点 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 HAL_RCC_OscConfig() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-003-stm32-f0-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32F0 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；STM32F0 中断控制器与优先级：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效），EXT…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F0 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-003-stm32-f0-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F1：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32F0：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-stm32-f0-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F1：PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；STM32F0：PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-stm32-f0-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STM32F0：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-003-stm32-f0-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F0 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 STM32F0 两侧版本、实测值与遗留差异（本表 R06-003-stm32-f0-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-f0-porting-clock；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F0 依据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F0 系列 Datasheet Pin Definitions（相应封装），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-stm32-f0-porting-clock）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STM32F0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PC14/PC15（OSC32 晶振） | STM32F0：SWDIO/SWCLK（PA13/PA14 调试） | 按「SysTick/TIM 时基与 RTC 对照」逐项改写并回归；先对照 STM32F1 与 STM32F0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32F1：RCC->CSR（LSI/LSE 就绪、复位标志） | STM32F0：RCC->CSR（LSI/LSE 就绪、复位标志） | 按「SysTick/TIM 时基与 RTC 对照」逐项改写并回归；先对照 STM32F1 与 STM32F0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32F1：HAL_RCC_GetHCLKFreq() | STM32F0：HAL_RCC_GetHCLKFreq() | 按「SysTick/TIM 时基与 RTC 对照」逐项改写并回归；先对照 STM32F1 与 STM32F0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32F1：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | STM32F0：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | 按「SysTick/TIM 时基与 RTC 对照」逐项改写并回归；先对照 STM32F1 与 STM32F0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32F0：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「SysTick/TIM 时基与 RTC 对照」逐项改写并回归；先对照 STM32F1 与 STM32F0 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-003 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: SysTick/TIM 时基与 RTC 对照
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

### STM32F0 侧片段

```c
// STM32F0 · Nucleo-F030R8 · R06-003 | SDK: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: SysTick/TIM 时基与 RTC 对照
#include "stm32f0xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

## 使用与核验建议

联调 STM32F0（Nucleo-F030R8）的「SysTick/TIM 时基与 RTC 对照」前，先读清 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 HAL_RCC_OscConfig() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-003-stm32-f0-porting-clock）。 本页给出从 STM32F1 平台迁到 STM32F0 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-f0-porting-clock）。

## 易错点与边界条件

- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本篇 R06-003-stm32-f0-porting-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本表 R06-003-stm32-f0-porting-clock 观察项）。
- Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本篇 R06-003-stm32-f0-porting-clock 观察项）。
- 复现边界：R06-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-003-stm32-f0-porting-clock）。
- 版本边界：R06-003-stm32-f0-porting-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-f0-porting-clock）。

## 从 STM32F1 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32F0 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 HAL_RCC_OscConfig() 的目标接口差异（R06-003-stm32-f0-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC->CSR（LSI/LSE 就绪、复位标志） 改写为目标侧 RCC->CSR（LSI/LSE 就绪、复位标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-f0-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_GetHCLKFreq() 改写为目标侧 HAL_RCC_GetHCLKFreq()，重写任务/队列/信号量/定时器/中断/看门狗与 PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 的错误恢复（R06-003-stm32-f0-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-f0-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F0 版本、实测数据与遗留差异（R06-003-stm32-f0-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-F030R8）：围绕「SysTick/TIM 时基与 RTC 对照」在 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `TIM1_CR1` 的读回值（R06-003-stm32-f0-porting-clock）。
- 任务 B：以 HAL_RCC_OscConfig() 作交叉排查，对照 `TIM1_PSC` 与 `PA0（WKUP/EXTI0/ADC_IN0，用户键）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-f0-porting-clock）。
- 任务 C：构造「HardFault_Handler（无效函数指针/栈溢出）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-f0-porting-clock）。
- 验收记录：型号 Nucleo-F030R8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-stm32-f0-porting-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: SysTick/TIM 时基与 RTC 对照 | 域: 时钟树与定时源 | 焦点: RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC->CSR（LSI/LSE 就绪、复位标志） / SWDIO/SWCLK（PA13/PA14 调试） 的复用、电平、调试口与时钟约束 | R06-003-P616 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 18 ms；超时示例 2975 ms | TIM1_PSC / RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；示例位域 0x2C，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-003-R099 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1566 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T081 |
| 保护/恢复与错误项 | 错误示例：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E904 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 → STM32F0；保留日志/波形/寄存器读回与版本 | R06-003-C686 |

- 本页核对顺序：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） → TIM1_PSC → HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） → `arm-none-eabi-gcc --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-f0-porting-clock）。
- 本页唯一编号：R06-003-stm32-f0-porting-clock-3299；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14 调试）（本页 R06-003-stm32-f0-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PF0/PF1（HSE 晶振，部分封装） | TIM1_CR1 | HAL_RCC_GetSysClockFreq() | HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 | `arm-none-eabi-gcc --version` | R06-003-stm32-f0-porting-clock-S1-2548 |
| 快照 2（时钟树与定时源） | SWDIO/SWCLK（PA13/PA14 调试） | TIM1_PSC | HAL_RCC_GetHCLKFreq() | HardFault_Handler（无效函数指针/栈溢出） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f0-porting-clock-S2-3376 |
| 快照 3（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR | HAL_RCC_GetPCLK1Freq() | EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位） | `cmake --build build --target firmware` | R06-003-stm32-f0-porting-clock-S3-9978 |
| 快照 4（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f0-porting-clock-S4-9967 |
| 快照 5（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | R06-003-stm32-f0-porting-clock-S5-2015 |
| 快照 6（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-stm32-f0-porting-clock-S6-0143 |
| 快照 7（时钟树与定时源） | PA0（WKUP/EXTI0/ADC_IN0，用户键） | RCC->CSR（LSI/LSE 就绪、复位标志） | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-003-stm32-f0-porting-clock-S7-9881 |
| 快照 8（时钟树与定时源） | PC13（LED/侵入检测，驱动能力有限） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f0-porting-clock-S8-4214 |
| 快照 9（时钟树与定时源） | PF0/PF1（HSE 晶振，部分封装） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_SYSTICK_Config() | HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 | `cmake --build build --target firmware` | R06-003-stm32-f0-porting-clock-S9-3296 |
| 快照 10（时钟树与定时源） | SWDIO/SWCLK（PA13/PA14 调试） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_InitTick() | HardFault_Handler（无效函数指针/栈溢出） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f0-porting-clock-S10-8861 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=66MHz APB=94MHz TICK=249Hz PPM=-30 TRIM=0xE4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V815 |
| V2 | `SYSCLK=300MHz APB=71MHz TICK=330Hz PPM=-8 TRIM=0xBE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V759 |
| V3 | `SYSCLK=397MHz APB=62MHz TICK=832Hz PPM=30 TRIM=0xAD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V538 |
| V4 | `SYSCLK=378MHz APB=24MHz TICK=430Hz PPM=11 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V605 |
| V5 | `SYSCLK=80MHz APB=72MHz TICK=991Hz PPM=-4 TRIM=0xC4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V547 |
| V6 | `SYSCLK=278MHz APB=93MHz TICK=656Hz PPM=-25 TRIM=0x2C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V115 |
| V7 | `SYSCLK=339MHz APB=28MHz TICK=335Hz PPM=-36 TRIM=0x54` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V124 |
| V8 | `SYSCLK=404MHz APB=67MHz TICK=464Hz PPM=-4 TRIM=0x32` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V651 |
| V9 | `SYSCLK=383MHz APB=16MHz TICK=276Hz PPM=20 TRIM=0x02` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V717 |
| V10 | `SYSCLK=212MHz APB=98MHz TICK=400Hz PPM=-40 TRIM=0x9A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V250 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F0 系列 Datasheet Pin Definitions（对应封装）

- 口径说明（R06-003-stm32-f0-porting-clock）：适用 Nucleo-F030R8，主题「SysTick/TIM 时基与 RTC 对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-f0-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-f0-porting-003.md)
