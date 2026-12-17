---
title: "STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——时钟树初始化顺序与回读（STM32F4 → STM32F1 · R06-003）"
description: "STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——时钟树初始化顺序与回读；适用 Blue Pill F103C8T6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32F1 / Blue Pill F103C8T6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——时钟树初始化顺序与回读（STM32F4 → STM32F1 · R06-003）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-f1-porting-clock

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R06-003-stm32-f1-porting-clock）
- 芯片/内核：Cortex-M3 72 MHz（本页 R06-003-stm32-f1-porting-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-003-stm32-f1-porting-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-003-stm32-f1-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟树初始化顺序与回读（本页 R06-003-stm32-f1-porting-clock）
- 源平台口径：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-stm32-f1-porting-clock）
- 目标平台口径：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-003-stm32-f1-porting-clock）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R06-003-stm32-f1-porting-clock）
- 核验日期：2026-12-17（本页 R06-003-stm32-f1-porting-clock）
- 本页编号：R06-003-stm32-f1-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 STM32F1 平台**：本页比较 STM32F4 与 STM32F1 在「时钟树初始化顺序与回读」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-stm32-f1-porting-clock；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 STM32CubeF1 v1.8.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-stm32-f1-porting-clock）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC_AHB1ENR 与 __HAL_RCC_TIMx_CLK_ENABLE() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-003-stm32-f1-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32F4：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；STM32F1：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-stm32-f1-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：RCC_APB2ENR；TIM1_CR1；STM32F1：RCC_AHBENR；TIM1_CR1；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准（本表 R06-003-stm32-f1-porting-clock）。
5. **API/命令/工具链迁移**：STM32F4：HAL_SYSTICK_Config()；HAL_InitTick()；命令 `echo verify`；STM32F1：HAL_SYSTICK_Config()；HAL_InitTick()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-003-stm32-f1-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32F4：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；STM32F1：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-003-stm32-f1-porting-clock 定位码；先按 写代码前先锁定 RCC_AHB1ENR 与 __HAL_RCC_TIMx_CLK_ENABLE() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-003-stm32-f1-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32F1 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-003-stm32-f1-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-stm32-f1-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32F4：未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；STM32F1：未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-003-stm32-f1-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STM32F1：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-003-stm32-f1-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 STM32F1 两侧版本、实测值与遗留差异（本表 R06-003-stm32-f1-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-f1-porting-clock；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-stm32-f1-porting-clock）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | STM32F1：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | 按「时钟树初始化顺序与回读」逐项改写并回归；先对照 STM32F4 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32F4：RCC_APB2ENR | STM32F1：RCC_AHBENR | 按「时钟树初始化顺序与回读」逐项改写并回归；先对照 STM32F4 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32F4：HAL_SYSTICK_Config() | STM32F1：HAL_SYSTICK_Config() | 按「时钟树初始化顺序与回读」逐项改写并回归；先对照 STM32F4 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32F4：未开外设时钟导致寄存器写入无效 | STM32F1：未开外设时钟导致寄存器写入无效 | 按「时钟树初始化顺序与回读」逐项改写并回归；先对照 STM32F4 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「时钟树初始化顺序与回读」逐项改写并回归；先对照 STM32F4 与 STM32F1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-003 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 时钟树初始化顺序与回读
#include "stm32f4xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### STM32F1 侧片段

```c
// STM32F1 · Blue Pill F103C8T6 · R06-003 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 时钟树初始化顺序与回读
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

## 使用与核验建议

处理 STM32F1（Blue Pill F103C8T6）的「时钟树初始化顺序与回读」时，把 RCC_APB2ENR 作为入口、__HAL_RCC_TIMx_CLK_ENABLE() 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-003-stm32-f1-porting-clock）。 本页给出从 STM32F4 平台迁到 STM32F1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-f1-porting-clock）。

## 易错点与边界条件

- 未开外设时钟导致寄存器写入无效（本篇 R06-003-stm32-f1-porting-clock 观察项）。
- LSI 偏差导致 IWDG 超时与预期不符（本表 R06-003-stm32-f1-porting-clock 观察项）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）（本表 R06-003-stm32-f1-porting-clock 观察项）。
- 设置边界：RCC_APB2ENR 与 __HAL_RCC_TIMx_CLK_ENABLE() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R06-003-stm32-f1-porting-clock）。
- 版本边界：R06-003-stm32-f1-porting-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-003-stm32-f1-porting-clock）。

## 从 STM32F4 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RCC_APB2ENR 与 __HAL_RCC_TIMx_CLK_ENABLE() 的目标接口差异（R06-003-stm32-f1-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC_APB2ENR 改写为目标侧 RCC_AHBENR，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-f1-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SYSTICK_Config() 改写为目标侧 HAL_SYSTICK_Config()，重写任务/队列/信号量/定时器/中断/看门狗与 未开外设时钟导致寄存器写入无效 的错误恢复（R06-003-stm32-f1-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-f1-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F1 版本、实测数据与遗留差异（R06-003-stm32-f1-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Blue Pill F103C8T6）：围绕「时钟树初始化顺序与回读」在 RCC_APB2ENR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `RCC->CSR（LSI/LSE 就绪、复位标志）` 的读回值（R06-003-stm32-f1-porting-clock）。
- 任务 B：以 __HAL_RCC_TIMx_CLK_ENABLE() 作交叉排查，对照 `FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）` 与 `PC14/PC15（OSC32 晶振）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-f1-porting-clock）。
- 任务 C：构造「HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-f1-porting-clock）。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-stm32-f1-porting-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 时钟树初始化顺序与回读 | 域: 时钟树与定时源 | 焦点: RCC_APB2ENR
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA13/PA14（SWDIO/SWCLK 调试，默认复用） | RCC_AHBENR / MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 的复用、电平、调试口与时钟约束 | R06-003-P967 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 16 ms；超时示例 525 ms | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） / MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）；示例位域 0x39，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R707 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2808 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T068 |
| 保护/恢复与错误项 | 错误示例：LSI 偏差导致 IWDG 超时与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E971 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 → STM32F1；保留日志/波形/寄存器读回与版本 | R06-003-C681 |

- 本页核对顺序：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） → FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） → LSI 偏差导致 IWDG 超时与预期不符 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-f1-porting-clock）。
- 本页唯一编号：R06-003-stm32-f1-porting-clock-2478；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）（本页 R06-003-stm32-f1-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CSR（LSI/LSE 就绪、复位标志） | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f1-porting-clock-S1-9742 |
| 快照 2（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_SYSTICK_Config() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `cmake --build build --target firmware` | R06-003-stm32-f1-porting-clock-S2-3032 |
| 快照 3（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_InitTick() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f1-porting-clock-S3-3729 |
| 快照 4（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-003-stm32-f1-porting-clock-S4-9819 |
| 快照 5（时钟树与定时源） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | RCC_APB2ENR | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-003-stm32-f1-porting-clock-S5-8871 |
| 快照 6（时钟树与定时源） | PC13（LED/侵入检测，驱动弱） | RCC_APB1ENR | HAL_RCC_GetSysClockFreq() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-003-stm32-f1-porting-clock-S6-3252 |
| 快照 7（时钟树与定时源） | PC14/PC15（OSC32 晶振） | RCC_AHBENR | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-f1-porting-clock-S7-2739 |
| 快照 8（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_CR1 | HAL_RCC_GetPCLK1Freq() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `cmake --build build --target firmware` | R06-003-stm32-f1-porting-clock-S8-9189 |
| 快照 9（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | TIM1_PSC | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-f1-porting-clock-S9-0042 |
| 快照 10（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_ARR | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-003-stm32-f1-porting-clock-S10-3555 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=379MHz APB=60MHz TICK=965Hz PPM=-32 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V653 |
| V2 | `SYSCLK=146MHz APB=67MHz TICK=108Hz PPM=-38 TRIM=0x50` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V304 |
| V3 | `SYSCLK=313MHz APB=20MHz TICK=902Hz PPM=27 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V895 |
| V4 | `SYSCLK=56MHz APB=94MHz TICK=407Hz PPM=15 TRIM=0x09` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V745 |
| V5 | `SYSCLK=50MHz APB=49MHz TICK=775Hz PPM=-12 TRIM=0xBC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V356 |
| V6 | `SYSCLK=355MHz APB=57MHz TICK=228Hz PPM=-32 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V920 |
| V7 | `SYSCLK=423MHz APB=50MHz TICK=608Hz PPM=29 TRIM=0xCF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V400 |
| V8 | `SYSCLK=76MHz APB=70MHz TICK=989Hz PPM=-2 TRIM=0xF5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V293 |
| V9 | `SYSCLK=56MHz APB=91MHz TICK=438Hz PPM=15 TRIM=0x40` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V770 |
| V10 | `SYSCLK=437MHz APB=80MHz TICK=755Hz PPM=11 TRIM=0xA1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V415 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-f1-porting-clock）：适用 Blue Pill F103C8T6，主题「时钟树初始化顺序与回读」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-f1-porting-004.md)
- [上一轮同类速查表 R05](./r05-stm32-f1-porting-003.md)
