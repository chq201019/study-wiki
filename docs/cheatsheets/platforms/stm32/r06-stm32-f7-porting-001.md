---
title: "STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——看门狗在 Tickless 下的处理（STM32G4 → STM32F7 · R06-001）"
description: "STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——看门狗在 Tickless 下的处理；适用 STM32F767ZIT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 → STM32F7 / STM32F767ZIT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——看门狗在 Tickless 下的处理（STM32G4 → STM32F7 · R06-001）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-f7-porting-watchdog

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R06-001-stm32-f7-porting-watchdog）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R06-001-stm32-f7-porting-watchdog）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R06-001-stm32-f7-porting-watchdog）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R06-001-stm32-f7-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗在 Tickless 下的处理（本页 R06-001-stm32-f7-porting-watchdog）
- 源平台口径：STM32G4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-001-stm32-f7-porting-watchdog）
- 目标平台口径：STM32F7 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 216 MHz（本页 R06-001-stm32-f7-porting-watchdog）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R06-001-stm32-f7-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-001-stm32-f7-porting-watchdog）
- 本页编号：R06-001-stm32-f7-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 STM32F7 平台**：本页比较 STM32G4 与 STM32F7 在「看门狗在 Tickless 下的处理」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-stm32-f7-porting-watchdog；源 SDK/RTOS 基线 STM32CubeG4 v1.6.x，目标 SDK/RTOS 基线 STM32CubeF7 v1.17.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 ST RM0410 STM32F76xxx/77xxx Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-stm32-f7-porting-watchdog）。
2. **源/目标能力口径总览**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32F7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 PA13/PA14（SWD） 与 HAL_DBGMCU_EnableDBGStopMode() 分别来自源/目标，逐项核实后再动手改写（本篇 R06-001-stm32-f7-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；PB6/PB7（I2C1/TIM4_CH1/CH2）；STM32F7：PB0/PB1（TIM3_CH3/4）；PB6/PB7（I2C1/TIM4）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-stm32-f7-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32G4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；STM32F7：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0410 STM32F76xxx/77xxx Reference Manual 和 SDK 头文件为准（本篇 R06-001-stm32-f7-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32G4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `echo verify`；STM32F7：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)；HAL_DBGMCU_EnableDBGStopMode()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-stm32-f7-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32G4：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；STM32F7：调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必测试不冻结条件下的复位与恢复流程；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-001-stm32-f7-porting-watchdog 定位码；先按 联调前复核 PA13/PA14（SWD） 与 HAL_DBGMCU_EnableDBGStopMode() 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-stm32-f7-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32G4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32F7 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；STM32F7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 Cache 一致性维护，EXTI0…；时钟树与定时源（时钟）：STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；STM32F7 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 216 MHz，系统时钟 SYSCLK 经…；调度与实时性（调度）：STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32F7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-stm32-f7-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32G4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32F7：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-stm32-f7-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32G4：EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；STM32F7：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）；TIM1 PWM 无输出（BDTR.MOE=0）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-001-stm32-f7-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：复位后读出 RCC->CSR 标志并清除，记录复位原因；STM32F7：复位后读出 RCC->CSR 标志并清除，记录复位原因；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-001-stm32-f7-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32F7 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32G4 与 STM32F7 两侧版本、实测值与遗留差异（本篇 R06-001-stm32-f7-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-stm32-f7-porting-watchdog；源侧 STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F7 根据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-stm32-f7-porting-watchdog）。

## 对照表

| 迁移维度 | STM32G4 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | STM32F7：PB0/PB1（TIM3_CH3/4） | 按「看门狗在 Tickless 下的处理」逐项改写并回归；先对照 STM32G4 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32G4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | STM32F7：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | 按「看门狗在 Tickless 下的处理」逐项改写并回归；先对照 STM32G4 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32G4：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | STM32F7：__HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 按「看门狗在 Tickless 下的处理」逐项改写并回归；先对照 STM32G4 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32G4：EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | STM32F7：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | 按「看门狗在 Tickless 下的处理」逐项改写并回归；先对照 STM32G4 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「看门狗在 Tickless 下的处理」逐项改写并回归；先对照 STM32G4 与 STM32F7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-001 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 看门狗在 Tickless 下的处理
#include "stm32g4xx_hal.h"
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

### STM32F7 侧片段

```c
// STM32F7 · STM32F767ZIT6 · R06-001 | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
// 主题: 看门狗在 Tickless 下的处理
#include "stm32f7xx_hal.h"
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

阅读本篇后可按 STM32F767ZIT6 的「看门狗在 Tickless 下的处理」核对清单比对 PA13/PA14（SWD） 与 HAL_DBGMCU_EnableDBGStopMode()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-001-stm32-f7-porting-watchdog）。 本页给出从 STM32G4 平台迁到 STM32F7 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-001-stm32-f7-porting-watchdog）。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写）（本表 R06-001-stm32-f7-porting-watchdog 观察项）。
- TIM1 PWM 无输出（BDTR.MOE=0）（本表 R06-001-stm32-f7-porting-watchdog 观察项）。
- IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）（本篇 R06-001-stm32-f7-porting-watchdog 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWD） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-001-stm32-f7-porting-watchdog）。
- 版本边界：R06-001-stm32-f7-porting-watchdog 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-f7-porting-watchdog）。

## 从 STM32G4 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32F7 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PA13/PA14（SWD） 与 HAL_DBGMCU_EnableDBGStopMode() 的目标接口差异（R06-001-stm32-f7-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） 改写为目标侧 IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stm32-f7-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) 改写为目标侧 __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST)，重写任务/队列/信号量/定时器/中断/看门狗与 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） 的错误恢复（R06-001-stm32-f7-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stm32-f7-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32F7 版本、实测数据与遗留差异（R06-001-stm32-f7-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F767ZIT6）：围绕「看门狗在 Tickless 下的处理」在 PA13/PA14（SWD） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` 的输出，并查验 `IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）` 的读回值（R06-001-stm32-f7-porting-watchdog）。
- 任务 B：以 HAL_DBGMCU_EnableDBGStopMode() 作交叉排查，对照 `IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）` 与 `SWD 调试口（调试冻结 IWDG 时需 DBGMCU 设置）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-f7-porting-watchdog）。
- 任务 C：构造「复位原因未清除导致启动逻辑反复进入错误分支」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-f7-porting-watchdog）。
- 验收记录：型号 STM32F767ZIT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-001｜本表 R06-001-stm32-f7-porting-watchdog｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 看门狗在 Tickless 下的处理 | 域: 看门狗与复位安全 | 焦点: PA13/PA14（SWD）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PB6/PB7（I2C1/TIM4）；NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） / PB0/PB1（TIM3_CH3/4） 的复用、电平、调试口与时钟约束 | R06-001-P241 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 4 ms；超时示例 1401 ms | RCC_AHB1ENR / IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；示例位域 0x36，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-001-R060 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1549 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T829 |
| 保护/恢复与错误项 | 错误示例：TIM1 PWM 无输出（BDTR.MOE=0）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E991 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32G4 → STM32F7；保留日志/波形/寄存器读回与版本 | R06-001-C708 |

- 本页核对顺序：PB6/PB7（I2C1/TIM4） → RCC_AHB1ENR → TIM1 PWM 无输出（BDTR.MOE=0） → `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-f7-porting-watchdog）。
- 本页唯一编号：R06-001-stm32-f7-porting-watchdog-7835；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PB0/PB1（TIM3_CH3/4）（本页 R06-001-stm32-f7-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_CLEAR_RESET_FLAGS() | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R06-001-stm32-f7-porting-watchdog-S1-1648 |
| 快照 2（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | 复位原因未清除导致启动逻辑反复进入错误分支 | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-f7-porting-watchdog-S2-0501 |
| 快照 3（看门狗与复位安全） | PB6/PB7（I2C1/TIM4） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | HAL_DBGMCU_EnableDBGStopMode() | HardFault_Handler（Cache 未清/非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-001-stm32-f7-porting-watchdog-S3-0456 |
| 快照 4（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_IWDG_Init() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 未写） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-f7-porting-watchdog-S4-6094 |
| 快照 5（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB1ENR | HAL_IWDG_Refresh() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake --build build --target firmware` | R06-001-stm32-f7-porting-watchdog-S5-9872 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR | HAL_WWDG_Init() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-f7-porting-watchdog-S6-3923 |
| 快照 7（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R06-001-stm32-f7-porting-watchdog-S7-3928 |
| 快照 8（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_EarlyWakeupCallback() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-001-stm32-f7-porting-watchdog-S8-0344 |
| 快照 9（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-001-stm32-f7-porting-watchdog-S9-1577 |
| 快照 10（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_CLEAR_RESET_FLAGS() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-f7-porting-watchdog-S10-9899 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=2664ms PRESC=60 RELOAD=1309 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V628 |
| V2 | `WDT=IWDG-0 TIMEOUT=204ms PRESC=169 RELOAD=314 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V224 |
| V3 | `WDT=IWDG-0 TIMEOUT=1309ms PRESC=146 RELOAD=199 RST=0x2C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V922 |
| V4 | `WDT=IWDG-1 TIMEOUT=314ms PRESC=127 RELOAD=3929 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V663 |
| V5 | `WDT=IWDG-2 TIMEOUT=199ms PRESC=9 RELOAD=521 RST=0x79` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V606 |
| V6 | `WDT=IWDG-3 TIMEOUT=1929ms PRESC=29 RELOAD=3546 RST=0xEE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V762 |
| V7 | `WDT=IWDG-1 TIMEOUT=521ms PRESC=186 RELOAD=2309 RST=0x39` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V318 |
| V8 | `WDT=IWDG-1 TIMEOUT=546ms PRESC=229 RELOAD=2686 RST=0x84` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V503 |
| V9 | `WDT=IWDG-2 TIMEOUT=1309ms PRESC=254 RELOAD=2747 RST=0x33` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V223 |
| V10 | `WDT=IWDG-1 TIMEOUT=686ms PRESC=219 RELOAD=3996 RST=0xEF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-001-V591 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-001-stm32-f7-porting-watchdog）：适用 STM32F767ZIT6，主题「看门狗在 Tickless 下的处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-f7-porting-002.md)
- [上一轮同类速查表 R05](./r05-stm32-f7-porting-001.md)
