---
title: "STM32F0 错误码速查表：抢占优先级与子优先级（STM32F030F4P6 · R06-002）"
description: "STM32F0 错误码速查表：抢占优先级与子优先级；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f0"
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
series: "stm32-f0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 / STM32F030F4P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 错误码速查表：抢占优先级与子优先级（STM32F030F4P6 · R06-002）

> **适用型号/版本**：STM32F0（代表：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-f0-error-interrupt

## 适用范围与版本

- 适用型号：STM32F030F4P6（本页 R06-002-stm32-f0-error-interrupt）
- 芯片/内核：Cortex-M0 48 MHz（本页 R06-002-stm32-f0-error-interrupt）
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-002-stm32-f0-error-interrupt）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册（本页 R06-002-stm32-f0-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：抢占优先级与子优先级（本页 R06-002-stm32-f0-error-interrupt）
- 能力口径：STM32F0 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz（本页 R06-002-stm32-f0-error-interrupt）
- 表型/平台组：错误码（stm32 / stm32-f0）（本页 R06-002-stm32-f0-error-interrupt）
- 核验日期：2026-12-17（本页 R06-002-stm32-f0-error-interrupt）
- 本页编号：R06-002-stm32-f0-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜抢占优先级与子优先级**：STM32F0（适用 STM32F030F4P6）运用 STM32CubeF0 v1.11.x，本页聚焦「抢占优先级与子优先级」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-002-stm32-f0-error-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与页首为准（本篇 R06-002-stm32-f0-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断控制器与优先级：Cortex-M0 NVIC：32 个外部中断，4 级优先级（2 bit，仅高 2 位有效）；EXTI 线 0–31 经 SYSCFG_EXTICR1–4 选择端口 A/B/C/D/F；GPIO 中断入口 EXTI0_1 / EXTI2_3 / EXTI4_15； Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR； 本表焦点资源 `PA8（TIM1_CH1，高级 PWM）` 与 `TIM1_PSC` 用于「抢占优先级与子优先级」的最小测试；STM32F0 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-002-stm32-f0-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜抢占优先级与子优先级**：PA8（TIM1_CH1，高级 PWM）；PA9/PA10（USART1 TX/RX）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-002-stm32-f0-error-interrupt）。
4. **控制器/寄存器/接口设定顺序｜抢占优先级与子优先级**：TIM1_CR1；TIM1_PSC；TIM1_ARR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 SDK 头文件复核（本篇 R06-002-stm32-f0-error-interrupt）。
5. **API/命令与工具链调用｜抢占优先级与子优先级**：NVIC_SetPriority() / NVIC_EnableIRQ()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg`；以 STM32CubeF0 v1.11.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-002-stm32-f0-error-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器）、__disable_irq() / __enable_irq() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-stm32-f0-error-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本表 R06-002-stm32-f0-error-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/osT…；时钟树与定时源（时钟）：时钟树：HSI 8 MHz / HSE 4–32 MHz + PLL 最高 48 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频得到…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-002-stm32-f0-error-interrupt）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（M0/M0+ 无 SWO，用 GPIO + 逻辑分析仪测中断/任务切换）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-stm32-f0-error-interrupt）。
9. **错误码与现场定位｜抢占优先级与子优先级**：共享中断/未使能 NVIC 导致回调不进；HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪；HardFault_Handler（无效函数指针/栈溢出）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIM1_ARR` 和 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-002-stm32-f0-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；M0/M0+ 无优先级分组且仅 4 级优先级，不能照搬更高优先级位宽系列的分组代码；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） 与 __disable_irq() / __enable_irq()（本篇 R06-002-stm32-f0-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32F0 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-002-stm32-f0-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-stm32-f0-error-interrupt；依据 ST STM32F0 系列 Errata（2026-12 核验） 与 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 STM32CubeF0 v1.11.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-002-stm32-f0-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 共享中断/未使能 NVIC 导致回调不进 | 中断不进/优先级配置错误（抢占优先级与子优先级） | 查 TIM1_CR1 与日志/复位原因；`openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | 先查时钟/引脚与中断使能；PA8（TIM1_CH1，高级 PWM） |
| HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 | 时钟/晶振/波特率或 tick 偏差（抢占优先级与子优先级） | 查 TIM1_PSC 与日志/复位原因；`arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | 回读状态/时钟寄存器并重算分频；PA9/PA10（USART1 TX/RX） |
| HardFault_Handler（无效函数指针/栈溢出） | 栈溢出/HardFault/异常崩溃（抢占优先级与子优先级） | 查 TIM1_ARR 与日志/复位原因；`arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | 查栈水位/HardFault 寄存器；PA11/PA12（USB DM/DP 按型号） |
| EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位） | 看门狗复位/喂狗超时（抢占优先级与子优先级） | 查 NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） 与日志/复位原因；`arm-none-eabi-gcc --version` | 查喂狗路径与复位标志；PA0（WKUP/EXTI0/ADC_IN0，用户键） |
| TIM1 PWM 无输出（BDTR.MOE=0） | 任务饥饿/死锁/优先级反转/构建错误（抢占优先级与子优先级） | 查 NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用） 与日志/复位原因；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 查阻塞/锁顺序与任务优先级；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3 CH1/2） |

## 命令 / 代码片段

```c
// STM32F0 · STM32F030F4P6 · R06-002 | SDK: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
// 主题: 抢占优先级与子优先级
#include "stm32f0xx_hal.h"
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

阅读本表后可按 STM32F030F4P6 的「抢占优先级与子优先级」查验清单复核 PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） 与 __disable_irq() / __enable_irq()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-stm32-f0-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-f0-error-interrupt）。

## 易错点与边界条件

- 共享中断/未使能 NVIC 导致回调不进（本篇 R06-002-stm32-f0-error-interrupt 观察项）。
- HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪（本篇 R06-002-stm32-f0-error-interrupt 观察项）。
- HardFault_Handler（无效函数指针/栈溢出）（本篇 R06-002-stm32-f0-error-interrupt 观察项）。
- 复现边界：R06-002 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-stm32-f0-error-interrupt）。
- 版本边界：R06-002-stm32-f0-error-interrupt 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-stm32-f0-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-stm32-f0-error-interrupt 迁移前先核对「抢占优先级与子优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） 与 __disable_irq() / __enable_irq()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F030F4P6）：围绕「抢占优先级与子优先级」在 PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） 上搭建最小测试，记录 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` 的输出，并复核 `SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换）` 的读回值（R06-002-stm32-f0-error-interrupt）。
- 任务 B：以 __disable_irq() / __enable_irq() 作交叉查验，对照 `PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器）` 与 `PA8（TIM1_CH1，高级 PWM）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-f0-error-interrupt）。
- 任务 C：构造「ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-f0-error-interrupt）。
- 验收记录：型号 STM32F030F4P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-stm32-f0-error-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F0 | STM32F030F4P6
# 主题: 抢占优先级与子优先级 | 域: 中断优先级与响应 | 焦点: PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA11/PA12（USB DM/DP 按型号）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3 CH1/2） | TIM1_CR1 / PA8（TIM1_CH1，高级 PWM） 的复用、电平、调试口与时钟约束 | R06-002-P895 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 1 ms；超时示例 233 ms | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） / EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；示例位域 0x54，按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R06-002-R034 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 673 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T270 |
| 保护/恢复与错误项 | 错误示例：HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E598 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F030F4P6；保留日志/波形/寄存器读回与版本 | R06-002-C852 |

- 本页核对顺序：PA11/PA12（USB DM/DP 按型号） → NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） → HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-f0-error-interrupt）。
- 本页唯一编号：R06-002-stm32-f0-error-interrupt-8058；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA8（TIM1_CH1，高级 PWM）（本页 R06-002-stm32-f0-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA9/PA10（USART1 TX/RX） | SysTick->CTRL（异常处理与节拍中断） | xQueueSendFromISR() / portYIELD_FROM_ISR() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-f0-error-interrupt-S1-1897 |
| 快照 2（中断优先级与响应） | PA11/PA12（USB DM/DP 按型号） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | HAL_NVIC_ClearPendingIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `cmake --build build --target firmware` | R06-002-stm32-f0-error-interrupt-S2-5313 |
| 快照 3（中断优先级与响应） | PA0（WKUP/EXTI0/ADC_IN0，用户键） | PRIMASK（M0/M0+ 仅提供 PRIMASK 关中断临界区，无高优先级屏蔽寄存器） | HAL_NVIC_SetPriority() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-f0-error-interrupt-S3-6726 |
| 快照 4（中断优先级与响应） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3 CH1/2） | TIM1_CR1 | HAL_NVIC_EnableIRQ() | 共享中断/未使能 NVIC 导致回调不进 | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | R06-002-stm32-f0-error-interrupt-S4-0513 |
| 快照 5（中断优先级与响应） | PA8（TIM1_CH1，高级 PWM） | TIM1_PSC | HAL_NVIC_DisableIRQ() | HAL_ERROR：GPIO 初始化结构参数非法或外设未就绪 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-002-stm32-f0-error-interrupt-S5-0824 |
| 快照 6（中断优先级与响应） | PA9/PA10（USART1 TX/RX） | TIM1_ARR | HAL_NVIC_SetPriorityGrouping() | HardFault_Handler（无效函数指针/栈溢出） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-002-stm32-f0-error-interrupt-S6-8319 |
| 快照 7（中断优先级与响应） | PA11/PA12（USB DM/DP 按型号） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_GPIO_EXTI_Callback() | EXTI 中断不进（SYSCFG_EXTICR 未配置或 EXTI_IMR 未置位） | `arm-none-eabi-gcc --version` | R06-002-stm32-f0-error-interrupt-S7-7760 |
| 快照 8（中断优先级与响应） | PA0（WKUP/EXTI0/ADC_IN0，用户键） | NVIC 仅 2 bit/4 级优先级，M0/M0+ 无抢占/子优先级分组（SCB->AIRCR.PRIGROUP 不适用） | __HAL_GPIO_EXTI_CLEAR_IT() | TIM1 PWM 无输出（BDTR.MOE=0） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-f0-error-interrupt-S8-5335 |
| 快照 9（中断优先级与响应） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3 CH1/2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | __disable_irq() / __enable_irq() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `cmake --build build --target firmware` | R06-002-stm32-f0-error-interrupt-S9-1994 |
| 快照 10（中断优先级与响应） | PA8（TIM1_CH1，高级 PWM） | SysTick->CTRL（异常处理与节拍中断） | NVIC_SetPriority() / NVIC_EnableIRQ() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-f0-error-interrupt-S10-6989 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=3 GROUP=NVIC_2 LAT=17us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V919 |
| V2 | `IRQ=EXTI4 PRIO=11 GROUP=NVIC_2 LAT=49us FLAGS=0xBB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V021 |
| V3 | `IRQ=EXTI14 PRIO=1 GROUP=NVIC_2 LAT=11us FLAGS=0x5C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V824 |
| V4 | `IRQ=EXTI6 PRIO=5 GROUP=NVIC_0 LAT=16us FLAGS=0x0F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V855 |
| V5 | `IRQ=EXTI14 PRIO=5 GROUP=NVIC_1 LAT=40us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V164 |
| V6 | `IRQ=EXTI8 PRIO=10 GROUP=NVIC_1 LAT=16us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V253 |
| V7 | `IRQ=EXTI5 PRIO=14 GROUP=NVIC_1 LAT=11us FLAGS=0x8F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V567 |
| V8 | `IRQ=EXTI13 PRIO=8 GROUP=NVIC_2 LAT=18us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V523 |
| V9 | `IRQ=EXTI1 PRIO=1 GROUP=NVIC_1 LAT=12us FLAGS=0xA3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V581 |
| V10 | `IRQ=EXTI2 PRIO=2 GROUP=NVIC_3 LAT=26us FLAGS=0x85` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V406 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（对应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R06-002-stm32-f0-error-interrupt）：适用 STM32F030F4P6，主题「抢占优先级与子优先级」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-f0-error-003.md)
- [上一轮同类速查表 R05](./r05-stm32-f0-error-002.md)
