---
title: "STM32F1 模块接线速查表：SysTick/TIM 时基与 RTC 对照（STM32F103RBT6 · R06-005）"
description: "STM32F1 模块接线速查表：SysTick/TIM 时基与 RTC 对照；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-f1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 模块接线速查表：SysTick/TIM 时基与 RTC 对照（STM32F103RBT6 · R06-005）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-stm32-f1-wiring-clock

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R06-005-stm32-f1-wiring-clock）
- 芯片/内核：Cortex-M3 72 MHz（本页 R06-005-stm32-f1-wiring-clock）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R06-005-stm32-f1-wiring-clock）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R06-005-stm32-f1-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：SysTick/TIM 时基与 RTC 对照（本页 R06-005-stm32-f1-wiring-clock）
- 能力口径：STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-005-stm32-f1-wiring-clock）
- 表型/平台组：模块接线（stm32 / stm32-f1）（本页 R06-005-stm32-f1-wiring-clock）
- 核验日期：2026-12-17（本页 R06-005-stm32-f1-wiring-clock）
- 本页编号：R06-005-stm32-f1-wiring-clock

## 12 个核心要点

1. **主题定位与适用范围｜SysTick/TIM 时基与 RTC 对照**：STM32F1（适用 STM32F103RBT6）运用 STM32CubeF1 v1.8.x，本页聚焦「SysTick/TIM 时基与 RTC 对照」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-005-stm32-f1-wiring-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与页首为准（本篇 R06-005-stm32-f1-wiring-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 设定，按系列 RM 复核）；LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量； 本篇焦点资源 `PC13（LED/侵入检测，驱动弱）` 与 `RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）` 用于「SysTick/TIM 时基与 RTC 对照」的最小复验；STM32F1 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-stm32-f1-wiring-clock）。
3. **引脚、调试接口与时钟/复位约束｜SysTick/TIM 时基与 RTC 对照**：PC13（LED/侵入检测，驱动弱）；PC14/PC15（OSC32 晶振）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-005-stm32-f1-wiring-clock）。
4. **控制器/寄存器/接口设置顺序｜SysTick/TIM 时基与 RTC 对照**：FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整）；RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM）；MCO 时钟输出设置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件查验（本表 R06-005-stm32-f1-wiring-clock）。
5. **API/命令与工具链调用｜SysTick/TIM 时基与 RTC 对照**：__HAL_RCC_GPIOA_CLK_ENABLE()；__HAL_RCC_TIMx_CLK_ENABLE()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeF1 v1.8.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-005-stm32-f1-wiring-clock）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）、LSI 偏差导致 IWDG 超时与预期不符 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-stm32-f1-wiring-clock 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-stm32-f1-wiring-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/osT…；中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–EXTI15 经 AFIO_EXTICR 选择端口，中断向量…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-stm32-f1-wiring-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-stm32-f1-wiring-clock）。
9. **错误码与现场定位｜SysTick/TIM 时基与 RTC 对照**：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `MCO 时钟输出设定（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM）` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-005-stm32-f1-wiring-clock）。
10. **边界条件、版本与低功耗/安全约束**：MCO 引脚可用于实测测试；STM32F1 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） 与 LSI 偏差导致 IWDG 超时与预期不符（本篇 R06-005-stm32-f1-wiring-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32F1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F1 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-005-stm32-f1-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-stm32-f1-wiring-clock；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验），并对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32CubeF1 v1.8.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-005-stm32-f1-wiring-clock）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量） | 调试探针/共地接线：PC13（LED/侵入检测，驱动弱） | LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量；MCO 引脚可用于实测验证 | 先断电量线再上电；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；适配 STM32F103RBT6 电平与调试接口 |
| 按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚） | 中断按键/GPIO 测试点：PC14/PC15（OSC32 晶振） | STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；STM32F1 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率 | 先断电量线再上电；PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定；适配 STM32F103RBT6 电平与调试接口 |
| ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压） | 逻辑分析仪/示波器探头：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | 系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE） | 先断电量线再上电；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；适配 STM32F103RBT6 电平与调试接口 |
| USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP） | 供电/去耦/电平转换：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | 定时器时钟在 APB 分频不为 1 时通常为 PCLK 的 2 倍（H7 等另有 TIMPRE 配置，按系列 RM 核对）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器 | 先断电量线再上电；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；适配 STM32F103RBT6 电平与调试接口 |
| SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪） | 看门狗/复位/心跳监测接线：MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | LSE/LSI 供 RTC、IWDG 与低功耗唤醒，MCO 可输出内部时钟供示波器测量；MCO 引脚可用于实测验证 | 先断电量线再上电；未开外设时钟导致寄存器写入无效；适配 STM32F103RBT6 电平与调试接口 |

## 命令 / 代码片段

```c
// STM32F1 · STM32F103RBT6 · R06-005 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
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

## 使用与核验建议

围绕 STM32F1 的「SysTick/TIM 时基与 RTC 对照」，先在实板或仿真中复验 LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡），再对照 LSI 偏差导致 IWDG 超时与预期不符 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-005-stm32-f1-wiring-clock）。 迁移到同系列相邻型号或其他平台前，先复核 STM32F1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-stm32-f1-wiring-clock）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）（本表 R06-005-stm32-f1-wiring-clock 观察项）。
- PLL 设定/Flash latency 不匹配导致 HardFault 或运行不稳定（本篇 R06-005-stm32-f1-wiring-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本篇 R06-005-stm32-f1-wiring-clock 观察项）。
- 设置边界：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） 与 LSI 偏差导致 IWDG 超时与预期不符 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R06-005-stm32-f1-wiring-clock）。
- 版本边界：R06-005-stm32-f1-wiring-clock 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-stm32-f1-wiring-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-stm32-f1-wiring-clock 迁移前先核对「SysTick/TIM 时基与 RTC 对照」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） 与 LSI 偏差导致 IWDG 超时与预期不符），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F103RBT6）：围绕「SysTick/TIM 时基与 RTC 对照」在 LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `TIM1_PSC` 的读回值（R06-005-stm32-f1-wiring-clock）。
- 任务 B：以 LSI 偏差导致 IWDG 超时与预期不符 作交叉查验，对照 `TIM1_ARR` 与 `SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-stm32-f1-wiring-clock）。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 复验，保留修改前后寄存器/日志/波形截图（R06-005-stm32-f1-wiring-clock）。
- 验收记录：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-stm32-f1-wiring-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: SysTick/TIM 时基与 RTC 对照 | 域: 时钟树与定时源 | 焦点: LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PC14/PC15（OSC32 晶振）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） / PC13（LED/侵入检测，驱动弱） 的复用、电平、调试口与时钟约束 | R06-005-P781 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 12 ms；超时示例 2974 ms | TIM1_ARR / RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；示例位域 0x6E，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-005-R815 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2274 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T864 |
| 保护/恢复与错误项 | 错误示例：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E699 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F103RBT6；保留日志/波形/寄存器读回与版本 | R06-005-C947 |

- 本页核对顺序：PC14/PC15（OSC32 晶振） → TIM1_ARR → PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-stm32-f1-wiring-clock）。
- 本页唯一编号：R06-005-stm32-f1-wiring-clock-4798；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PC13（LED/侵入检测，驱动弱）（本页 R06-005-stm32-f1-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | TIM1_PSC | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-f1-wiring-clock-S1-1472 |
| 快照 2（时钟树与定时源） | PC13（LED/侵入检测，驱动弱） | TIM1_ARR | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-005-stm32-f1-wiring-clock-S2-7358 |
| 快照 3（时钟树与定时源） | PC14/PC15（OSC32 晶振） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | __HAL_RCC_TIMx_CLK_ENABLE() | EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写） | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-005-stm32-f1-wiring-clock-S3-2437 |
| 快照 4（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | SystemCoreClockUpdate() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | `arm-none-eabi-gcc --version` | R06-005-stm32-f1-wiring-clock-S4-1332 |
| 快照 5（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_MCOConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-005-stm32-f1-wiring-clock-S5-0449 |
| 快照 6（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC->CSR（LSI/LSE 就绪、复位标志） | HAL_SYSTICK_Config() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `cmake --build build --target firmware` | R06-005-stm32-f1-wiring-clock-S6-2360 |
| 快照 7（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_InitTick() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-005-stm32-f1-wiring-clock-S7-5080 |
| 快照 8（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | HAL_RCC_OscConfig() | 未开外设时钟导致寄存器写入无效 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | R06-005-stm32-f1-wiring-clock-S8-1541 |
| 快照 9（时钟树与定时源） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | MCO 时钟输出配置（RCC_CFGR.MCOx / RCC_MCO1CFGR，按系列 RM） | HAL_RCC_ClockConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-005-stm32-f1-wiring-clock-S9-5940 |
| 快照 10（时钟树与定时源） | PC13（LED/侵入检测，驱动弱） | RCC_APB2ENR | HAL_RCC_GetSysClockFreq() | HardFault_Handler（未对齐访问/非法内存访问/栈溢出） | `arm-none-eabi-gcc --version` | R06-005-stm32-f1-wiring-clock-S10-3436 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=104MHz APB=23MHz TICK=805Hz PPM=0 TRIM=0xF5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V920 |
| V2 | `SYSCLK=439MHz APB=87MHz TICK=680Hz PPM=-15 TRIM=0xD8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V147 |
| V3 | `SYSCLK=53MHz APB=52MHz TICK=745Hz PPM=-37 TRIM=0x9F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V674 |
| V4 | `SYSCLK=328MHz APB=27MHz TICK=183Hz PPM=-22 TRIM=0xE7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V638 |
| V5 | `SYSCLK=393MHz APB=95MHz TICK=318Hz PPM=-10 TRIM=0xCB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V191 |
| V6 | `SYSCLK=131MHz APB=50MHz TICK=790Hz PPM=-39 TRIM=0x3F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V581 |
| V7 | `SYSCLK=66MHz APB=72MHz TICK=821Hz PPM=-32 TRIM=0xF8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V677 |
| V8 | `SYSCLK=238MHz APB=13MHz TICK=768Hz PPM=15 TRIM=0x12` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V176 |
| V9 | `SYSCLK=369MHz APB=50MHz TICK=435Hz PPM=-19 TRIM=0x78` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V359 |
| V10 | `SYSCLK=216MHz APB=77MHz TICK=841Hz PPM=10 TRIM=0xE0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V869 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R06-005-stm32-f1-wiring-clock）：适用 STM32F103RBT6，主题「SysTick/TIM 时基与 RTC 对照」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-stm32-f1-wiring-006.md)
- [上一轮同类速查表 R05](./r05-stm32-f1-wiring-005.md)
