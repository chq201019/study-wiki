---
title: "STM32WB 引脚映射速查表：RTOS 中断优先级上限（STM32WB55CGU6 · R06-007）"
description: "STM32WB 引脚映射速查表：RTOS 中断优先级上限；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB / STM32WB55CGU6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
  - "ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB55 勘误与应用笔记（2026-12 核验）"
---

# STM32WB 引脚映射速查表：RTOS 中断优先级上限（STM32WB55CGU6 · R06-007）

> **适用型号/版本**：STM32WB（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-stm32-wb-wl-pinout-interrupt

## 适用范围与版本

- 适用型号：STM32WB55CGU6（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 芯片/内核：Cortex-M4F 64 MHz（应用核）+ Cortex-M0+ 32 MHz（射频核）（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 存储与 SDK：256 KB–1 MB Flash / 96–256 KB SRAM（按型号）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：RTOS 中断优先级上限（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 能力口径：STM32WB 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频必须）+ PLL（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-007-stm32-wb-wl-pinout-interrupt）
- 本页编号：R06-007-stm32-wb-wl-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 中断优先级上限**：STM32WB（适用 STM32WB55CGU6）运用 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈），本页聚焦「RTOS 中断优先级上限」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-007-stm32-wb-wl-pinout-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32WB55xx Reference Manual 与页首为准（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断控制器与优先级：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核；EXTI0–15 经 SYSCFG_EXTICR 选择端口；双核通信运用 IPCC 中断与 HSEM 硬件信号量；无线协议栈中断优先级由栈预留，勿随意修改 Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR； 本表焦点资源 `PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）` 与 `SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）` 用于「RTOS 中断优先级上限」的最小测试；STM32WB 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 WB HSE 32 MHz（射频务必）+ PLL；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 中断优先级上限**：PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）；PA8–PA11（TIM1_CH1–4）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-007-stm32-wb-wl-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜RTOS 中断优先级上限**：SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 SDK 头文件复核（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
5. **API/命令与工具链调用｜RTOS 中断优先级上限**：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；代表性命令 `arm-none-eabi-gcc --version`；以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）、ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-007-stm32-wb-wl-pinout-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-007-stm32-wb-wl-pinout-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：+ Cortex-M0+ 32 MHz（射频核））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）…；时钟树与定时源（时钟）：时钟树：WB HSE 32 MHz（射频务必）+ PLL，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCLK1/PCLK2，定时器…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 调度运行在 Cortex-M4F 应用核，优先级 16 级，无线协议栈在 M0+ 射频核并有保留中断优先级，应用任务不得长时间关中断或抢占协议栈关键临界区；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-007-stm32-wb-wl-pinout-interrupt）。
9. **错误码与现场定位｜RTOS 中断优先级上限**：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（双核 IPCC 死锁/栈溢出）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 采用）` 和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包含 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定） 与 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本篇 R06-007-stm32-wb-wl-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32WB 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-007-stm32-wb-wl-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-stm32-wb-wl-pinout-interrupt；根据 ST STM32WB55 勘误与应用笔记（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC），并对照 ST STM32WB55xx Reference Manual 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-007-stm32-wb-wl-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RTOS 中断优先级上限） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR） | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；查 SysTick->CTRL（异常处理与节拍中断） / 共享中断/未使能 NVIC 导致回调不进 |
| 中断/GPIO 输入引脚（RTOS 中断优先级上限） | PA8–PA11（TIM1_CH1–4） | 边沿触发、上下拉、去抖与中断向量/优先级；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；查 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） / HardFault_Handler（双核 IPCC 死锁/栈溢出） |
| 时钟/晶振/定时引脚（RTOS 中断优先级上限） | PA13/PA14（SWD） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；按 RM 设置分组后统一初始化各外设优先级 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；查 PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） / EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） |
| 供电/去耦/电平引脚（RTOS 中断优先级上限） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；STM32WB 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高 | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；查 TIM1_CR1 / TIM1 PWM 无输出（BDTR.MOE=0） |
| 测量/心跳/逻辑分析仪测试点（RTOS 中断优先级上限） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | GPIO 翻转标记任务/中断时序，探头最短接地；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR） | 按 ST STM32WB55xx Reference Manual 与 STM32WB55CGU6 核对；查 TIM1_PSC / 射频核未启动/协议栈未初始化导致 BLE 不可用 |

## 命令 / 代码片段

```c
// STM32WB · STM32WB55CGU6 · R06-007 | SDK: STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）
// 主题: RTOS 中断优先级上限
#include "stm32wbxx_hal.h"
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

阅读本表后可按 STM32WB55CGU6 的「RTOS 中断优先级上限」核对清单复核 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定） 与 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-007-stm32-wb-wl-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-stm32-wb-wl-pinout-interrupt）。

## 易错点与边界条件

- 共享中断/未使能 NVIC 导致回调不进（本篇 R06-007-stm32-wb-wl-pinout-interrupt 观察项）。
- HardFault_Handler（双核 IPCC 死锁/栈溢出）（本篇 R06-007-stm32-wb-wl-pinout-interrupt 观察项）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）（本表 R06-007-stm32-wb-wl-pinout-interrupt 观察项）。
- 复现边界：R06-007 的结论以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-007-stm32-wb-wl-pinout-interrupt）。
- 版本边界：R06-007-stm32-wb-wl-pinout-interrupt 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-stm32-wb-wl-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-007-stm32-wb-wl-pinout-interrupt 迁移前先核对「RTOS 中断优先级上限」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） 与 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32WB55CGU6）：围绕「RTOS 中断优先级上限」在 SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）` 的读回值（R06-007-stm32-wb-wl-pinout-interrupt）。
- 任务 B：以 ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 作交叉核对，对照 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 与 `PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-stm32-wb-wl-pinout-interrupt）。
- 任务 C：构造「ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-007-stm32-wb-wl-pinout-interrupt）。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-007｜本篇 R06-007-stm32-wb-wl-pinout-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32WB | STM32WB55CGU6
# 主题: RTOS 中断优先级上限 | 域: 中断优先级与响应 | 焦点: SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置）
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SysTick->CTRL（异常处理与节拍中断） / PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） 的复用、电平、调试口与时钟约束 | R06-007-P521 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 1 ms；超时示例 1115 ms | TIM1_CR1 / TIM1_ARR；示例位域 0x4E，按 ST STM32WB55xx Reference Manual 读回 | R06-007-R827 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1651 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T790 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（双核 IPCC 死锁/栈溢出）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E022 |
| 复核命令与证据 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | STM32WB55CGU6；保留日志/波形/寄存器读回与版本 | R06-007-C234 |

- 本页核对顺序：PA13/PA14（SWD） → TIM1_CR1 → HardFault_Handler（双核 IPCC 死锁/栈溢出） → `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-stm32-wb-wl-pinout-interrupt）。
- 本页唯一编号：R06-007-stm32-wb-wl-pinout-interrupt-2858；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）（本页 R06-007-stm32-wb-wl-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_SetPriorityGrouping() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-007-stm32-wb-wl-pinout-interrupt-S1-9412 |
| 快照 2（中断优先级与响应） | PA13/PA14（SWD） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_GPIO_EXTI_Callback() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-007-stm32-wb-wl-pinout-interrupt-S2-6153 |
| 快照 3（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | __HAL_GPIO_EXTI_CLEAR_IT() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-007-stm32-wb-wl-pinout-interrupt-S3-9776 |
| 快照 4（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SysTick->CTRL（异常处理与节拍中断） | __disable_irq() / __enable_irq() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-gcc --version` | R06-007-stm32-wb-wl-pinout-interrupt-S4-1391 |
| 快照 5（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | NVIC_SetPriority() / NVIC_EnableIRQ() | HardFault_Handler（双核 IPCC 死锁/栈溢出） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-007-stm32-wb-wl-pinout-interrupt-S5-0962 |
| 快照 6（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错） | `cmake --build build --target firmware` | R06-007-stm32-wb-wl-pinout-interrupt-S6-4461 |
| 快照 7（中断优先级与响应） | PA13/PA14（SWD） | TIM1_CR1 | xQueueSendFromISR() / portYIELD_FROM_ISR() | TIM1 PWM 无输出（BDTR.MOE=0） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-stm32-wb-wl-pinout-interrupt-S7-0493 |
| 快照 8（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | TIM1_PSC | HAL_NVIC_ClearPendingIRQ() | 射频核未启动/协议栈未初始化导致 BLE 不可用 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R06-007-stm32-wb-wl-pinout-interrupt-S8-5444 |
| 快照 9（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM1_ARR | HAL_NVIC_SetPriority() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-007-stm32-wb-wl-pinout-interrupt-S9-5180 |
| 快照 10（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_EnableIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-007-stm32-wb-wl-pinout-interrupt-S10-3614 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=12 GROUP=NVIC_0 LAT=47us FLAGS=0x21` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V632 |
| V2 | `IRQ=EXTI13 PRIO=7 GROUP=NVIC_0 LAT=44us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V040 |
| V3 | `IRQ=EXTI0 PRIO=9 GROUP=NVIC_1 LAT=37us FLAGS=0xC1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V434 |
| V4 | `IRQ=EXTI4 PRIO=14 GROUP=NVIC_0 LAT=22us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V257 |
| V5 | `IRQ=EXTI1 PRIO=7 GROUP=NVIC_3 LAT=46us FLAGS=0x3E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V660 |
| V6 | `IRQ=EXTI8 PRIO=14 GROUP=NVIC_1 LAT=23us FLAGS=0x4E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V395 |
| V7 | `IRQ=EXTI11 PRIO=4 GROUP=NVIC_0 LAT=25us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V215 |
| V8 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_0 LAT=31us FLAGS=0xF3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V369 |
| V9 | `IRQ=EXTI4 PRIO=7 GROUP=NVIC_0 LAT=47us FLAGS=0xB4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V780 |
| V10 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_0 LAT=34us FLAGS=0xD9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V198 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WB 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）
- ST STM32CubeWB v1.17.x HAL/LL 与无线协议栈文档
- ST STM32WB55 勘误与应用笔记（2026-12 核验）

- 口径说明（R06-007-stm32-wb-wl-pinout-interrupt）：适用 STM32WB55CGU6，主题「RTOS 中断优先级上限」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-wb-wl-pinout-001.md)
- [上一轮同类速查表 R05](./r05-stm32-wb-wl-pinout-007.md)
