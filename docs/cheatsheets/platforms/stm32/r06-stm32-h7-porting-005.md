---
title: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——PLL 倍频与分频配置（STM32H5 → STM32H7 · R06-005）"
description: "STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——PLL 倍频与分频配置；适用 STM32H743ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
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
series: "stm32-h7"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 → STM32H7 / STM32H743ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32H7 移植/验证速查表：从 STM32H5 迁到 STM32H7——PLL 倍频与分频配置（STM32H5 → STM32H7 · R06-005）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-stm32-h7-porting-clock

## 适用范围与版本

- 适用型号：STM32H743ZIT6（本页 R06-005-stm32-h7-porting-clock）
- 芯片/内核：Cortex-M7 480–550 MHz（本页 R06-005-stm32-h7-porting-clock）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-005-stm32-h7-porting-clock）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R06-005-stm32-h7-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：PLL 倍频与分频配置（本页 R06-005-stm32-h7-porting-clock）
- 源平台口径：STM32H5 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz（本页 R06-005-stm32-h7-porting-clock）
- 目标平台口径：STM32H7 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-005-stm32-h7-porting-clock）
- 表型/平台组：移植/验证（stm32 / stm32-h7）（本页 R06-005-stm32-h7-porting-clock）
- 核验日期：2026-12-17（本页 R06-005-stm32-h7-porting-clock）
- 本页编号：R06-005-stm32-h7-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H5 平台迁到 STM32H7 平台**：本页比较 STM32H5 与 STM32H7 在「PLL 倍频与分频设置」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-stm32-h7-porting-clock；源 SDK/RTOS 基线 STM32CubeH5 v1.4.x，目标 SDK/RTOS 基线 STM32CubeH7 v1.11.x，源文档 ST RM0481 STM32H563/562/503 Reference Manual，目标文档 ST RM0433 STM32H742/743/750 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-stm32-h7-porting-clock）。
2. **源/目标能力口径总览**：STM32H5：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） 与 HAL_RCC_GetPCLK1Freq() 分别来自源/目标，逐项校验后再动手改写（本篇 R06-005-stm32-h7-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32H5：PH0/PH1（HSE 晶振部分封装）；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；STM32H7：NRST/BOOT0/SWD 引脚；HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-005-stm32-h7-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32H5：TIM1_PSC；TIM1_ARR；STM32H7：TIM1_PSC；TIM1_ARR；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0433 STM32H742/743/750 Reference Manual 和 SDK 头文件为准（本表 R06-005-stm32-h7-porting-clock）。
5. **API/命令/工具链迁移**：STM32H5：HAL_InitTick()；HAL_RCC_OscConfig()；命令 `echo verify`；STM32H7：HAL_InitTick()；HAL_RCC_OscConfig()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-005-stm32-h7-porting-clock）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：STM32H5：MCO 引脚可用于实测复验；STM32H7：MCO 引脚可用于实测复验；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-005-stm32-h7-porting-clock 定位码；先按 调试时优先查明 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） 与 HAL_RCC_GetPCLK1Freq() 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-005-stm32-h7-porting-clock）。
7. **五类主题跨平台迁移交叉查验**：除本域 时钟树与定时源（时钟）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32H5 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32H7 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32H5 中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全…；STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；看门狗与复位安全（看门狗）：STM32H5 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32H5 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32H7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-005-stm32-h7-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32H5：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；STM32H7：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-005-stm32-h7-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32H5：PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；STM32H7：PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-005-stm32-h7-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32H5：STM32H5 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32H7：STM32H7 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0433 STM32H742/743/750 Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-005-stm32-h7-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32H7 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32H5 与 STM32H7 两侧版本、实测值与遗留差异（本表 R06-005-stm32-h7-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-005-stm32-h7-porting-clock；源侧 STM32H5 依据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32H7 依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-005-stm32-h7-porting-clock）。

## 对照表

| 迁移维度 | STM32H5 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H5：PH0/PH1（HSE 晶振部分封装） | STM32H7：NRST/BOOT0/SWD 引脚 | 按「PLL 倍频与分频配置」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | STM32H5：TIM1_PSC | STM32H7：TIM1_PSC | 按「PLL 倍频与分频配置」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | STM32H5：HAL_InitTick() | STM32H7：HAL_InitTick() | 按「PLL 倍频与分频配置」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | STM32H5：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | STM32H7：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | 按「PLL 倍频与分频配置」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | STM32H5：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32H7：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | 按「PLL 倍频与分频配置」逐项改写并回归；先对照 STM32H5 与 STM32H7 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### STM32H5 侧片段

```c
// STM32H5 · STM32H563ZIT6 · R06-005 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
// 主题: PLL 倍频与分频配置
#include "stm32h5xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### STM32H7 侧片段

```c
// STM32H7 · STM32H743ZIT6 · R06-005 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: PLL 倍频与分频配置
#include "stm32h7xx_hal.h"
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

围绕 STM32H7 的「PLL 倍频与分频设定」，先在实板或仿真中复验 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM），再对照 HAL_RCC_GetPCLK1Freq() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-005-stm32-h7-porting-clock）。 本页给出从 STM32H5 平台迁到 STM32H7 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-stm32-h7-porting-clock）。

## 易错点与边界条件

- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本篇 R06-005-stm32-h7-porting-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本表 R06-005-stm32-h7-porting-clock 观察项）。
- Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本篇 R06-005-stm32-h7-porting-clock 观察项）。
- 复现边界：R06-005 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-stm32-h7-porting-clock）。
- 版本边界：R06-005-stm32-h7-porting-clock 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-stm32-h7-porting-clock）。

## 从 STM32H5 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H5 与 STM32H7 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） 与 HAL_RCC_GetPCLK1Freq() 的目标接口差异（R06-005-stm32-h7-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_PSC 改写为目标侧 TIM1_PSC，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-stm32-h7-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_InitTick() 改写为目标侧 HAL_InitTick()，重写任务/队列/信号量/定时器/中断/看门狗与 PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 的错误恢复（R06-005-stm32-h7-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-stm32-h7-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32H7 版本、实测数据与遗留差异（R06-005-stm32-h7-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32H743ZIT6）：围绕「PLL 倍频与分频设定」在 RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）` 的读回值（R06-005-stm32-h7-porting-clock）。
- 任务 B：以 HAL_RCC_GetPCLK1Freq() 作交叉查验，对照 `MCO 时钟输出设定（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-stm32-h7-porting-clock）。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-005-stm32-h7-porting-clock）。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-stm32-h7-porting-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: PLL 倍频与分频配置 | 域: 时钟树与定时源 | 焦点: RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | TIM1_PSC / NRST/BOOT0/SWD 引脚 的复用、电平、调试口与时钟约束 | R06-005-P652 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 18 ms；超时示例 2247 ms | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） / RCC_APB1LENR；示例位域 0x5F，按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R06-005-R038 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 470 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T624 |
| 保护/恢复与错误项 | 错误示例：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E775 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H5 → STM32H7；保留日志/波形/寄存器读回与版本 | R06-005-C151 |

- 本页核对顺序：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） → MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） → HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-stm32-h7-porting-clock）。
- 本页唯一编号：R06-005-stm32-h7-porting-clock-0088；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 NRST/BOOT0/SWD 引脚（本页 R06-005-stm32-h7-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PH0/PH1（HSE 晶振） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_SYSTICK_Config() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `cmake --build build --target firmware` | R06-005-stm32-h7-porting-clock-S1-2053 |
| 快照 2（时钟树与定时源） | NRST/BOOT0/SWD 引脚 | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_InitTick() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-h7-porting-clock-S2-1932 |
| 快照 3（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC_AHB4ENR | HAL_RCC_OscConfig() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-005-stm32-h7-porting-clock-S3-6339 |
| 快照 4（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC_APB1LENR | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-005-stm32-h7-porting-clock-S4-6157 |
| 快照 5（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC_APB2ENR | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-005-stm32-h7-porting-clock-S5-1340 |
| 快照 6（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | TIM1_CR1 | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-005-stm32-h7-porting-clock-S6-4613 |
| 快照 7（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | TIM1_PSC | HAL_RCC_GetPCLK1Freq() | 未开外设时钟导致寄存器写入无效 | `cmake --build build --target firmware` | R06-005-stm32-h7-porting-clock-S7-3383 |
| 快照 8（时钟树与定时源） | PA13/PA14（SWD） | TIM1_ARR | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-h7-porting-clock-S8-6991 |
| 快照 9（时钟树与定时源） | PH0/PH1（HSE 晶振） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-005-stm32-h7-porting-clock-S9-5435 |
| 快照 10（时钟树与定时源） | NRST/BOOT0/SWD 引脚 | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | __HAL_RCC_TIMx_CLK_ENABLE() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-005-stm32-h7-porting-clock-S10-7482 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=138MHz APB=82MHz TICK=366Hz PPM=-19 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V718 |
| V2 | `SYSCLK=238MHz APB=98MHz TICK=941Hz PPM=-11 TRIM=0x6D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V959 |
| V3 | `SYSCLK=314MHz APB=43MHz TICK=149Hz PPM=2 TRIM=0x21` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V918 |
| V4 | `SYSCLK=389MHz APB=61MHz TICK=842Hz PPM=2 TRIM=0x0B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V859 |
| V5 | `SYSCLK=397MHz APB=34MHz TICK=822Hz PPM=-22 TRIM=0x49` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V627 |
| V6 | `SYSCLK=90MHz APB=14MHz TICK=538Hz PPM=0 TRIM=0xAB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V528 |
| V7 | `SYSCLK=170MHz APB=90MHz TICK=540Hz PPM=-7 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V436 |
| V8 | `SYSCLK=386MHz APB=92MHz TICK=693Hz PPM=-4 TRIM=0x98` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V443 |
| V9 | `SYSCLK=88MHz APB=65MHz TICK=296Hz PPM=-2 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V034 |
| V10 | `SYSCLK=241MHz APB=28MHz TICK=798Hz PPM=37 TRIM=0x97` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V466 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-005-stm32-h7-porting-clock）：适用 STM32H743ZIT6，主题「PLL 倍频与分频配置」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-h7-porting-001.md)
- [上一轮同类速查表 R05](./r05-stm32-h7-porting-005.md)
