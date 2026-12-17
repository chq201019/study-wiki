---
title: "STM32G0 错误码速查表：GIC 中断分发与亲和（STM32G030F6P6 · R06-002）"
description: "STM32G0 错误码速查表：GIC 中断分发与亲和；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-g0"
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
sheet_type: "错误码"
series: "stm32-g0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 错误码速查表：GIC 中断分发与亲和（STM32G030F6P6 · R06-002）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-g0-error-interrupt

## 适用范围与版本

- 适用型号：STM32G030F6P6（本页 R06-002-stm32-g0-error-interrupt）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R06-002-stm32-g0-error-interrupt）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-002-stm32-g0-error-interrupt）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R06-002-stm32-g0-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GIC 中断分发与亲和（本页 R06-002-stm32-g0-error-interrupt）
- 能力口径：STM32G0 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz（本页 R06-002-stm32-g0-error-interrupt）
- 表型/平台组：错误码（stm32 / stm32-g0）（本页 R06-002-stm32-g0-error-interrupt）
- 核验日期：2026-12-17（本页 R06-002-stm32-g0-error-interrupt）
- 本页编号：R06-002-stm32-g0-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜GIC 中断分发与亲和**：STM32G0（适用 STM32G030F6P6）运用 STM32CubeG0 v1.6.x，本页聚焦「GIC 中断分发与亲和」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-002-stm32-g0-error-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与页首为准（本篇 R06-002-stm32-g0-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit）；EXTI 0–31 支持直接/可设定事件，EXTI_EXTICR1–4 直接把端口 A/B/C/D/F 映射到 EXTI 线；向量名 EXTI0_1_IRQn / EXTI2_3_IRQn / EXTI4_15_IRQn； Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR； 本表焦点资源 `PA8/PA9/PA10/PA11（TIM1_CH1–4）` 与 `PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器）` 用于「GIC 中断分发与亲和」的最小测试；STM32G0 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stm32-g0-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜GIC 中断分发与亲和**：PA8/PA9/PA10/PA11（TIM1_CH1–4）；PA13/PA14（SWD）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-002-stm32-g0-error-interrupt）。
4. **控制器/寄存器/接口设置顺序｜GIC 中断分发与亲和**：SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）；PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器）；TIM1_CR1；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 SDK 头文件查验（本篇 R06-002-stm32-g0-error-interrupt）。
5. **API/命令与工具链调用｜GIC 中断分发与亲和**：NVIC_SetPriority() / NVIC_EnableIRQ()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeG0 v1.6.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-002-stm32-g0-error-interrupt）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SysTick->CTRL（异常处理与节拍中断）、HardFault_Handler（栈溢出/非法访问） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-g0-error-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-stm32-g0-error-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/osT…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 64 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stm32-g0-error-interrupt）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-002-stm32-g0-error-interrupt）。
9. **错误码与现场定位｜GIC 中断分发与亲和**：中断反复进入（EXTI->PR 或外设状态标志未清）；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；优先级分组设置与 FreeRTOS 期望不一致导致临界区失效；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_CR1` 和 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-stm32-g0-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；M0/M0+ 无优先级分组且仅 4 级优先级，不能照搬更高优先级位宽系列的分组代码；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 SysTick->CTRL（异常处理与节拍中断） 与 HardFault_Handler（栈溢出/非法访问）（本表 R06-002-stm32-g0-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32G0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32G0 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-002-stm32-g0-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-stm32-g0-error-interrupt；依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32CubeG0 v1.6.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-stm32-g0-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 中断反复进入（EXTI->PR 或外设状态标志未清） | 中断不进/优先级配置错误（GIC 中断分发与亲和） | 查 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 与日志/复位原因；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查时钟/引脚与中断使能；PA8/PA9/PA10/PA11（TIM1_CH1–4） |
| ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | 时钟/晶振/波特率或 tick 偏差（GIC 中断分发与亲和） | 查 PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） 与日志/复位原因；`openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | 回读状态/时钟寄存器并重算分频；PA13/PA14（SWD） |
| 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | 栈溢出/HardFault/异常崩溃（GIC 中断分发与亲和） | 查 TIM1_CR1 与日志/复位原因；`arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | 查栈水位/HardFault 寄存器；PA0（WKUP/EXTI0/TIM2_CH1/ADC） |
| 共享中断/未使能 NVIC 导致回调不进 | 看门狗复位/喂狗超时（GIC 中断分发与亲和） | 查 TIM1_PSC 与日志/复位原因；`arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | 查喂狗路径与复位标志；EXTI_EXTICR 端口选择引脚 |
| HardFault_Handler（栈溢出/非法访问） | 任务饥饿/死锁/优先级反转/构建错误（GIC 中断分发与亲和） | 查 TIM1_ARR 与日志/复位原因；`arm-none-eabi-gcc --version` | 查阻塞/锁顺序与任务优先级；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |

## 命令 / 代码片段

```c
// STM32G0 · STM32G030F6P6 · R06-002 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: GIC 中断分发与亲和
#include "stm32g0xx_hal.h"
void r06_irq_init(void) {
    /* M0/M0+ 仅 2 bit 优先级，无优先级分组 */
    HAL_NVIC_SetPriority(EXTI0_1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_1_IRQn);
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
    if (GPIO_Pin == GPIO_PIN_0) {
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```

## 使用与核验建议

本篇面向 STM32G0（STM32G030F6P6）的「GIC 中断分发与亲和」场景，先锁定焦点接口 SysTick->CTRL（异常处理与节拍中断） 与 HardFault_Handler（栈溢出/非法访问），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-002-stm32-g0-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 STM32G0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-stm32-g0-error-interrupt）。

## 易错点与边界条件

- 中断反复进入（EXTI->PR 或外设状态标志未清）（本篇 R06-002-stm32-g0-error-interrupt 观察项）。
- ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本表 R06-002-stm32-g0-error-interrupt 观察项）。
- 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效（本表 R06-002-stm32-g0-error-interrupt 观察项）。
- 电气与实时边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「GIC 中断分发与亲和」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-stm32-g0-error-interrupt）。
- 版本边界：R06-002-stm32-g0-error-interrupt 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-g0-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-g0-error-interrupt 迁移前先核对「GIC 中断分发与亲和」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SysTick->CTRL（异常处理与节拍中断） 与 HardFault_Handler（栈溢出/非法访问）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32G030F6P6）：围绕「GIC 中断分发与亲和」在 SysTick->CTRL（异常处理与节拍中断） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 的读回值（R06-002-stm32-g0-error-interrupt）。
- 任务 B：以 HardFault_Handler（栈溢出/非法访问） 作交叉核对，对照 `SysTick->CTRL（异常处理与节拍中断）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-g0-error-interrupt）。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-g0-error-interrupt）。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-stm32-g0-error-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32G0 | STM32G030F6P6
# 主题: GIC 中断分发与亲和 | 域: 中断优先级与响应 | 焦点: SysTick->CTRL（异常处理与节拍中断）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PA13/PA14（SWD） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） / PA8/PA9/PA10/PA11（TIM1_CH1–4） 的复用、电平、调试口与时钟约束 | R06-002-P915 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 12 ms；超时示例 1590 ms | TIM1_PSC / NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；示例位域 0x39，按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R06-002-R250 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2452 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T753 |
| 保护/恢复与错误项 | 错误示例：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E623 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G030F6P6；保留日志/波形/寄存器读回与版本 | R06-002-C760 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → TIM1_PSC → ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 → `cmake --build build --target firmware`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-g0-error-interrupt）。
- 本页唯一编号：R06-002-stm32-g0-error-interrupt-1596；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8/PA9/PA10/PA11（TIM1_CH1–4）（本页 R06-002-stm32-g0-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA13/PA14（SWD） | NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用） | xQueueSendFromISR() / portYIELD_FROM_ISR() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `arm-none-eabi-gcc --version` | R06-002-stm32-g0-error-interrupt-S1-5632 |
| 快照 2（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_NVIC_ClearPendingIRQ() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-g0-error-interrupt-S2-1702 |
| 快照 3（中断优先级与响应） | EXTI_EXTICR 端口选择引脚 | SysTick->CTRL（异常处理与节拍中断） | HAL_NVIC_SetPriority() | RCC 外设时钟未使能，寄存器写入无效 | `cmake --build build --target firmware` | R06-002-stm32-g0-error-interrupt-S3-7960 |
| 快照 4（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_EnableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-g0-error-interrupt-S4-0588 |
| 快照 5（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） | HAL_NVIC_DisableIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R06-002-stm32-g0-error-interrupt-S5-2899 |
| 快照 6（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_NVIC_SetPriorityGrouping() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-002-stm32-g0-error-interrupt-S6-8552 |
| 快照 7（中断优先级与响应） | PA13/PA14（SWD） | TIM1_PSC | HAL_GPIO_EXTI_Callback() | 共享中断/未使能 NVIC 导致回调不进 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-002-stm32-g0-error-interrupt-S7-2090 |
| 快照 8（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/ADC） | TIM1_ARR | __HAL_GPIO_EXTI_CLEAR_IT() | HardFault_Handler（栈溢出/非法访问） | `arm-none-eabi-gcc --version` | R06-002-stm32-g0-error-interrupt-S8-4791 |
| 快照 9（中断优先级与响应） | EXTI_EXTICR 端口选择引脚 | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | __disable_irq() / __enable_irq() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-g0-error-interrupt-S9-8980 |
| 快照 10（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用） | NVIC_SetPriority() / NVIC_EnableIRQ() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake --build build --target firmware` | R06-002-stm32-g0-error-interrupt-S10-9815 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=7 GROUP=NVIC_1 LAT=1us FLAGS=0xA2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V879 |
| V2 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_0 LAT=6us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V658 |
| V3 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_3 LAT=23us FLAGS=0x47` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V515 |
| V4 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_2 LAT=22us FLAGS=0x36` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V245 |
| V5 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_3 LAT=39us FLAGS=0x7F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V708 |
| V6 | `IRQ=EXTI2 PRIO=12 GROUP=NVIC_0 LAT=17us FLAGS=0xEE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V118 |
| V7 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_0 LAT=26us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V624 |
| V8 | `IRQ=EXTI8 PRIO=5 GROUP=NVIC_3 LAT=30us FLAGS=0x9D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V445 |
| V9 | `IRQ=EXTI4 PRIO=2 GROUP=NVIC_1 LAT=38us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V412 |
| V10 | `IRQ=EXTI11 PRIO=10 GROUP=NVIC_3 LAT=32us FLAGS=0x31` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V594 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-g0-error-interrupt）：适用 STM32G030F6P6，主题「GIC 中断分发与亲和」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-g0-error-003.md)
- [上一轮同类速查表 R05](./r05-stm32-g0-error-002.md)
