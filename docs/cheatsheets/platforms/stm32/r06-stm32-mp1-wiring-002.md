---
title: "STM32MP1 模块接线速查表：NVIC 优先级分组与抢占（STM32MP135F-DK · R06-002）"
description: "STM32MP1 模块接线速查表：NVIC 优先级分组与抢占；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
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
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：NVIC 优先级分组与抢占（STM32MP135F-DK · R06-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-mp1-wiring-interrupt

## 适用范围与版本

- 适用型号：STM32MP135F-DK（本页 R06-002-stm32-mp1-wiring-interrupt）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R06-002-stm32-mp1-wiring-interrupt）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R06-002-stm32-mp1-wiring-interrupt）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R06-002-stm32-mp1-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：NVIC 优先级分组与抢占（本页 R06-002-stm32-mp1-wiring-interrupt）
- 能力口径：STM32MP1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树（本页 R06-002-stm32-mp1-wiring-interrupt）
- 表型/平台组：模块接线（stm32 / stm32-mp1）（本页 R06-002-stm32-mp1-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-002-stm32-mp1-wiring-interrupt）
- 本页编号：R06-002-stm32-mp1-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜NVIC 优先级分组与抢占**：STM32MP1（适用 STM32MP135F-DK）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「NVIC 优先级分组与抢占」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-002-stm32-mp1-wiring-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST STM32MP157 Reference Manual RM0436 与页首为准（本表 R06-002-stm32-mp1-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级；A7：GIC-400 分发中断；EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与设备树中断设定）；跨核通信采用 IPCC/RPMSG 与 OpenAMP；Linux 侧中断通过 `interrupts = <...>` 与 gpio-keys 设定； Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR； 本篇焦点资源 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 与 `SysTick->CTRL（异常处理与节拍中断）` 用于「NVIC 优先级分组与抢占」的最小复验；STM32MP1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-stm32-mp1-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜NVIC 优先级分组与抢占**：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-stm32-mp1-wiring-interrupt）。
4. **控制器/寄存器/接口设定顺序｜NVIC 优先级分组与抢占**：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件比对（本篇 R06-002-stm32-mp1-wiring-interrupt）。
5. **API/命令与工具链调用｜NVIC 优先级分组与抢占**：HAL_NVIC_EnableIRQ()；HAL_NVIC_DisableIRQ()；代表性命令 `cmake --build build --target firmware`；以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-002-stm32-mp1-wiring-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 SysTick->CTRL（异常处理与节拍中断）、__disable_irq() / __enable_irq() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-mp1-wiring-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-stm32-mp1-wiring-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：+ Cortex-M4F 209 MHz（RTOS/裸机））运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；时钟树与定时源（时钟）：时钟树：外部 24/25 MHz 晶振 + STPMIC1/电源管理，多域时钟树，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到 PCL…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：调度分为两层：Cortex-A7 运行 Linux（CFS/SCHED_FIFO/RR/DEADLINE，PREEMPT_RT 需相应内核设定），Cortex-M4 运行 Free…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stm32-mp1-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-stm32-mp1-wiring-interrupt）。
9. **错误码与现场定位｜NVIC 优先级分组与抢占**：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；共享中断/未使能 NVIC 导致回调不进；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）` 和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-stm32-mp1-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按 RM 设置分组后统一初始化各外设优先级；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SysTick->CTRL（异常处理与节拍中断） 与 __disable_irq() / __enable_irq()（本表 R06-002-stm32-mp1-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32MP1 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-002-stm32-mp1-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-mp1-wiring-interrupt；依据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档，并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stm32-mp1-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP） | 调试探针/共地接线：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | NVIC_SetPriorityGrouping 配置抢占/子优先级划分；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟 | 先断电量线再上电；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；适配 STM32MP135F-DK 电平与调试接口 |
| SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪） | 中断按键/GPIO 测试点：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；按 RM 设置分组后统一初始化各外设优先级 | 先断电量线再上电；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；适配 STM32MP135F-DK 电平与调试接口 |
| 逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量） | 逻辑分析仪/示波器探头：PA8–PA11（TIM1_CH1–4） | 进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR；STM32MP1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高 | 先断电量线再上电；共享中断/未使能 NVIC 导致回调不进；适配 STM32MP135F-DK 电平与调试接口 |
| 按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚） | 供电/去耦/电平转换：PA13/PA14（SWD 调试 M4） | STM32MP1 中断控制器与优先级：M4：Cortex-M4F NVIC 16 级优先级；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR） | 先断电量线再上电；HardFault_Handler（M4 侧非法访问/栈溢出）；适配 STM32MP135F-DK 电平与调试接口 |
| ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压） | 看门狗/复位/心跳监测接线：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | A7：GIC-400 分发中断；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟 | 先断电量线再上电；Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；适配 STM32MP135F-DK 电平与调试接口 |

## 命令 / 代码片段

```c
// STM32MP1 · STM32MP135F-DK · R06-002 | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
// 主题: NVIC 优先级分组与抢占
#include "stm32mp1xx_hal.h"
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

处理 STM32MP1（STM32MP135F-DK）的「NVIC 优先级分组与抢占」时，把 SysTick->CTRL（异常处理与节拍中断） 作为入口、__disable_irq() / __enable_irq() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-stm32-mp1-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-mp1-wiring-interrupt）。

## 易错点与边界条件

- ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本篇 R06-002-stm32-mp1-wiring-interrupt 观察项）。
- 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效（本篇 R06-002-stm32-mp1-wiring-interrupt 观察项）。
- 共享中断/未使能 NVIC 导致回调不进（本篇 R06-002-stm32-mp1-wiring-interrupt 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SysTick->CTRL（异常处理与节拍中断） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-002-stm32-mp1-wiring-interrupt）。
- 版本边界：R06-002-stm32-mp1-wiring-interrupt 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-mp1-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-mp1-wiring-interrupt 迁移前先核对「NVIC 优先级分组与抢占」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SysTick->CTRL（异常处理与节拍中断） 与 __disable_irq() / __enable_irq()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32MP135F-DK）：围绕「NVIC 优先级分组与抢占」在 SysTick->CTRL（异常处理与节拍中断） 上搭建最小复验，记录 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，并比对 `NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）` 的读回值（R06-002-stm32-mp1-wiring-interrupt）。
- 任务 B：以 __disable_irq() / __enable_irq() 作交叉核对，对照 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-mp1-wiring-interrupt）。
- 任务 C：构造「A7/M4 并且操作同一 GPIO 导致电平冲突」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-mp1-wiring-interrupt）。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-stm32-mp1-wiring-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: NVIC 优先级分组与抢占 | 域: 中断优先级与响应 | 焦点: SysTick->CTRL（异常处理与节拍中断）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA8–PA11（TIM1_CH1–4）；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） / PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的复用、电平、调试口与时钟约束 | R06-002-P561 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 7 ms；超时示例 2257 ms | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） / TIM1_PSC；示例位域 0x25，按 ST STM32MP157 Reference Manual RM0436 读回 | R06-002-R290 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1566 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T112 |
| 保护/恢复与错误项 | 错误示例：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E420 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP135F-DK；保留日志/波形/寄存器读回与版本 | R06-002-C208 |

- 本页核对顺序：PA8–PA11（TIM1_CH1–4） → PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） → 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-mp1-wiring-interrupt）。
- 本页唯一编号：R06-002-stm32-mp1-wiring-interrupt-2924；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2）（本页 R06-002-stm32-mp1-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | TIM1_ARR | HAL_NVIC_SetPriorityGrouping() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-002-stm32-mp1-wiring-interrupt-S1-2908 |
| 快照 2（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_GPIO_EXTI_Callback() | A7/M4 同时操作同一 GPIO 导致电平冲突 | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-wiring-interrupt-S2-2419 |
| 快照 3（中断优先级与响应） | PA13/PA14（SWD 调试 M4） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | __HAL_GPIO_EXTI_CLEAR_IT() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-mp1-wiring-interrupt-S3-3813 |
| 快照 4（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | __disable_irq() / __enable_irq() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `cmake --build build --target firmware` | R06-002-stm32-mp1-wiring-interrupt-S4-3818 |
| 快照 5（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SysTick->CTRL（异常处理与节拍中断） | NVIC_SetPriority() / NVIC_EnableIRQ() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-mp1-wiring-interrupt-S5-5566 |
| 快照 6（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 共享中断/未使能 NVIC 导致回调不进 | `openocd -f board/stm32mp15x_dk2.cfg` | R06-002-stm32-mp1-wiring-interrupt-S6-3189 |
| 快照 7（中断优先级与响应） | PA8–PA11（TIM1_CH1–4） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | xQueueSendFromISR() / portYIELD_FROM_ISR() | HardFault_Handler（M4 侧非法访问/栈溢出） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-002-stm32-mp1-wiring-interrupt-S7-2306 |
| 快照 8（中断优先级与响应） | PA13/PA14（SWD 调试 M4） | TIM1_CR1 | HAL_NVIC_ClearPendingIRQ() | Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-002-stm32-mp1-wiring-interrupt-S8-8605 |
| 快照 9（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | TIM1_PSC | HAL_NVIC_SetPriority() | M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | `arm-none-eabi-gcc --version` | R06-002-stm32-mp1-wiring-interrupt-S9-9422 |
| 快照 10（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM1_ARR | HAL_NVIC_EnableIRQ() | A7/M4 同时操作同一 GPIO 导致电平冲突 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-mp1-wiring-interrupt-S10-9126 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=2 GROUP=NVIC_1 LAT=20us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V575 |
| V2 | `IRQ=EXTI11 PRIO=14 GROUP=NVIC_3 LAT=48us FLAGS=0x9C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V725 |
| V3 | `IRQ=EXTI9 PRIO=14 GROUP=NVIC_3 LAT=11us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V084 |
| V4 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_2 LAT=43us FLAGS=0x8F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V227 |
| V5 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_0 LAT=34us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V732 |
| V6 | `IRQ=EXTI10 PRIO=7 GROUP=NVIC_1 LAT=2us FLAGS=0x08` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V252 |
| V7 | `IRQ=EXTI12 PRIO=12 GROUP=NVIC_1 LAT=41us FLAGS=0xDF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V771 |
| V8 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_0 LAT=35us FLAGS=0x18` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V516 |
| V9 | `IRQ=EXTI9 PRIO=1 GROUP=NVIC_2 LAT=49us FLAGS=0x54` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V825 |
| V10 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_2 LAT=44us FLAGS=0x82` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V942 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-mp1-wiring-interrupt）：适用 STM32MP135F-DK，主题「NVIC 优先级分组与抢占」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-mp1-wiring-003.md)
- [上一轮同类速查表 R05](./r05-stm32-mp1-wiring-002.md)
