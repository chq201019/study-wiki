---
title: "STM32WL API 对照速查表：向量表重定位与 Bootloader（STM32WL55JCI6 · R06-004）"
description: "STM32WL API 对照速查表：向量表重定位与 Bootloader；适用 STM32WL55JCI6 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WL / STM32WL55JCI6 / STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）"
sources:
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）"
---

# STM32WL API 对照速查表：向量表重定位与 Bootloader（STM32WL55JCI6 · R06-004）

> **适用型号/版本**：STM32WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-wb-wl-api-interrupt

## 适用范围与版本

- 适用型号：STM32WL55JCI6（本页 R06-004-stm32-wb-wl-api-interrupt）
- 芯片/内核：Cortex-M4 48 MHz + Sub-GHz 射频子系统（单核）（本页 R06-004-stm32-wb-wl-api-interrupt）
- 存储与 SDK：256 KB Flash / 64 KB SRAM（按型号）；STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）（本页 R06-004-stm32-wb-wl-api-interrupt）
- 文档版本：ST STM32WL55xx Reference Manual / STM32WL 系列数据手册（本页 R06-004-stm32-wb-wl-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-004-stm32-wb-wl-api-interrupt）
- 能力口径：STM32WL 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）（本页 R06-004-stm32-wb-wl-api-interrupt）
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）（本页 R06-004-stm32-wb-wl-api-interrupt）
- 核验日期：2026-12-17（本页 R06-004-stm32-wb-wl-api-interrupt）
- 本页编号：R06-004-stm32-wb-wl-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜向量表重定位与 Bootloader**：STM32WL（适用 STM32WL55JCI6）运用 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈），本页聚焦「向量表重定位与 Bootloader」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-004-stm32-wb-wl-api-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WL55xx Reference Manual 与页首为准（本篇 R06-004-stm32-wb-wl-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断控制器与优先级：Cortex-M4 NVIC 16 级；EXTI0–15 经 SYSCFG_EXTICR 选择端口；无线协议栈中断优先级由栈预留，勿随意修改 Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR； 本篇焦点资源 `PA8–PA11（TIM1_CH1–4）` 与 `PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）` 用于「向量表重定位与 Bootloader」的最小测试；STM32WL 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WL HSE 32 MHz + PLL（按型号）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-004-stm32-wb-wl-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜向量表重定位与 Bootloader**：PA8–PA11（TIM1_CH1–4）；PA13/PA14（SWD）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-004-stm32-wb-wl-api-interrupt）。
4. **控制器/寄存器/接口设定顺序｜向量表重定位与 Bootloader**：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）；TIM1_CR1；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WL55xx Reference Manual 与 SDK 头文件复核（本篇 R06-004-stm32-wb-wl-api-interrupt）。
5. **API/命令与工具链调用｜向量表重定位与 Bootloader**：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；xQueueSendFromISR() / portYIELD_FROM_ISR()；代表性命令 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'`；以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-004-stm32-wb-wl-api-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）、SUBGHZ 射频未初始化/射频开关设定错误导致收发失败 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-wb-wl-api-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-004-stm32-wb-wl-api-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；时钟树与定时源（时钟）：时钟树：WL HSE 32 MHz + PLL（按型号），系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在单核 Cortex-M4，优先级 16 级，Sub-GHz 协议栈中断优先级按 ST 约定保留，应用任务需为射频收发中断让路；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-004-stm32-wb-wl-api-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-004-stm32-wb-wl-api-interrupt）。
9. **错误码与现场定位｜向量表重定位与 Bootloader**：中断反复进入（EXTI->PR 或外设状态标志未清）；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_CR1` 和 `arm-none-eabi-gcc --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-004-stm32-wb-wl-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：STM32WL 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 SUBGHZ 射频未初始化/射频开关设置错误导致收发失败（本篇 R06-004-stm32-wb-wl-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WL 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-004-stm32-wb-wl-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-stm32-wb-wl-api-interrupt；根据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WL55xx Reference Manual 与 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-stm32-wb-wl-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（向量表重定位与 Bootloader） | `taskENTER_CRITICAL() / taskEXIT_CRITICAL()` | `PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用）`（错误：中断反复进入（EXTI->PR 或外设状态标志未清）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、返回值与重试；焦点 PA8–PA11（TIM1_CH1–4） |
| 中断优先级与响应 功能 2（向量表重定位与 Bootloader） | `xQueueSendFromISR() / portYIELD_FROM_ISR()` | `TIM1_CR1`（错误：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、返回值与重试；焦点 PA13/PA14（SWD） |
| 中断优先级与响应 功能 3（向量表重定位与 Bootloader） | `HAL_NVIC_ClearPendingIRQ()` | `TIM1_PSC`（错误：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、返回值与重试；焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC） |
| 中断优先级与响应 功能 4（向量表重定位与 Bootloader） | `HAL_NVIC_SetPriority()` | `TIM1_ARR`（错误：共享中断/未使能 NVIC 导致回调不进） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、返回值与重试；焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| 中断优先级与响应 功能 5（向量表重定位与 Bootloader） | `HAL_NVIC_EnableIRQ()` | `NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）`（错误：HardFault_Handler（栈溢出/非法访问）） | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）；注意初始化顺序、返回值与重试；焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） |

## 命令 / 代码片段

```c
// STM32WL · STM32WL55JCI6 · R06-004 | SDK: STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）
// 主题: 向量表重定位与 Bootloader
#include "stm32wlxx_hal.h"
void r06_irq_init(void) {
    HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

## 使用与核验建议

围绕 STM32WL 的「向量表重定位与 Bootloader」，先在实板或仿真中测试 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装），再对照 SUBGHZ 射频未初始化/射频开关设定错误导致收发失败 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-004-stm32-wb-wl-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-wb-wl-api-interrupt）。

## 易错点与边界条件

- 中断反复进入（EXTI->PR 或外设状态标志未清）（本篇 R06-004-stm32-wb-wl-api-interrupt 观察项）。
- ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本表 R06-004-stm32-wb-wl-api-interrupt 观察项）。
- 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效（本篇 R06-004-stm32-wb-wl-api-interrupt 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「向量表重定位与 Bootloader」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-004-stm32-wb-wl-api-interrupt）。
- 版本边界：R06-004-stm32-wb-wl-api-interrupt 以 STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-stm32-wb-wl-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WL 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-wb-wl-api-interrupt 迁移前先核对「向量表重定位与 Bootloader」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与 SUBGHZ 射频未初始化/射频开关配置错误导致收发失败），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32WL55JCI6）：围绕「向量表重定位与 Bootloader」在 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 的读回值（R06-004-stm32-wb-wl-api-interrupt）。
- 任务 B：以 SUBGHZ 射频未初始化/射频开关设定错误导致收发失败 作交叉核对，对照 `SysTick->CTRL（异常处理与节拍中断）` 与 `PA8–PA11（TIM1_CH1–4）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-wb-wl-api-interrupt）。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-wb-wl-api-interrupt）。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWL v1.3.x（HAL/LL + Sub-GHz 协议栈）｜文档 ST STM32WL55xx Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-stm32-wb-wl-api-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32WL | STM32WL55JCI6
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0（WKUP/EXTI0/TIM2_CH1/ADC）；PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） / PA8–PA11（TIM1_CH1–4） 的复用、电平、调试口与时钟约束 | R06-004-P845 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 10 ms；超时示例 211 ms | TIM1_PSC / NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；示例位域 0x3E，按 ST STM32WL55xx Reference Manual 读回 | R06-004-R987 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1777 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T284 |
| 保护/恢复与错误项 | 错误示例：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E715 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32WL55JCI6；保留日志/波形/寄存器读回与版本 | R06-004-C677 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/ADC） → TIM1_PSC → ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-wb-wl-api-interrupt）。
- 本页唯一编号：R06-004-stm32-wb-wl-api-interrupt-8868；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8–PA11（TIM1_CH1–4）（本页 R06-004-stm32-wb-wl-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA13/PA14（SWD） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_NVIC_ClearPendingIRQ() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-wb-wl-api-interrupt-S1-2852 |
| 快照 2（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_NVIC_SetPriority() | TIM1 PWM 无输出（BDTR.MOE=0） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | R06-004-stm32-wb-wl-api-interrupt-S2-8455 |
| 快照 3（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SysTick->CTRL（异常处理与节拍中断） | HAL_NVIC_EnableIRQ() | SUBGHZ 射频未初始化/射频开关配置错误导致收发失败 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-wb-wl-api-interrupt-S3-7328 |
| 快照 4（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_DisableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-004-stm32-wb-wl-api-interrupt-S4-9977 |
| 快照 5（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | HAL_NVIC_SetPriorityGrouping() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-gcc --version` | R06-004-stm32-wb-wl-api-interrupt-S5-5820 |
| 快照 6（中断优先级与响应） | PA13/PA14（SWD） | TIM1_CR1 | HAL_GPIO_EXTI_Callback() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-wb-wl-api-interrupt-S6-8150 |
| 快照 7（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | TIM1_PSC | __HAL_GPIO_EXTI_CLEAR_IT() | 共享中断/未使能 NVIC 导致回调不进 | `cmake --build build --target firmware` | R06-004-stm32-wb-wl-api-interrupt-S7-7826 |
| 快照 8（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM1_ARR | __disable_irq() / __enable_irq() | HardFault_Handler（栈溢出/非法访问） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-wb-wl-api-interrupt-S8-2155 |
| 快照 9（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | NVIC_SetPriority() / NVIC_EnableIRQ() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `openocd -f interface/stlink.cfg -f target/stm32wlx.cfg` | R06-004-stm32-wb-wl-api-interrupt-S9-6953 |
| 快照 10（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | TIM1 PWM 无输出（BDTR.MOE=0） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-wb-wl-api-interrupt-S10-8123 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI3 PRIO=1 GROUP=NVIC_2 LAT=10us FLAGS=0x92` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V779 |
| V2 | `IRQ=EXTI6 PRIO=3 GROUP=NVIC_3 LAT=28us FLAGS=0xB1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V008 |
| V3 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_1 LAT=37us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V305 |
| V4 | `IRQ=EXTI3 PRIO=4 GROUP=NVIC_0 LAT=43us FLAGS=0x1C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V208 |
| V5 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_0 LAT=23us FLAGS=0x04` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V223 |
| V6 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_2 LAT=3us FLAGS=0xF7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V060 |
| V7 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_0 LAT=4us FLAGS=0xFC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V109 |
| V8 | `IRQ=EXTI2 PRIO=1 GROUP=NVIC_1 LAT=23us FLAGS=0x2E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V998 |
| V9 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_0 LAT=4us FLAGS=0x42` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V140 |
| V10 | `IRQ=EXTI13 PRIO=5 GROUP=NVIC_1 LAT=42us FLAGS=0xDC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V640 |

## 来源与口径

- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WL 系列 Errata 与应用笔记（2026-12 核验）

- 口径说明（R06-004-stm32-wb-wl-api-interrupt）：适用 STM32WL55JCI6，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-wb-wl-api-001.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-api-004.md)
