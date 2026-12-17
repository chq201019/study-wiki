---
title: "STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——LPTIM 低功耗定时器时钟（STM32WB → STM32MP1 · R06-002）"
description: "STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——LPTIM 低功耗定时器时钟；适用 STM32MP157F-DK2 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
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
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB → STM32MP1 / STM32MP157F-DK2 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
---

# STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——LPTIM 低功耗定时器时钟（STM32WB → STM32MP1 · R06-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-mp1-porting-clock

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R06-002-stm32-mp1-porting-clock）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-002-stm32-mp1-porting-clock）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-002-stm32-mp1-porting-clock）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-002-stm32-mp1-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：LPTIM 低功耗定时器时钟（本页 R06-002-stm32-mp1-porting-clock）
- 源平台口径：STM32WB 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-002-stm32-mp1-porting-clock）
- 目标平台口径：STM32MP1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-002-stm32-mp1-porting-clock）
- 表型/平台组：移植/验证（stm32 / stm32-mp1）（本页 R06-002-stm32-mp1-porting-clock）
- 核验日期：2026-12-17（本页 R06-002-stm32-mp1-porting-clock）
- 本页编号：R06-002-stm32-mp1-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32WB 平台迁到 STM32MP1 平台**：本页比较 STM32WB 与 STM32MP1 在「LPTIM 低功耗定时器时钟」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-stm32-mp1-porting-clock；源 SDK/RTOS 基线 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），目标 SDK/RTOS 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），源文档 ST STM32WB55xx Reference Manual，目标文档 ST STM32MP157 Reference Manual RM0436；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-stm32-mp1-porting-clock）。
2. **源/目标能力口径总览**：STM32WB：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32MP1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC->CSR（LSI/LSE 就绪、复位标志） 与 LSI 偏差导致 IWDG 超时与预期不符 分别来自源/目标，逐项校验后再动手改写（本篇 R06-002-stm32-mp1-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32WB：PC13–PC15（RTC/侵入/LED，驱动弱）；PH0/PH1（HSE32 晶振，射频务必）；STM32MP1：PC13（LED/侵入检测）；PH0/PH1（外部 24 MHz 晶振）；STM32WB：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-stm32-mp1-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32WB：RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能）；RCC->CSR（LSI/LSE 就绪、复位标志）；STM32MP1：RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能）；RCC->CSR（LSI/LSE 就绪、复位标志）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST STM32MP157 Reference Manual RM0436 和 SDK 头文件为准（本篇 R06-002-stm32-mp1-porting-clock）。
5. **API/命令/工具链迁移**：STM32WB：__HAL_RCC_GPIOA_CLK_ENABLE()；__HAL_RCC_TIMx_CLK_ENABLE()；命令 `echo verify`；STM32MP1：__HAL_RCC_GPIOA_CLK_ENABLE()；__HAL_RCC_TIMx_CLK_ENABLE()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-002-stm32-mp1-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32WB：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；STM32MP1：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-002-stm32-mp1-porting-clock 定位码；先按 先比对 RCC->CSR（LSI/LSE 就绪、复位标志） 与 LSI 偏差导致 IWDG 超时与预期不符 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-002-stm32-mp1-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：STM32WB + Cortex-M0+ 32 MHz（射频核））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRT…；STM32MP1 + Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（高发经 CMSIS-F…；中断优先级与响应（中断优先级）：STM32WB 中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核，EXTI0…；STM32MP1 中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级，A7：GIC-400 分发中断，EXTI 与 …；看门狗与复位安全（看门狗）：STM32WB 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32MP1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32WB 的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中…；STM32MP1 调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-stm32-mp1-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32WB：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；STM32MP1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-stm32-mp1-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32WB：TIM1 PWM 无输出（BDTR.MOE=0）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；STM32MP1：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-002-stm32-mp1-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32WB：MCO 引脚可用于实测复验；STM32MP1：MCO 引脚可用于实测复验；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST STM32MP157 Reference Manual RM0436 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-002-stm32-mp1-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32MP1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32WB 与 STM32MP1 两侧版本、实测值与遗留差异（本篇 R06-002-stm32-mp1-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-mp1-porting-clock；源侧 STM32WB 依据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），目标侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-002-stm32-mp1-porting-clock）。

## 对照表

| 迁移维度 | STM32WB 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32WB：PC13–PC15（RTC/侵入/LED，驱动弱） | STM32MP1：PC13（LED/侵入检测） | 按「LPTIM 低功耗定时器时钟」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32WB：RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | STM32MP1：RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | 按「LPTIM 低功耗定时器时钟」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32WB：__HAL_RCC_GPIOA_CLK_ENABLE() | STM32MP1：__HAL_RCC_GPIOA_CLK_ENABLE() | 按「LPTIM 低功耗定时器时钟」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32WB：TIM1 PWM 无输出（BDTR.MOE=0） | STM32MP1：M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | 按「LPTIM 低功耗定时器时钟」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32WB：arm-none-eabi-gcc --version | STM32MP1：arm-none-eabi-gcc --version | 按「LPTIM 低功耗定时器时钟」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32WB 侧片段

```c
// STM32WB · STM32WB55RGV6 · R06-002 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: LPTIM 低功耗定时器时钟
#include "stm32wbxx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### STM32MP1 侧片段

```c
// STM32MP1 · STM32MP157F-DK2 · R06-002 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: LPTIM 低功耗定时器时钟
#include "stm32mp1xx_hal.h"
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

围绕 STM32MP1 的「LPTIM 低功耗定时器时钟」，先在实板或仿真中复验 RCC->CSR（LSI/LSE 就绪、复位标志），再对照 LSI 偏差导致 IWDG 超时与预期不符 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-002-stm32-mp1-porting-clock）。 本页给出从 STM32WB 平台迁到 STM32MP1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-mp1-porting-clock）。

## 易错点与边界条件

- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）（本表 R06-002-stm32-mp1-porting-clock 观察项）。
- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本篇 R06-002-stm32-mp1-porting-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本篇 R06-002-stm32-mp1-porting-clock 观察项）。
- 设置边界：RCC->CSR（LSI/LSE 就绪、复位标志） 与 LSI 偏差导致 IWDG 超时与预期不符 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本表 R06-002-stm32-mp1-porting-clock）。
- 版本边界：R06-002-stm32-mp1-porting-clock 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-stm32-mp1-porting-clock）。

## 从 STM32WB 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32WB 与 STM32MP1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RCC->CSR（LSI/LSE 就绪、复位标志） 与 LSI 偏差导致 IWDG 超时与预期不符 的目标接口差异（R06-002-stm32-mp1-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） 改写为目标侧 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-stm32-mp1-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_RCC_GPIOA_CLK_ENABLE() 改写为目标侧 __HAL_RCC_GPIOA_CLK_ENABLE()，重写任务/队列/信号量/定时器/中断/看门狗与 M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） 的错误恢复（R06-002-stm32-mp1-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-stm32-mp1-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32MP1 版本、实测数据与遗留差异（R06-002-stm32-mp1-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32MP157F-DK2）：围绕「LPTIM 低功耗定时器时钟」在 RCC->CSR（LSI/LSE 就绪、复位标志） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `RCC_MC_AHB4ENSETR` 的读回值（R06-002-stm32-mp1-porting-clock）。
- 任务 B：以 LSI 偏差导致 IWDG 超时与预期不符 作交叉排查，对照 `TIM1_CR1` 与 `SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-mp1-porting-clock）。
- 任务 C：构造「HardFault_Handler（M4 侧非法访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-mp1-porting-clock）。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-002｜本表 R06-002-stm32-mp1-porting-clock｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: LPTIM 低功耗定时器时钟 | 域: 时钟树与定时源 | 焦点: RCC->CSR（LSI/LSE 就绪、复位标志）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PH0/PH1（外部 24 MHz 晶振）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） / PC13（LED/侵入检测） 的复用、电平、调试口与时钟约束 | R06-002-P032 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 1 ms；超时示例 2606 ms | TIM1_CR1 / TIM1_ARR；示例位域 0x66，按 ST STM32WB55xx Reference Manual 读回 | R06-002-R149 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 987 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T555 |
| 保护/恢复与错误项 | 错误示例：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E389 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32WB → STM32MP1；保留日志/波形/寄存器读回与版本 | R06-002-C650 |

- 本页核对顺序：PH0/PH1（外部 24 MHz 晶振） → TIM1_CR1 → PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-mp1-porting-clock）。
- 本页唯一编号：R06-002-stm32-mp1-porting-clock-9286；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PC13（LED/侵入检测）（本页 R06-002-stm32-mp1-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PA13/PA14（SWD 调试 M4） | RCC_MC_AHB4ENSETR | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-porting-clock-S1-3735 |
| 快照 2（时钟树与定时源） | PC13（LED/侵入检测） | TIM1_CR1 | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler（M4 侧非法访问/栈溢出） | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-porting-clock-S2-0215 |
| 快照 3（时钟树与定时源） | PH0/PH1（外部 24 MHz 晶振） | TIM1_PSC | __HAL_RCC_TIMx_CLK_ENABLE() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-002-stm32-mp1-porting-clock-S3-5333 |
| 快照 4（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR | SystemCoreClockUpdate() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-porting-clock-S4-6190 |
| 快照 5（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-mp1-porting-clock-S5-4152 |
| 快照 6（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_SYSTICK_Config() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `cmake --build build --target firmware` | R06-002-stm32-mp1-porting-clock-S6-3155 |
| 快照 7（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_InitTick() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-porting-clock-S7-9910 |
| 快照 8（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RCC->CSR（LSI/LSE 就绪、复位标志） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-porting-clock-S8-4250 |
| 快照 9（时钟树与定时源） | PA13/PA14（SWD 调试 M4） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-002-stm32-mp1-porting-clock-S9-6199 |
| 快照 10（时钟树与定时源） | PC13（LED/侵入检测） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_GetSysClockFreq() | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-porting-clock-S10-1112 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=256MHz APB=66MHz TICK=258Hz PPM=21 TRIM=0xA6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V729 |
| V2 | `SYSCLK=232MHz APB=80MHz TICK=901Hz PPM=-34 TRIM=0xB2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V187 |
| V3 | `SYSCLK=406MHz APB=93MHz TICK=326Hz PPM=-39 TRIM=0xD8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V172 |
| V4 | `SYSCLK=349MHz APB=58MHz TICK=681Hz PPM=6 TRIM=0x8B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V345 |
| V5 | `SYSCLK=374MHz APB=53MHz TICK=646Hz PPM=39 TRIM=0x3F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V177 |
| V6 | `SYSCLK=129MHz APB=18MHz TICK=619Hz PPM=14 TRIM=0xF9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V285 |
| V7 | `SYSCLK=94MHz APB=81MHz TICK=834Hz PPM=-31 TRIM=0x41` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V965 |
| V8 | `SYSCLK=367MHz APB=26MHz TICK=749Hz PPM=-39 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V729 |
| V9 | `SYSCLK=182MHz APB=31MHz TICK=721Hz PPM=26 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V949 |
| V10 | `SYSCLK=297MHz APB=93MHz TICK=206Hz PPM=37 TRIM=0xE8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-002-V087 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）

- 口径说明（R06-002-stm32-mp1-porting-clock）：适用 STM32MP157F-DK2，主题「LPTIM 低功耗定时器时钟」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-mp1-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-porting-002.md)
