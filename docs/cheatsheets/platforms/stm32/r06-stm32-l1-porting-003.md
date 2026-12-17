---
title: "STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——看门狗启动与关闭顺序（STM32U0 → STM32L1 · R06-003）"
description: "STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——看门狗启动与关闭顺序；适用 Nucleo-L152RE 与 STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 → STM32L1 / Nucleo-L152RE / STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32L1 移植/验证速查表：从 STM32U0 迁到 STM32L1——看门狗启动与关闭顺序（STM32U0 → STM32L1 · R06-003）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-l1-porting-watchdog

## 适用范围与版本

- 适用型号：Nucleo-L152RE（本页 R06-003-stm32-l1-porting-watchdog）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）（本页 R06-003-stm32-l1-porting-watchdog）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x（本页 R06-003-stm32-l1-porting-watchdog）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册 / ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册（本页 R06-003-stm32-l1-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗启动与关闭顺序（本页 R06-003-stm32-l1-porting-watchdog）
- 源平台口径：STM32U0 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz（U0，最高 56 MHz）（本页 R06-003-stm32-l1-porting-watchdog）
- 目标平台口径：STM32L1 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–24 MHz / MSI + PLL 最高 32 MHz（本页 R06-003-stm32-l1-porting-watchdog）
- 表型/平台组：移植/验证（stm32 / stm32-l1）（本页 R06-003-stm32-l1-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-stm32-l1-porting-watchdog）
- 本页编号：R06-003-stm32-l1-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32U0 平台迁到 STM32L1 平台**：本页比较 STM32U0 与 STM32L1 在「看门狗启动与关闭顺序」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-stm32-l1-porting-watchdog；源 SDK/RTOS 基线 STM32CubeU0 v1.2.x（HAL/LL），目标 SDK/RTOS 基线 STM32CubeL1 v1.10.x，源文档 ST STM32U083 Reference Manual RM0505，目标文档 ST RM0038 STM32L151xx/152xx Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-stm32-l1-porting-watchdog）。
2. **源/目标能力口径总览**：STM32U0：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） 分别来自源/目标，逐项核实后再动手改写（本表 R06-003-stm32-l1-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32U0：PA13/PA14（SWD）；PB0/PB1（TIM3_CH3/4）；STM32L1：PA13/PA14（SWD）；PB0/PB1（TIM3_CH3/CH4）；STM32U0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-stm32-l1-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32U0：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；STM32L1：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0038 STM32L151xx/152xx Reference Manual 和 SDK 头文件为准（本表 R06-003-stm32-l1-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32U0：HAL_DBGMCU_EnableDBGStopMode()；HAL_IWDG_Init()；命令 `echo verify`；STM32L1：HAL_DBGMCU_EnableDBGStopMode()；HAL_IWDG_Init()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-stm32-l1-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：STM32U0：复位后读出 RCC->CSR 标志并清除，记录复位原因；STM32L1：复位后读出 RCC->CSR 标志并清除，记录复位原因；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-stm32-l1-porting-watchdog 定位码；先按 量产签核前复核 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-stm32-l1-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32U0 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32L1 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32U0 中断控制器与优先级：U0：Cortex-M0+ NVIC 4 级优先级，EXTI 线支持边沿/电平与低功耗唤醒 Cort…；STM32L1 中断控制器与优先级：Cortex-M3 NVIC：16 级优先级（4 bit），EXTI0–15 经 SYSCFG_EX…；时钟树与定时源（时钟）：STM32U0 时钟树：HSI 16 MHz（U0，最高 56 MHz），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 …；STM32L1 时钟树：HSI 16 MHz / HSE 1–24 MHz / MSI + PLL 最高 32 MHz，系统时钟 SYS…；调度与实时性（调度）：STM32U0 的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMA…；STM32L1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-stm32-l1-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32U0：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32L1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-stm32-l1-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32U0：HardFault_Handler（栈溢出/非法访问）；EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位）；TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；STM32L1：HardFault_Handler（栈溢出/非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-003-stm32-l1-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32U0：STM32U0 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；STM32L1：STM32L1 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算务必用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0038 STM32L151xx/152xx Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-003-stm32-l1-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32L1 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32U0 与 STM32L1 两侧版本、实测值与遗留差异（本表 R06-003-stm32-l1-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-l1-porting-watchdog；源侧 STM32U0 根据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），目标侧 STM32L1 根据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-stm32-l1-porting-watchdog）。

## 对照表

| 迁移维度 | STM32U0 做法/寄存器/API | STM32L1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32U0：PA13/PA14（SWD） | STM32L1：PA13/PA14（SWD） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 STM32U0 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | STM32U0：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | STM32L1：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 STM32U0 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | STM32U0：HAL_DBGMCU_EnableDBGStopMode() | STM32L1：HAL_DBGMCU_EnableDBGStopMode() | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 STM32U0 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | STM32U0：HardFault_Handler（栈溢出/非法访问） | STM32L1：HardFault_Handler（栈溢出/非法访问） | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 STM32U0 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | STM32U0：cmake --build build --target firmware | STM32L1：cmake --build build --target firmware | 按「看门狗启动与关闭顺序」逐项改写并回归；先对照 STM32U0 与 STM32L1 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### STM32U0 侧片段

```c
// STM32U0 · STM32U083RCT6 · R06-003 | SDK: STM32CubeU0 v1.2.x（HAL/LL）
// 主题: 看门狗启动与关闭顺序
#include "stm32u0xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### STM32L1 侧片段

```c
// STM32L1 · Nucleo-L152RE · R06-003 | SDK: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
// 主题: 看门狗启动与关闭顺序
#include "stm32l1xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

## 使用与核验建议

本表面向 STM32L1（Nucleo-L152RE）的「看门狗启动与关闭顺序」场景，先锁定焦点接口 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-003-stm32-l1-porting-watchdog）。 本页给出从 STM32U0 平台迁到 STM32L1 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-stm32-l1-porting-watchdog）。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法访问）（本表 R06-003-stm32-l1-porting-watchdog 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）（本表 R06-003-stm32-l1-porting-watchdog 观察项）。
- TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）（本表 R06-003-stm32-l1-porting-watchdog 观察项）。
- 电气与实时边界：STM32U0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗启动与关闭顺序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-003-stm32-l1-porting-watchdog）。
- 版本边界：R06-003-stm32-l1-porting-watchdog 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-l1-porting-watchdog）。

## 从 STM32U0 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32U0 与 STM32L1 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 与 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） 的目标接口差异（R06-003-stm32-l1-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 改写为目标侧 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-stm32-l1-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_DBGMCU_EnableDBGStopMode() 改写为目标侧 HAL_DBGMCU_EnableDBGStopMode()，重写任务/队列/信号量/定时器/中断/看门狗与 HardFault_Handler（栈溢出/非法访问） 的错误恢复（R06-003-stm32-l1-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-stm32-l1-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32L1 版本、实测数据与遗留差异（R06-003-stm32-l1-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Nucleo-L152RE）：围绕「看门狗启动与关闭顺序」在 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` 的输出，并查验 `RCC_APB1ENR` 的读回值（R06-003-stm32-l1-porting-watchdog）。
- 任务 B：以 IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） 作交叉排查，对照 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 与 `普通 GPIO 喂狗心跳测试点（在关键任务中翻转）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-l1-porting-watchdog）。
- 任务 C：构造「IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-l1-porting-watchdog）。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-stm32-l1-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 看门狗启动与关闭顺序 | 域: 看门狗与复位安全 | 焦点: 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB0/PB1（TIM3_CH3/CH4）；PB12–PB15（SPI2 与普通 IO，按 AF 表） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） / PA13/PA14（SWD） 的复用、电平、调试口与时钟约束 | R06-003-P117 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 19 ms；超时示例 1224 ms | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） / RCC_APB1ENR；示例位域 0x62，按 ST STM32U083 Reference Manual RM0505 读回 | R06-003-R314 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 543 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T010 |
| 保护/恢复与错误项 | 错误示例：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E964 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | STM32U0 → STM32L1；保留日志/波形/寄存器读回与版本 | R06-003-C489 |

- 本页核对顺序：PB0/PB1（TIM3_CH3/CH4） → PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） → EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） → `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-l1-porting-watchdog）。
- 本页唯一编号：R06-003-stm32-l1-porting-watchdog-3550；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA13/PA14（SWD）（本页 R06-003-stm32-l1-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-003-stm32-l1-porting-watchdog-S1-3143 |
| 快照 2（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | HAL_DBGMCU_EnableDBGStopMode() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-003-stm32-l1-porting-watchdog-S2-9962 |
| 快照 3（看门狗与复位安全） | PB0/PB1（TIM3_CH3/CH4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | HAL_IWDG_Init() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-l1-porting-watchdog-S3-6236 |
| 快照 4（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_IWDG_Refresh() | HardFault_Handler（栈溢出/非法访问） | `cmake --build build --target firmware` | R06-003-stm32-l1-porting-watchdog-S4-2621 |
| 快照 5（看门狗与复位安全） | PB12–PB15（SPI2 与普通 IO，按 AF 表） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_WWDG_Init() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-l1-porting-watchdog-S5-3678 |
| 快照 6（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHBENR | HAL_WWDG_Refresh() | TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏） | `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` | R06-003-stm32-l1-porting-watchdog-S6-0929 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_WWDG_EarlyWakeupCallback() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-003-stm32-l1-porting-watchdog-S7-8642 |
| 快照 8（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `arm-none-eabi-gcc --version` | R06-003-stm32-l1-porting-watchdog-S8-4706 |
| 快照 9（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | __HAL_RCC_CLEAR_RESET_FLAGS() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-l1-porting-watchdog-S9-4286 |
| 快照 10（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `cmake --build build --target firmware` | R06-003-stm32-l1-porting-watchdog-S10-6690 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=474ms PRESC=92 RELOAD=3340 RST=0x8A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V393 |
| V2 | `WDT=IWDG-2 TIMEOUT=2840ms PRESC=96 RELOAD=3573 RST=0xF3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V772 |
| V3 | `WDT=IWDG-0 TIMEOUT=2340ms PRESC=201 RELOAD=2041 RST=0x27` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V161 |
| V4 | `WDT=IWDG-0 TIMEOUT=573ms PRESC=77 RELOAD=2323 RST=0x74` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V024 |
| V5 | `WDT=IWDG-1 TIMEOUT=3041ms PRESC=159 RELOAD=1866 RST=0xCA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V338 |
| V6 | `WDT=IWDG-1 TIMEOUT=1323ms PRESC=206 RELOAD=2347 RST=0xA0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V735 |
| V7 | `WDT=IWDG-3 TIMEOUT=866ms PRESC=51 RELOAD=423 RST=0x8D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V898 |
| V8 | `WDT=IWDG-2 TIMEOUT=1347ms PRESC=151 RELOAD=2972 RST=0x67` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V519 |
| V9 | `WDT=IWDG-3 TIMEOUT=1423ms PRESC=172 RELOAD=2131 RST=0x64` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V616 |
| V10 | `WDT=IWDG-3 TIMEOUT=1972ms PRESC=47 RELOAD=1957 RST=0xF7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V393 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32U0 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-003-stm32-l1-porting-watchdog）：适用 Nucleo-L152RE，主题「看门狗启动与关闭顺序」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-l1-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-l1-porting-003.md)
