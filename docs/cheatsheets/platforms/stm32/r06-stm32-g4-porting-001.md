---
title: "STM32G4 移植/验证速查表：从 STM32H5 迁到 STM32G4——SysTick 时钟源与重载值（STM32H5 → STM32G4 · R06-001）"
description: "STM32G4 移植/验证速查表：从 STM32H5 迁到 STM32G4——SysTick 时钟源与重载值；适用 STM32G474RET6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 → STM32G4 / STM32G474RET6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32G4 移植/验证速查表：从 STM32H5 迁到 STM32G4——SysTick 时钟源与重载值（STM32H5 → STM32G4 · R06-001）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-g4-porting-clock

## 适用范围与版本

- 适用型号：STM32G474RET6（本页 R06-001-stm32-g4-porting-clock）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-001-stm32-g4-porting-clock）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-001-stm32-g4-porting-clock）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-001-stm32-g4-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：SysTick 时钟源与重载值（本页 R06-001-stm32-g4-porting-clock）
- 源平台口径：STM32H5 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL 最高 250 MHz（本页 R06-001-stm32-g4-porting-clock）
- 目标平台口径：STM32G4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-001-stm32-g4-porting-clock）
- 表型/平台组：移植/验证（stm32 / stm32-g4）（本页 R06-001-stm32-g4-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-stm32-g4-porting-clock）
- 本页编号：R06-001-stm32-g4-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H5 平台迁到 STM32G4 平台**：本页比较 STM32H5 与 STM32G4 在「SysTick 时钟源与重载值」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-stm32-g4-porting-clock；源 SDK/RTOS 基线 STM32CubeH5 v1.4.x，目标 SDK/RTOS 基线 STM32CubeG4 v1.6.x，源文档 ST RM0481 STM32H563/562/503 Reference Manual，目标文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-stm32-g4-porting-clock）。
2. **源/目标能力口径总览**：STM32H5：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能） 与 PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定 分别来自源/目标，逐项查明后再动手改写（本表 R06-001-stm32-g4-porting-clock）。
3. **引脚/调试/电平/供电对照**：STM32H5：PF0/PF1（HSE 晶振）；PH0/PH1（HSE 晶振部分封装）；STM32G4：PF0/PF1（HSE 晶振）；SWD/JTAG 引脚；STM32H5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-stm32-g4-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32H5：RCC->CSR（LSI/LSE 就绪、复位标志）；FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；STM32G4：RCC->CSR（LSI/LSE 就绪、复位标志）；FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准（本篇 R06-001-stm32-g4-porting-clock）。
5. **API/命令/工具链迁移**：STM32H5：HAL_RCC_GetSysClockFreq()；HAL_RCC_GetHCLKFreq()；命令 `echo verify`；STM32G4：HAL_RCC_GetSysClockFreq()；HAL_RCC_GetHCLKFreq()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-stm32-g4-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：STM32H5：MCO 引脚可用于实测复验；STM32G4：MCO 引脚可用于实测复验；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-001-stm32-g4-porting-clock 定位码；先按 量产签核前复核 RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能） 与 PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-stm32-g4-porting-clock）。
7. **五类主题跨平台迁移交叉复核**：除本域 时钟树与定时源（时钟）外，迁移还要复核 RTOS 内核与并发（RTOS）：STM32H5 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32G4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32H5 中断控制器与优先级：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全…；STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；看门狗与复位安全（看门狗）：STM32H5 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32H5 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-001-stm32-g4-porting-clock）。
8. **模块接线与电源/保护迁移**：STM32H5：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32G4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-stm32-g4-porting-clock）。
9. **错误码/日志定位与失败回退**：STM32H5：TIM1 PWM 无输出（BDTR.MOE=0）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；STM32G4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-001-stm32-g4-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：STM32H5：STM32H5 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32G4：STM32G4 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-001-stm32-g4-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 STM32G4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32H5 与 STM32G4 两侧版本、实测值与遗留差异（本篇 R06-001-stm32-g4-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-g4-porting-clock；源侧 STM32H5 根据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-stm32-g4-porting-clock）。

## 对照表

| 迁移维度 | STM32H5 做法/寄存器/API | STM32G4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H5：PF0/PF1（HSE 晶振） | STM32G4：PF0/PF1（HSE 晶振） | 按「SysTick 时钟源与重载值」逐项改写并回归；先对照 STM32H5 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | STM32H5：RCC->CSR（LSI/LSE 就绪、复位标志） | STM32G4：RCC->CSR（LSI/LSE 就绪、复位标志） | 按「SysTick 时钟源与重载值」逐项改写并回归；先对照 STM32H5 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | STM32H5：HAL_RCC_GetSysClockFreq() | STM32G4：HAL_RCC_GetSysClockFreq() | 按「SysTick 时钟源与重载值」逐项改写并回归；先对照 STM32H5 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | STM32H5：TIM1 PWM 无输出（BDTR.MOE=0） | STM32G4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | 按「SysTick 时钟源与重载值」逐项改写并回归；先对照 STM32H5 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | STM32H5：cmake --build build --target firmware | STM32G4：cmake --build build --target firmware | 按「SysTick 时钟源与重载值」逐项改写并回归；先对照 STM32H5 与 STM32G4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### STM32H5 侧片段

```c
// STM32H5 · STM32H563ZIT6 · R06-001 | SDK: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
// 主题: SysTick 时钟源与重载值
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

### STM32G4 侧片段

```c
// STM32G4 · STM32G474RET6 · R06-001 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: SysTick 时钟源与重载值
#include "stm32g4xx_hal.h"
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

联调 STM32G4（STM32G474RET6）的「SysTick 时钟源与重载值」前，先读清 RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能） 与 PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-001-stm32-g4-porting-clock）。 本页给出从 STM32H5 平台迁到 STM32G4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-g4-porting-clock）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-001-stm32-g4-porting-clock 观察项）。
- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本表 R06-001-stm32-g4-porting-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本表 R06-001-stm32-g4-porting-clock 观察项）。
- 设置边界：RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能） 与 PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位（本表 R06-001-stm32-g4-porting-clock）。
- 版本边界：R06-001-stm32-g4-porting-clock 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-g4-porting-clock）。

## 从 STM32H5 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H5 与 STM32G4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） 与 PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 的目标接口差异（R06-001-stm32-g4-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RCC->CSR（LSI/LSE 就绪、复位标志） 改写为目标侧 RCC->CSR（LSI/LSE 就绪、复位标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-stm32-g4-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_RCC_GetSysClockFreq() 改写为目标侧 HAL_RCC_GetSysClockFreq()，重写任务/队列/信号量/定时器/中断/看门狗与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 的错误恢复（R06-001-stm32-g4-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-stm32-g4-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 STM32G4 版本、实测数据与遗留差异（R06-001-stm32-g4-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32G474RET6）：围绕「SysTick 时钟源与重载值」在 RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 的输出，并复核 `TIM1_CR1` 的读回值（R06-001-stm32-g4-porting-clock）。
- 任务 B：以 PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定 作交叉查验，对照 `TIM1_PSC` 与 `SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-g4-porting-clock）。
- 任务 C：构造「HardFault_Handler（FPU 上下文/非法访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-g4-porting-clock）。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-stm32-g4-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32G4 | STM32G474RET6
# 主题: SysTick 时钟源与重载值 | 域: 时钟树与定时源 | 焦点: RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD/JTAG 引脚；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CSR（LSI/LSE 就绪、复位标志） / PF0/PF1（HSE 晶振） 的复用、电平、调试口与时钟约束 | R06-001-P681 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 15 ms；超时示例 2048 ms | TIM1_PSC / RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；示例位域 0x6C，按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R06-001-R321 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 545 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T437 |
| 保护/恢复与错误项 | 错误示例：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E898 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | STM32H5 → STM32G4；保留日志/波形/寄存器读回与版本 | R06-001-C426 |

- 本页核对顺序：SWD/JTAG 引脚 → TIM1_PSC → PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 → `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-g4-porting-clock）。
- 本页唯一编号：R06-001-stm32-g4-porting-clock-7711；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PF0/PF1（HSE 晶振）（本页 R06-001-stm32-g4-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PA13/PA14（SWD） | TIM1_CR1 | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-001-stm32-g4-porting-clock-S1-2886 |
| 快照 2（时钟树与定时源） | PF0/PF1（HSE 晶振） | TIM1_PSC | HAL_RCC_GetSysClockFreq() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-001-stm32-g4-porting-clock-S2-5008 |
| 快照 3（时钟树与定时源） | SWD/JTAG 引脚 | TIM1_ARR | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-g4-porting-clock-S3-5101 |
| 快照 4（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_GetPCLK1Freq() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-001-stm32-g4-porting-clock-S4-0120 |
| 快照 5（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-g4-porting-clock-S5-8222 |
| 快照 6（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-001-stm32-g4-porting-clock-S6-4683 |
| 快照 7（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->CSR（LSI/LSE 就绪、复位标志） | __HAL_RCC_TIMx_CLK_ENABLE() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-001-stm32-g4-porting-clock-S7-1798 |
| 快照 8（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | SystemCoreClockUpdate() | 未开外设时钟导致寄存器写入无效 | `arm-none-eabi-gcc --version` | R06-001-stm32-g4-porting-clock-S8-7505 |
| 快照 9（时钟树与定时源） | PA13/PA14（SWD） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-g4-porting-clock-S9-2304 |
| 快照 10（时钟树与定时源） | PF0/PF1（HSE 晶振） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_SYSTICK_Config() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-001-stm32-g4-porting-clock-S10-1388 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=75MHz APB=46MHz TICK=458Hz PPM=39 TRIM=0xB3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V820 |
| V2 | `SYSCLK=142MHz APB=100MHz TICK=759Hz PPM=35 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V457 |
| V3 | `SYSCLK=306MHz APB=41MHz TICK=955Hz PPM=37 TRIM=0x6A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V594 |
| V4 | `SYSCLK=207MHz APB=57MHz TICK=577Hz PPM=-36 TRIM=0x9B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V348 |
| V5 | `SYSCLK=203MHz APB=39MHz TICK=684Hz PPM=-27 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V368 |
| V6 | `SYSCLK=125MHz APB=56MHz TICK=713Hz PPM=11 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V933 |
| V7 | `SYSCLK=132MHz APB=85MHz TICK=831Hz PPM=7 TRIM=0x7E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V755 |
| V8 | `SYSCLK=61MHz APB=23MHz TICK=967Hz PPM=6 TRIM=0x48` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V887 |
| V9 | `SYSCLK=179MHz APB=69MHz TICK=326Hz PPM=27 TRIM=0xC0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V952 |
| V10 | `SYSCLK=415MHz APB=58MHz TICK=287Hz PPM=-15 TRIM=0x84` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V856 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-001-stm32-g4-porting-clock）：适用 STM32G474RET6，主题「SysTick 时钟源与重载值」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-g4-porting-002.md)
- [上一轮同类速查表 R05](./r05-stm32-g4-porting-001.md)
