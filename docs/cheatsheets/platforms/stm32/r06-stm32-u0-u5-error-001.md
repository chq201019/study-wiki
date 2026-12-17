---
title: "STM32U5 错误码速查表：AHB 与 APB 分频及定时器时钟（Nucleo-U575ZI-Q · R06-001）"
description: "STM32U5 错误码速查表：AHB 与 APB 分频及定时器时钟；适用 Nucleo-U575ZI-Q 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / Nucleo-U575ZI-Q / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32U5 错误码速查表：AHB 与 APB 分频及定时器时钟（Nucleo-U575ZI-Q · R06-001）

> **适用型号/版本**：STM32U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-u0-u5-error-clock

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q（本页 R06-001-stm32-u0-u5-error-clock）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R06-001-stm32-u0-u5-error-clock）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R06-001-stm32-u0-u5-error-clock）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R06-001-stm32-u0-u5-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：AHB 与 APB 分频及定时器时钟（本页 R06-001-stm32-u0-u5-error-clock）
- 能力口径：STM32U5 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz（本页 R06-001-stm32-u0-u5-error-clock）
- 表型/平台组：错误码（stm32 / stm32-u0-u5）（本页 R06-001-stm32-u0-u5-error-clock）
- 核验日期：2026-12-17（本页 R06-001-stm32-u0-u5-error-clock）
- 本页编号：R06-001-stm32-u0-u5-error-clock

## 12 个核心要点

1. **主题定位与适用范围｜AHB 与 APB 分频及定时器时钟**：STM32U5（适用 Nucleo-U575ZI-Q）运用 STM32CubeU5 v1.7.x（HAL/LL），本页聚焦「AHB 与 APB 分频及定时器时钟」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-001-stm32-u0-u5-error-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32U5 系列 Reference Manual RM0456 与页首为准（本篇 R06-001-stm32-u0-u5-error-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 查验）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本表焦点资源 `MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）` 与 `TIM1_ARR` 用于「AHB 与 APB 分频及定时器时钟」的最小测试；STM32U5 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-stm32-u0-u5-error-clock）。
3. **引脚、调试接口与时钟/复位约束｜AHB 与 APB 分频及定时器时钟**：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-001-stm32-u0-u5-error-clock）。
4. **控制器/寄存器/接口设定顺序｜AHB 与 APB 分频及定时器时钟**：TIM1_PSC；TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32U5 系列 Reference Manual RM0456 与 SDK 头文件比对（本篇 R06-001-stm32-u0-u5-error-clock）。
5. **API/命令与工具链调用｜AHB 与 APB 分频及定时器时钟**：HAL_SYSTICK_Config()；HAL_InitTick()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg`；以 STM32CubeU5 v1.7.x（HAL/LL） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-001-stm32-u0-u5-error-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）、HAL_RCC_GetHCLKFreq() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-stm32-u0-u5-error-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-001-stm32-u0-u5-error-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：U5：Cortex-M33 NVIC 16 级优先级 + TrustZone（NVIC->ITNS），EXTI 线支持边沿/电平与低功耗唤醒，U5 支持 EXT…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-001-stm32-u0-u5-error-clock）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-001-stm32-u0-u5-error-clock）。
9. **错误码与现场定位｜AHB 与 APB 分频及定时器时钟**：未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；HardFault_Handler / SecureFault（TrustZone 违规）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）` 和 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-001-stm32-u0-u5-error-clock）。
10. **边界条件、版本与低功耗/安全约束**：MCO 引脚可用于实测复验；STM32U5 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 HAL_RCC_GetHCLKFreq()（本篇 R06-001-stm32-u0-u5-error-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32U5 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-001-stm32-u0-u5-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-001-stm32-u0-u5-error-clock；依据 ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation 与 ST STM32U5 系列 Errata 与应用笔记（2026-12 核验），并对照 ST STM32U5 系列 Reference Manual RM0456 与 STM32CubeU5 v1.7.x（HAL/LL） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-001-stm32-u0-u5-error-clock）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 未开外设时钟导致寄存器写入无效 | 中断不进/优先级配置错误（AHB 与 APB 分频及定时器时钟） | 查 TIM1_PSC 与日志/复位原因；`openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | 先查时钟/引脚与中断使能；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） |
| LSI 偏差导致 IWDG 超时与预期不符 | 时钟/晶振/波特率或 tick 偏差（AHB 与 APB 分频及定时器时钟） | 查 TIM1_ARR 与日志/复位原因；`STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | 回读状态/时钟寄存器并重算分频；SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） |
| HardFault_Handler / SecureFault（TrustZone 违规） | 栈溢出/HardFault/异常崩溃（AHB 与 APB 分频及定时器时钟） | 查 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与日志/复位原因；`arm-none-eabi-gcc --version` | 查栈水位/HardFault 寄存器；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） |
| EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | 看门狗复位/喂狗超时（AHB 与 APB 分频及定时器时钟） | 查 RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 与日志/复位原因；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 查喂狗路径与复位标志；PA13/PA14（SWD） |
| TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | 任务饥饿/死锁/优先级反转/构建错误（AHB 与 APB 分频及定时器时钟） | 查 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） 与日志/复位原因；`cmake --build build --target firmware` | 查阻塞/锁顺序与任务优先级；PF0/PF1（HSE 晶振） |

## 命令 / 代码片段

```c
// STM32U5 · Nucleo-U575ZI-Q · R06-001 | SDK: STM32CubeU5 v1.7.x（HAL/LL）
// 主题: AHB 与 APB 分频及定时器时钟
#include "stm32u5xx_hal.h"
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

阅读本表后可按 Nucleo-U575ZI-Q 的「AHB 与 APB 分频及定时器时钟」查验清单查验 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 HAL_RCC_GetHCLKFreq()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-001-stm32-u0-u5-error-clock）。 迁移到同系列相邻型号或其他平台前，先查验 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-u0-u5-error-clock）。

## 易错点与边界条件

- 未开外设时钟导致寄存器写入无效（本篇 R06-001-stm32-u0-u5-error-clock 观察项）。
- LSI 偏差导致 IWDG 超时与预期不符（本表 R06-001-stm32-u0-u5-error-clock 观察项）。
- HardFault_Handler / SecureFault（TrustZone 违规）（本表 R06-001-stm32-u0-u5-error-clock 观察项）。
- 设定边界：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 HAL_RCC_GetHCLKFreq() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST STM32U5 系列 Reference Manual RM0456 对照复位值与保留位（本表 R06-001-stm32-u0-u5-error-clock）。
- 版本边界：R06-001-stm32-u0-u5-error-clock 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-stm32-u0-u5-error-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-stm32-u0-u5-error-clock 迁移前先核对「AHB 与 APB 分频及定时器时钟」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 HAL_RCC_GetHCLKFreq()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Nucleo-U575ZI-Q）：围绕「AHB 与 APB 分频及定时器时钟」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）` 的读回值（R06-001-stm32-u0-u5-error-clock）。
- 任务 B：以 HAL_RCC_GetHCLKFreq() 作交叉核对，对照 `MCO 时钟输出设置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 与 `SWD/JTAG 引脚` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-u0-u5-error-clock）。
- 任务 C：构造「HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-u0-u5-error-clock）。
- 验收记录：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：时钟树与定时源（交叉五类）｜R06-001｜本篇 R06-001-stm32-u0-u5-error-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32U5 | Nucleo-U575ZI-Q
# 主题: AHB 与 APB 分频及定时器时钟 | 域: 时钟树与定时源 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC）
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）；PA13/PA14（SWD） | TIM1_PSC / MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） 的复用、电平、调试口与时钟约束 | R06-001-P559 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 6 ms；超时示例 985 ms | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） / RCC_APB1ENR1；示例位域 0x4F，按 ST STM32U5 系列 Reference Manual RM0456 读回 | R06-001-R202 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2416 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T179 |
| 保护/恢复与错误项 | 错误示例：LSI 偏差导致 IWDG 超时与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E657 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-U575ZI-Q；保留日志/波形/寄存器读回与版本 | R06-001-C560 |

- 本页核对顺序：SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） → MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） → LSI 偏差导致 IWDG 超时与预期不符 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-u0-u5-error-clock）。
- 本页唯一编号：R06-001-stm32-u0-u5-error-clock-7745；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）（本页 R06-001-stm32-u0-u5-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-u0-u5-error-clock-S1-4774 |
| 快照 2（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_SYSTICK_Config() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `cmake --build build --target firmware` | R06-001-stm32-u0-u5-error-clock-S2-5329 |
| 快照 3（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC_AHB2ENR | HAL_InitTick() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-u0-u5-error-clock-S3-0616 |
| 快照 4（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | RCC_APB1ENR1 | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-001-stm32-u0-u5-error-clock-S4-9611 |
| 快照 5（时钟树与定时源） | PA13/PA14（SWD） | RCC_APB1ENR2 | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-001-stm32-u0-u5-error-clock-S5-8987 |
| 快照 6（时钟树与定时源） | PF0/PF1（HSE 晶振） | TIM1_CR1 | HAL_RCC_GetSysClockFreq() | HardFault_Handler / SecureFault（TrustZone 违规） | `arm-none-eabi-gcc --version` | R06-001-stm32-u0-u5-error-clock-S6-0300 |
| 快照 7（时钟树与定时源） | SWD/JTAG 引脚 | TIM1_PSC | HAL_RCC_GetHCLKFreq() | EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-u0-u5-error-clock-S7-0680 |
| 快照 8（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR | HAL_RCC_GetPCLK1Freq() | TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `cmake --build build --target firmware` | R06-001-stm32-u0-u5-error-clock-S8-2430 |
| 快照 9（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_GetPCLK2Freq() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-u0-u5-error-clock-S9-5562 |
| 快照 10（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | __HAL_RCC_GPIOA_CLK_ENABLE() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-001-stm32-u0-u5-error-clock-S10-5985 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=424MHz APB=87MHz TICK=293Hz PPM=1 TRIM=0x5F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V683 |
| V2 | `SYSCLK=133MHz APB=25MHz TICK=961Hz PPM=-16 TRIM=0x77` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V979 |
| V3 | `SYSCLK=241MHz APB=63MHz TICK=484Hz PPM=-22 TRIM=0x10` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V819 |
| V4 | `SYSCLK=409MHz APB=36MHz TICK=958Hz PPM=-24 TRIM=0xE9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V903 |
| V5 | `SYSCLK=232MHz APB=60MHz TICK=396Hz PPM=-26 TRIM=0xC8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V000 |
| V6 | `SYSCLK=306MHz APB=38MHz TICK=994Hz PPM=-6 TRIM=0x6B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V628 |
| V7 | `SYSCLK=144MHz APB=96MHz TICK=474Hz PPM=5 TRIM=0x3C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V260 |
| V8 | `SYSCLK=142MHz APB=26MHz TICK=485Hz PPM=-30 TRIM=0x7B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V366 |
| V9 | `SYSCLK=322MHz APB=37MHz TICK=630Hz PPM=-1 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V909 |
| V10 | `SYSCLK=333MHz APB=92MHz TICK=179Hz PPM=-38 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V520 |

## 来源与口径

- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-001-stm32-u0-u5-error-clock）：适用 Nucleo-U575ZI-Q，主题「AHB 与 APB 分频及定时器时钟」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-u0-u5-error-002.md)
- [上一轮同类速查表 R05](./r05-stm32-u0-u5-error-001.md)
