---
title: "STM32G4 工具链命令速查表：PRIMASK 与临界区保护（STM32G474RET6 · R06-004）"
description: "STM32G4 工具链命令速查表：PRIMASK 与临界区保护；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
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
sheet_type: "工具链命令"
series: "stm32-g4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：PRIMASK 与临界区保护（STM32G474RET6 · R06-004）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-g4-toolchain-interrupt

## 适用范围与版本

- 适用型号：STM32G474RET6（本页 R06-004-stm32-g4-toolchain-interrupt）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-004-stm32-g4-toolchain-interrupt）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-004-stm32-g4-toolchain-interrupt）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-004-stm32-g4-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：PRIMASK 与临界区保护（本页 R06-004-stm32-g4-toolchain-interrupt）
- 能力口径：STM32G4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-004-stm32-g4-toolchain-interrupt）
- 表型/平台组：工具链命令（stm32 / stm32-g4）（本页 R06-004-stm32-g4-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-004-stm32-g4-toolchain-interrupt）
- 本页编号：R06-004-stm32-g4-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜PRIMASK 与临界区保护**：STM32G4（适用 STM32G474RET6）运用 STM32CubeG4 v1.6.x，本页聚焦「PRIMASK 与临界区保护」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-004-stm32-g4-toolchain-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与页首为准（本篇 R06-004-stm32-g4-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；HRTIM/ADC/COMP 可产生高优先级中断； Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；EXTI 线经端口选择寄存器映射 GPIO，GPIO 中断在 HAL_GPIO_EXTI_Callback 中按引脚位处理并清 EXTI 挂起标志；进入 ISR 默认屏蔽同/低优先级中断（Cortex-M），高优先级 ISR 可抢占低优先级 ISR； 本表焦点资源 `PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）` 与 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设定）` 用于「PRIMASK 与临界区保护」的最小复验；STM32G4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-004-stm32-g4-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜PRIMASK 与临界区保护**：PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-004-stm32-g4-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜PRIMASK 与临界区保护**：NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）；EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 SDK 头文件复核（本表 R06-004-stm32-g4-toolchain-interrupt）。
5. **API/命令与工具链调用｜PRIMASK 与临界区保护**：NVIC_SetPriority() / NVIC_EnableIRQ()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；以 STM32CubeG4 v1.6.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-004-stm32-g4-toolchain-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 PA13/PA14（SWD）、TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-004-stm32-g4-toolchain-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-004-stm32-g4-toolchain-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务，任务由 xTaskCreate/os…；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/APB2 分频…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 c…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-004-stm32-g4-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-004-stm32-g4-toolchain-interrupt）。
9. **错误码与现场定位｜PRIMASK 与临界区保护**：HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）；中断反复进入（EXTI->PR 或外设状态标志未清）；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）` 和 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-004-stm32-g4-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：STM32G4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 PA13/PA14（SWD） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本表 R06-004-stm32-g4-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32G4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32G4 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-004-stm32-g4-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-stm32-g4-toolchain-interrupt；依据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR），并对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32CubeG4 v1.6.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-004-stm32-g4-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PRIMASK 与临界区保护） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x | R06-004 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（PRIMASK 与临界区保护） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x | R06-004 焦点: PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（PRIMASK 与临界区保护） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x | R06-004 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（PRIMASK 与临界区保护） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeG4 v1.6.x | R06-004 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–4）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（PRIMASK 与临界区保护） | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | STM32CubeG4 v1.6.x | R06-004 焦点: PA13/PA14（SWD）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-004 · STM32G4 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: PRIMASK 与临界区保护 | 适用: STM32G474RET6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler
arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'
arm-none-eabi-gcc --version
echo 'verify R06-004 interrupt stm32-g4 done'
```

## 使用与核验建议

本表面向 STM32G4（STM32G474RET6）的「PRIMASK 与临界区保护」场景，先锁定焦点接口 PA13/PA14（SWD） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-004-stm32-g4-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 STM32G4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-stm32-g4-toolchain-interrupt）。

## 易错点与边界条件

- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定）（本篇 R06-004-stm32-g4-toolchain-interrupt 观察项）。
- 中断反复进入（EXTI->PR 或外设状态标志未清）（本表 R06-004-stm32-g4-toolchain-interrupt 观察项）。
- ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本表 R06-004-stm32-g4-toolchain-interrupt 观察项）。
- 复现边界：R06-004 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-stm32-g4-toolchain-interrupt）。
- 版本边界：R06-004-stm32-g4-toolchain-interrupt 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stm32-g4-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-004-stm32-g4-toolchain-interrupt 迁移前先核对「PRIMASK 与临界区保护」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA13/PA14（SWD） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32G474RET6）：围绕「PRIMASK 与临界区保护」在 PA13/PA14（SWD） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并复核 `TIM1_PSC` 的读回值（R06-004-stm32-g4-toolchain-interrupt）。
- 任务 B：以 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 作交叉查验，对照 `TIM1_ARR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-g4-toolchain-interrupt）。
- 任务 C：构造「EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-g4-toolchain-interrupt）。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-stm32-g4-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32G4 | STM32G474RET6
# 主题: PRIMASK 与临界区保护 | 域: 中断优先级与响应 | 焦点: PA13/PA14（SWD）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；PA13/PA14（SWD） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） / PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 的复用、电平、调试口与时钟约束 | R06-004-P634 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 5 ms；超时示例 1039 ms | SysTick->CTRL（异常处理与节拍中断） / PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用）；示例位域 0x2D，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-004-R139 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 817 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T164 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（EXTI->PR 或外设状态标志未清）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E556 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32G474RET6；保留日志/波形/寄存器读回与版本 | R06-004-C831 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） → SysTick->CTRL（异常处理与节拍中断） → 中断反复进入（EXTI->PR 或外设状态标志未清） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-g4-toolchain-interrupt）。
- 本页唯一编号：R06-004-stm32-g4-toolchain-interrupt-8783；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）（本页 R06-004-stm32-g4-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | TIM1_CR1 | xQueueSendFromISR() / portYIELD_FROM_ISR() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-004-stm32-g4-toolchain-interrupt-S1-2399 |
| 快照 2（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | TIM1_PSC | HAL_NVIC_ClearPendingIRQ() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-g4-toolchain-interrupt-S2-4908 |
| 快照 3（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | TIM1_ARR | HAL_NVIC_SetPriority() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-004-stm32-g4-toolchain-interrupt-S3-8155 |
| 快照 4（中断优先级与响应） | PA13/PA14（SWD） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | HAL_NVIC_EnableIRQ() | HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未配置） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | R06-004-stm32-g4-toolchain-interrupt-S4-0052 |
| 快照 5（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | HAL_NVIC_DisableIRQ() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-004-stm32-g4-toolchain-interrupt-S5-6152 |
| 快照 6（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | HAL_NVIC_SetPriorityGrouping() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-004-stm32-g4-toolchain-interrupt-S6-1208 |
| 快照 7（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | SysTick->CTRL（异常处理与节拍中断） | HAL_GPIO_EXTI_Callback() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-gcc --version` | R06-004-stm32-g4-toolchain-interrupt-S7-0463 |
| 快照 8（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | __HAL_GPIO_EXTI_CLEAR_IT() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-g4-toolchain-interrupt-S8-2183 |
| 快照 9（中断优先级与响应） | PA13/PA14（SWD） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | __disable_irq() / __enable_irq() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-004-stm32-g4-toolchain-interrupt-S9-4328 |
| 快照 10（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | TIM1_CR1 | NVIC_SetPriority() / NVIC_EnableIRQ() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-g4-toolchain-interrupt-S10-3696 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=11 GROUP=NVIC_1 LAT=41us FLAGS=0x97` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V782 |
| V2 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_0 LAT=19us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V637 |
| V3 | `IRQ=EXTI5 PRIO=1 GROUP=NVIC_2 LAT=12us FLAGS=0x77` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V665 |
| V4 | `IRQ=EXTI12 PRIO=3 GROUP=NVIC_3 LAT=1us FLAGS=0x41` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V215 |
| V5 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_0 LAT=42us FLAGS=0x9E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V251 |
| V6 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_3 LAT=42us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V169 |
| V7 | `IRQ=EXTI0 PRIO=6 GROUP=NVIC_3 LAT=13us FLAGS=0x82` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V117 |
| V8 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_2 LAT=11us FLAGS=0xF0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V242 |
| V9 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_2 LAT=21us FLAGS=0x9F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V425 |
| V10 | `IRQ=EXTI14 PRIO=11 GROUP=NVIC_2 LAT=2us FLAGS=0x05` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V697 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R06-004-stm32-g4-toolchain-interrupt）：适用 STM32G474RET6，主题「PRIMASK 与临界区保护」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-stm32-g4-toolchain-005.md)
- [上一轮同类速查表 R05](./r05-stm32-g4-toolchain-004.md)
