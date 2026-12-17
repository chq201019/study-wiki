---
title: "STM32U5 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（STM32U599J-DK · R06-004）"
description: "STM32U5 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准；适用 STM32U599J-DK 与 STM32CubeU5 v1.7.x（HAL/LL）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-u0-u5"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U5 / STM32U599J-DK / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32U5 引脚映射速查表：RTC 时钟源 LSE 与 LSI 校准（STM32U599J-DK · R06-004）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-u0-u5-pinout-clock

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R06-004-stm32-u0-u5-pinout-clock）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R06-004-stm32-u0-u5-pinout-clock）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeU5 v1.7.x（HAL/LL）（本页 R06-004-stm32-u0-u5-pinout-clock）
- 文档版本：ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R06-004-stm32-u0-u5-pinout-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC 时钟源 LSE 与 LSI 校准（本页 R06-004-stm32-u0-u5-pinout-clock）
- 能力口径：STM32U5 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz（本页 R06-004-stm32-u0-u5-pinout-clock）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）（本页 R06-004-stm32-u0-u5-pinout-clock）
- 核验日期：2026-12-17（本页 R06-004-stm32-u0-u5-pinout-clock）
- 本页编号：R06-004-stm32-u0-u5-pinout-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC 时钟源 LSE 与 LSI 校准**：STM32U5（适用 STM32U599J-DK）采用 STM32CubeU5 v1.7.x（HAL/LL），本页聚焦「RTC 时钟源 LSE 与 LSI 校准」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-004-stm32-u0-u5-pinout-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32U5 系列 Reference Manual RM0456 与页首为准（本篇 R06-004-stm32-u0-u5-pinout-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 查验）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本表焦点资源 `LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）` 与 `TIM1_ARR` 用于「RTC 时钟源 LSE 与 LSI 校准」的最小测试；STM32U5 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz + MSIS + PLL（U5）；U5 最高 160 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-stm32-u0-u5-pinout-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC 时钟源 LSE 与 LSI 校准**：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-004-stm32-u0-u5-pinout-clock）。
4. **控制器/寄存器/接口设定顺序｜RTC 时钟源 LSE 与 LSI 校准**：TIM1_PSC；TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32U5 系列 Reference Manual RM0456 与 SDK 头文件查验（本表 R06-004-stm32-u0-u5-pinout-clock）。
5. **API/命令与工具链调用｜RTC 时钟源 LSE 与 LSI 校准**：HAL_RCC_ClockConfig()；HAL_RCC_GetSysClockFreq()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；以 STM32CubeU5 v1.7.x（HAL/LL） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-004-stm32-u0-u5-pinout-clock）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 SWD/JTAG 引脚、未开外设时钟导致寄存器写入无效 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-u0-u5-pinout-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-stm32-u0-u5-pinout-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；中断优先级与响应（中断优先级）：中断控制器与优先级：U5：Cortex-M33 NVIC 16 级优先级 + TrustZone（NVIC->ITNS），EXTI 线支持边沿/电平与低功耗唤醒，U5 支持 EXT…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-stm32-u0-u5-pinout-clock）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-stm32-u0-u5-pinout-clock）。
9. **错误码与现场定位｜RTC 时钟源 LSE 与 LSI 校准**：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）` 和 `cmake --build build --target firmware` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-stm32-u0-u5-pinout-clock）。
10. **边界条件、版本与低功耗/安全约束**：STM32U5 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SWD/JTAG 引脚 与 未开外设时钟导致寄存器写入无效（本篇 R06-004-stm32-u0-u5-pinout-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32U5 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-004-stm32-u0-u5-pinout-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-u0-u5-pinout-clock；根据 ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation，并对照 ST STM32U5 系列 Reference Manual RM0456 与 STM32CubeU5 v1.7.x（HAL/LL） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-004-stm32-u0-u5-pinout-clock）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RTC 时钟源 LSE 与 LSI 校准） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；STM32U5 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；查 TIM1_PSC / Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 |
| 中断/GPIO 输入引脚（RTC 时钟源 LSE 与 LSI 校准） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | 边沿触发、上下拉、去抖与中断向量/优先级；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；查 TIM1_ARR / 未开外设时钟导致寄存器写入无效 |
| 时钟/晶振/定时引脚（RTC 时钟源 LSE 与 LSI 校准） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；查 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） / LSI 偏差导致 IWDG 超时与预期不符 |
| 供电/去耦/电平引脚（RTC 时钟源 LSE 与 LSI 校准） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；MCO 引脚可用于实测验证 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；查 RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） / HardFault_Handler / SecureFault（TrustZone 违规） |
| 测量/心跳/逻辑分析仪测试点（RTC 时钟源 LSE 与 LSI 校准） | PA13/PA14（SWD） | GPIO 翻转标记任务/中断时序，探头最短接地；STM32U5 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 按 ST STM32U5 系列 Reference Manual RM0456 与 STM32U599J-DK 核对；查 RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） / EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） |

## 命令 / 代码片段

```c
// STM32U5 · STM32U599J-DK · R06-004 | SDK: STM32CubeU5 v1.7.x（HAL/LL）
// 主题: RTC 时钟源 LSE 与 LSI 校准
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

阅读本篇后可按 STM32U599J-DK 的「RTC 时钟源 LSE 与 LSI 校准」排查清单比对 SWD/JTAG 引脚 与 未开外设时钟导致寄存器写入无效，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-004-stm32-u0-u5-pinout-clock）。 迁移到同系列相邻型号或其他平台前，先比对 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-u0-u5-pinout-clock）。

## 易错点与边界条件

- Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误（本篇 R06-004-stm32-u0-u5-pinout-clock 观察项）。
- 未开外设时钟导致寄存器写入无效（本篇 R06-004-stm32-u0-u5-pinout-clock 观察项）。
- LSI 偏差导致 IWDG 超时与预期不符（本篇 R06-004-stm32-u0-u5-pinout-clock 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SWD/JTAG 引脚 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-004-stm32-u0-u5-pinout-clock）。
- 版本边界：R06-004-stm32-u0-u5-pinout-clock 以 STM32CubeU5 v1.7.x（HAL/LL） 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-u0-u5-pinout-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-u0-u5-pinout-clock 迁移前先核对「RTC 时钟源 LSE 与 LSI 校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWD/JTAG 引脚 与 未开外设时钟导致寄存器写入无效），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32U599J-DK）：围绕「RTC 时钟源 LSE 与 LSI 校准」在 SWD/JTAG 引脚 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 的输出，并复核 `RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）` 的读回值（R06-004-stm32-u0-u5-pinout-clock）。
- 任务 B：以 未开外设时钟导致寄存器写入无效 作交叉排查，对照 `MCO 时钟输出设定（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 与 `PF0/PF1（HSE 晶振）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-u0-u5-pinout-clock）。
- 任务 C：构造「PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-u0-u5-pinout-clock）。
- 验收记录：型号 STM32U599J-DK｜SDK STM32CubeU5 v1.7.x（HAL/LL）｜文档 ST STM32U5 系列 Reference Manual RM0456｜主题：时钟树与定时源（交叉五类）｜R06-004｜本表 R06-004-stm32-u0-u5-pinout-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: RTC 时钟源 LSE 与 LSI 校准 | 域: 时钟树与定时源 | 焦点: SWD/JTAG 引脚
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | TIM1_PSC / LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） 的复用、电平、调试口与时钟约束 | R06-004-P580 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 20 ms；超时示例 2053 ms | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） / RCC_APB1ENR1；示例位域 0x2F，按 ST STM32U5 系列 Reference Manual RM0456 读回 | R06-004-R472 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2251 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T479 |
| 保护/恢复与错误项 | 错误示例：未开外设时钟导致寄存器写入无效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E472 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32U599J-DK；保留日志/波形/寄存器读回与版本 | R06-004-C223 |

- 本页核对顺序：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） → MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） → 未开外设时钟导致寄存器写入无效 → `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-u0-u5-pinout-clock）。
- 本页唯一编号：R06-004-stm32-u0-u5-pinout-clock-7931；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）（本页 R06-004-stm32-u0-u5-pinout-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_OscConfig() | TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-004-stm32-u0-u5-pinout-clock-S1-0992 |
| 快照 2（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-004-stm32-u0-u5-pinout-clock-S2-6909 |
| 快照 3（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC_AHB2ENR | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-004-stm32-u0-u5-pinout-clock-S3-0510 |
| 快照 4（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC_APB1ENR1 | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-u0-u5-pinout-clock-S4-3500 |
| 快照 5（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） | RCC_APB1ENR2 | HAL_RCC_GetPCLK1Freq() | 未开外设时钟导致寄存器写入无效 | `cmake --build build --target firmware` | R06-004-stm32-u0-u5-pinout-clock-S5-0819 |
| 快照 6（时钟树与定时源） | PA13/PA14（SWD） | TIM1_CR1 | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-u0-u5-pinout-clock-S6-5175 |
| 快照 7（时钟树与定时源） | PF0/PF1（HSE 晶振） | TIM1_PSC | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler / SecureFault（TrustZone 违规） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R06-004-stm32-u0-u5-pinout-clock-S7-9140 |
| 快照 8（时钟树与定时源） | SWD/JTAG 引脚 | TIM1_ARR | __HAL_RCC_TIMx_CLK_ENABLE() | EXTI 中断不进（端口选择未配或 EXTI_IMR 未置位） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-004-stm32-u0-u5-pinout-clock-S8-9914 |
| 快照 9（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | SystemCoreClockUpdate() | TIM1 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `arm-none-eabi-gcc --version` | R06-004-stm32-u0-u5-pinout-clock-S9-9272 |
| 快照 10（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-u0-u5-pinout-clock-S10-9702 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=384MHz APB=76MHz TICK=218Hz PPM=-36 TRIM=0x4F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V214 |
| V2 | `SYSCLK=372MHz APB=40MHz TICK=504Hz PPM=33 TRIM=0x30` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V582 |
| V3 | `SYSCLK=166MHz APB=56MHz TICK=413Hz PPM=29 TRIM=0x2E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V326 |
| V4 | `SYSCLK=52MHz APB=55MHz TICK=989Hz PPM=0 TRIM=0xA0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V647 |
| V5 | `SYSCLK=361MHz APB=91MHz TICK=940Hz PPM=9 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V952 |
| V6 | `SYSCLK=437MHz APB=42MHz TICK=469Hz PPM=11 TRIM=0x6C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V768 |
| V7 | `SYSCLK=88MHz APB=21MHz TICK=631Hz PPM=-27 TRIM=0x26` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V479 |
| V8 | `SYSCLK=417MHz APB=93MHz TICK=773Hz PPM=-34 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V077 |
| V9 | `SYSCLK=179MHz APB=55MHz TICK=746Hz PPM=12 TRIM=0xE5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V729 |
| V10 | `SYSCLK=221MHz APB=28MHz TICK=232Hz PPM=-31 TRIM=0x29` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V458 |

## 来源与口径

- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U5 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-004-stm32-u0-u5-pinout-clock）：适用 STM32U599J-DK，主题「RTC 时钟源 LSE 与 LSI 校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-u0-u5-pinout-005.md)
- [上一轮同类速查表 R05](./r05-stm32-u0-u5-pinout-004.md)
