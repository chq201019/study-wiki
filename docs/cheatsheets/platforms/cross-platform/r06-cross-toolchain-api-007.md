---
title: "跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：定时器更新与比较中断（STM32F1 ↔ STM32G4 · R06-007）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：定时器更新与比较中断；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G4 (STM32G431CBU6) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：定时器更新与比较中断（STM32F1 ↔ STM32G4 · R06-007）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-toolchain-api-interrupt

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R06-007-cross-toolchain-api-interrupt）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R06-007-cross-toolchain-api-interrupt）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R06-007-cross-toolchain-api-interrupt）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R06-007-cross-toolchain-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：定时器更新与比较中断（本页 R06-007-cross-toolchain-api-interrupt）
- 能力口径 A：STM32F1 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-007-cross-toolchain-api-interrupt）
- 能力口径 B：STM32G4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-007-cross-toolchain-api-interrupt）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R06-007-cross-toolchain-api-interrupt）
- 核验日期：2026-12-17（本页 R06-007-cross-toolchain-api-interrupt）
- 本页编号：R06-007-cross-toolchain-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F1 ↔ STM32G4**：本页比较 STM32F1 与 STM32G4 在「定时器更新与比较中断」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本篇编号 R06-007-cross-toolchain-api-interrupt；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-007-cross-toolchain-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 NVIC_SetPriority() / NVIC_EnableIRQ() 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-toolchain-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-007-cross-toolchain-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F1：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；STM32G4：EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；SysTick->CTRL（异常处理与节拍中断）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本表 R06-007-cross-toolchain-api-interrupt）。
5. **API/命令与工具链对照**：STM32F1：HAL_NVIC_DisableIRQ()；HAL_NVIC_SetPriorityGrouping()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32G4：HAL_NVIC_DisableIRQ()；HAL_NVIC_SetPriorityGrouping()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-007-cross-toolchain-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「定时器更新与比较中断」维度并列出 STM32F1 与 STM32G4 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F1 侧与 STM32G4 侧两份最小示例，复核卡/快照/示例向量均带 R06-007-cross-toolchain-api-interrupt 定位码；调试时优先校验 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 NVIC_SetPriority() / NVIC_EnableIRQ() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-007-cross-toolchain-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F1 采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；STM32G4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-007-cross-toolchain-api-interrupt）。
8. **模块接线、探针与保护对照**：STM32F1：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；STM32G4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-007-cross-toolchain-api-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F1：RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；STM32G4：HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）；中断反复进入（EXTI->PR 或外设状态标志未清）；ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F1 的 `cmake --build build --target firmware` 与 STM32G4 的 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 留证（本篇 R06-007-cross-toolchain-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F1：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；STM32G4：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-toolchain-api-interrupt）。
11. **从 STM32F1 迁到 STM32G4 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32G4 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-007-cross-toolchain-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-cross-toolchain-api-interrupt；STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-007-cross-toolchain-api-interrupt）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F1：HAL_NVIC_DisableIRQ() | STM32G4：HAL_NVIC_DisableIRQ() | STM32F1 与 STM32G4 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（定时器更新与比较中断）。 |
| 同步/队列 API | STM32F1：HAL_NVIC_SetPriorityGrouping() | STM32G4：HAL_NVIC_SetPriorityGrouping() | STM32F1 与 STM32G4 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（定时器更新与比较中断）。 |
| 定时/时钟 API | STM32F1：HAL_GPIO_EXTI_Callback() | STM32G4：HAL_GPIO_EXTI_Callback() | STM32F1 与 STM32G4 的差异：按 RM 设置分组后统一初始化各外设优先级；按 RM 设置分组后统一初始化各外设优先级；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（定时器更新与比较中断）。 |
| 中断/看门狗 API | STM32F1：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | STM32G4：优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | STM32F1 与 STM32G4 的差异：STM32F1 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；STM32G4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（定时器更新与比较中断）。 |
| 错误处理/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | STM32G4：arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text' | STM32F1 与 STM32G4 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；对照两侧寄存器/接口/命令后再在 STM32G4 侧跑最小验证（定时器更新与比较中断）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 STM32G4 对应 API，核对栈单位、内核与内存模型（定时器更新与比较中断） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | 列出中断源表并按 STM32G4 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32G4 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | 对照 STM32G4 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | 把 STM32F1 静态配置迁移到 STM32G4 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-007 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 定时器更新与比较中断
#include "stm32f1xx_hal.h"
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

### STM32G4 侧片段

```c
// STM32G4 · STM32G431CBU6 · R06-007 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
// 主题: 定时器更新与比较中断
#include "stm32g4xx_hal.h"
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

处理 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「定时器更新与比较中断」时，把 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 作为入口、NVIC_SetPriority() / NVIC_EnableIRQ() 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-007-cross-toolchain-api-interrupt）。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-cross-toolchain-api-interrupt）。

## 易错点与边界条件

- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设定）（本表 R06-007-cross-toolchain-api-interrupt 观察项）。
- 中断反复进入（EXTI->PR 或外设状态标志未清）（本篇 R06-007-cross-toolchain-api-interrupt 观察项）。
- ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁（本篇 R06-007-cross-toolchain-api-interrupt 观察项）。
- 复现边界：R06-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-007-cross-toolchain-api-interrupt）。
- 版本边界：R06-007-cross-toolchain-api-interrupt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-cross-toolchain-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-toolchain-api-interrupt 迁移前先核对「定时器更新与比较中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 与 NVIC_SetPriority() / NVIC_EnableIRQ()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F1 迁到 STM32G4 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F1 与 STM32G4 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 与 NVIC_SetPriority() / NVIC_EnableIRQ() 的差异（R06-007-cross-toolchain-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F1 的时钟树、中断优先级与看门狗配置改写为 STM32G4 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-toolchain-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F1 的 HAL_NVIC_DisableIRQ() 改写为 STM32G4 的 HAL_NVIC_DisableIRQ()，迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-toolchain-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 RCC 外设时钟未使能，寄存器写入无效 与 HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未配置），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 留证并定位（R06-007-cross-toolchain-api-interrupt）。
- 步骤 5（验证/回归）：在 STM32G4 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-toolchain-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「定时器更新与比较中断」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并查验 `NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）` 的读回值（R06-007-cross-toolchain-api-interrupt）。
- 任务 B：以 NVIC_SetPriority() / NVIC_EnableIRQ() 作交叉核对，对照 `SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）` 与 `PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-toolchain-api-interrupt）。
- 任务 C：构造「EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-toolchain-api-interrupt）。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-007｜本表 R06-007-cross-toolchain-api-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: 定时器更新与比较中断 | 域: 中断优先级与响应 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA8/PA9/PA10/PA11（TIM1_CH1–4）；PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） / PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的复用、电平、调试口与时钟约束 | R06-007-P688 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 1 ms；超时示例 1888 ms | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） / TIM1_PSC；示例位域 0x18，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-007-R720 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2351 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T355 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（EXTI->PR 或外设状态标志未清）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E682 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32F1 ↔ STM32G4；保留日志/波形/寄存器读回与版本 | R06-007-C776 |

- 本页核对顺序：PA8/PA9/PA10/PA11（TIM1_CH1–4） → PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） → 中断反复进入（EXTI->PR 或外设状态标志未清） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-toolchain-api-interrupt）。
- 本页唯一编号：R06-007-cross-toolchain-api-interrupt-8553；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）（本页 R06-007-cross-toolchain-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | TIM1_ARR | HAL_GPIO_EXTI_Callback() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-007-cross-toolchain-api-interrupt-S1-2944 |
| 快照 2（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装） | __HAL_GPIO_EXTI_CLEAR_IT() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-toolchain-api-interrupt-S2-1792 |
| 快照 3（中断优先级与响应） | PA13/PA14（SWD） | SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定配置） | __disable_irq() / __enable_irq() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R06-007-cross-toolchain-api-interrupt-S3-0197 |
| 快照 4（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除） | NVIC_SetPriority() / NVIC_EnableIRQ() | HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未配置） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | R06-007-cross-toolchain-api-interrupt-S4-1863 |
| 快照 5（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | SysTick->CTRL（异常处理与节拍中断） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 中断反复进入（EXTI->PR 或外设状态标志未清） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R06-007-cross-toolchain-api-interrupt-S5-4142 |
| 快照 6（中断优先级与响应） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） | xQueueSendFromISR() / portYIELD_FROM_ISR() | ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` | R06-007-cross-toolchain-api-interrupt-S6-8056 |
| 快照 7（中断优先级与响应） | PA8/PA9/PA10/PA11（TIM1_CH1–4） | PRIMASK / BASEPRI / FAULTMASK（临界区与中断屏蔽，FreeRTOS portENTER_CRITICAL 使用） | HAL_NVIC_ClearPendingIRQ() | 优先级分组设置与 FreeRTOS 期望不一致导致临界区失效 | `arm-none-eabi-gcc --version` | R06-007-cross-toolchain-api-interrupt-S7-4567 |
| 快照 8（中断优先级与响应） | PA13/PA14（SWD） | TIM1_CR1 | HAL_NVIC_SetPriority() | 共享中断/未使能 NVIC 导致回调不进 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-007-cross-toolchain-api-interrupt-S8-8104 |
| 快照 9（中断优先级与响应） | PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1） | TIM1_PSC | HAL_NVIC_EnableIRQ() | HardFault_Handler（FPU 上下文/非法访问/栈溢出） | `cmake --build build --target firmware` | R06-007-cross-toolchain-api-interrupt-S9-8954 |
| 快照 10（中断优先级与响应） | PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | TIM1_ARR | HAL_NVIC_DisableIRQ() | EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-007-cross-toolchain-api-interrupt-S10-6383 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=11 GROUP=NVIC_1 LAT=31us FLAGS=0x41` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V895 |
| V2 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_0 LAT=23us FLAGS=0x73` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V183 |
| V3 | `IRQ=EXTI1 PRIO=13 GROUP=NVIC_0 LAT=45us FLAGS=0x80` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V214 |
| V4 | `IRQ=EXTI12 PRIO=7 GROUP=NVIC_2 LAT=33us FLAGS=0xA8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V945 |
| V5 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_0 LAT=7us FLAGS=0xF1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V226 |
| V6 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_2 LAT=37us FLAGS=0x4D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V561 |
| V7 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_0 LAT=25us FLAGS=0x1E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V078 |
| V8 | `IRQ=EXTI14 PRIO=7 GROUP=NVIC_2 LAT=35us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V046 |
| V9 | `IRQ=EXTI0 PRIO=9 GROUP=NVIC_2 LAT=21us FLAGS=0xB4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V141 |
| V10 | `IRQ=EXTI10 PRIO=1 GROUP=NVIC_2 LAT=49us FLAGS=0x61` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V803 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-007-cross-toolchain-api-interrupt）：适用 STM32F1 ↔ STM32G4，主题「定时器更新与比较中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-toolchain-api-008.md)
- [上一轮同类速查表 R05](./r05-cross-toolchain-api-007.md)
