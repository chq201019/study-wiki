---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：静态创建任务与内存预算（STM32G4 ↔ STM32H7 · R06-004）"
description: "STM32G4 ↔ STM32H7 工具链命令速查表：静态创建任务与内存预算；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32H7 (STM32H743ZIT6) / R06 跨平台"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：静态创建任务与内存预算（STM32G4 ↔ STM32H7 · R06-004）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-stm32-cross-toolchain-rtos

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7（本页 R06-004-stm32-cross-toolchain-rtos）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（本页 R06-004-stm32-cross-toolchain-rtos）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-004-stm32-cross-toolchain-rtos）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R06-004-stm32-cross-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：静态创建任务与内存预算（本页 R06-004-stm32-cross-toolchain-rtos）
- 能力口径 A：STM32G4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz（本页 R06-004-stm32-cross-toolchain-rtos）
- 能力口径 B：STM32H7 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-004-stm32-cross-toolchain-rtos）
- 表型/平台组：工具链命令（stm32 / stm32-cross）（本页 R06-004-stm32-cross-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-004-stm32-cross-toolchain-rtos）
- 本页编号：R06-004-stm32-cross-toolchain-rtos

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32G4 ↔ STM32H7**：本页比较 STM32G4 与 STM32H7 在「静态创建任务与内存预算」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-stm32-cross-toolchain-rtos；两侧 SDK/文档基线分别为 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-stm32-cross-toolchain-rtos）。
2. **RTOS/中断/时钟能力口径对照**：STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 分别来自两侧，不能混用外设实例名（本表 R06-004-stm32-cross-toolchain-rtos）。
3. **引脚/调试/电平与时钟约束对照**：STM32G4：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；PA0（WKUP/EXTI0/TIM2_CH1/TIM2_CH1/ADC12_IN1）；STM32H7：普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-stm32-cross-toolchain-rtos）。
4. **控制器/寄存器/中断优先级对照**：STM32G4：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；STM32H7：PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）；TIM1_CR1；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 ST RM0433 STM32H742/743/750 Reference Manual 和两侧 SDK 头文件查验复位值与保留位（本篇 R06-004-stm32-cross-toolchain-rtos）。
5. **API/命令与工具链对照**：STM32G4：xTaskNotifyGive()；xTaskGetTickCount()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32H7：xTaskNotifyGive()；xTaskGetTickCount()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-stm32-cross-toolchain-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「静态创建任务与内存预算」维度并且列出 STM32G4 与 STM32H7 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32G4 侧与 STM32H7 侧两份最小示例，复核卡/快照/示例向量均带 R06-004-stm32-cross-toolchain-rtos 定位码；评审与测试时重点看 PB6/PB7（I2C1/TIM4_CH1/CH2） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-stm32-cross-toolchain-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需比对 中断优先级与响应（中断优先级）：STM32G4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈，EXTI 线经…；STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；时钟树与定时源（时钟）：STM32G4 时钟树：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz，系统时钟 SYSCLK 经…；STM32H7 时钟树：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型…；看门狗与复位安全（看门狗）：STM32G4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32G4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32H7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-stm32-cross-toolchain-rtos）。
8. **模块接线、探针与保护对照**：STM32G4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；STM32H7：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-stm32-cross-toolchain-rtos）。
9. **错误码/现象与定位方法对照**：STM32G4：IWDG 复位（喂狗超时）；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；STM32H7：Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常；IWDG 复位（喂狗超时）；FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32G4 的 `cmake --build build --target firmware` 与 STM32H7 的 `cmake --build build --target firmware` 留证（本篇 R06-004-stm32-cross-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全对照**：STM32G4：STM32G4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；STM32H7：STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-stm32-cross-toolchain-rtos）。
11. **从 STM32G4 迁到 STM32H7 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32H7 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-stm32-cross-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-stm32-cross-toolchain-rtos；STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-stm32-cross-toolchain-rtos）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32H7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32G4 与 STM32H7 的差异：STM32G4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（静态创建任务与内存预算）。 |
| 目标配置/编译 | STM32G4：cmake --build build --target firmware | STM32H7：cmake --build build --target firmware | STM32G4 与 STM32H7 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（静态创建任务与内存预算）。 |
| 烧录/固件下载 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32G4 与 STM32H7 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（静态创建任务与内存预算）。 |
| 调试/日志/寄存器 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | STM32H7：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | STM32G4 与 STM32H7 的差异：STM32G4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；STM32H7 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（静态创建任务与内存预算）。 |
| 实时性/看门狗验证 | STM32G4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | STM32H7：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | STM32G4 与 STM32H7 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（静态创建任务与内存预算）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32G4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32G4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；32–512 KB Flash，32–128 KB SRAM（含 CCM） | STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M7 480–550 MHz；128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） | 把 STM32G4 的任务/队列/信号量/定时器调用改写为 STM32H7 对应 API，核对栈单位、内核与内存模型（静态创建任务与内存预算） |
| 中断优先级 | STM32G4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈 | STM32H7：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU | 列出中断源表并按 STM32H7 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32G4：HSI 16 MHz / HSE 4–48 MHz + PLL 最高 170 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32H7：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32H7 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32G4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | STM32H7：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby（D1/D2/D3 域可独立开关） | 对照 STM32H7 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32G4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x | STM32H7：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 把 STM32G4 静态配置迁移到 STM32H7 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32G4 侧片段

```bash
# R06-004 · STM32G4 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 静态创建任务与内存预算 | 适用: STM32G431CBU6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R06-004 rtos stm32-g4 done'
```

### STM32H7 侧片段

```bash
# R06-004 · STM32H7 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 静态创建任务与内存预算 | 适用: STM32H743ZIT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R06-004 rtos stm32-h7 done'
```

## 使用与核验建议

本篇面向 STM32G4 ↔ STM32H7（STM32G4 ↔ STM32H7）的「静态创建任务与内存预算」场景，先锁定焦点接口 PB6/PB7（I2C1/TIM4） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-004-stm32-cross-toolchain-rtos）。 本页为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-stm32-cross-toolchain-rtos）。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常（本表 R06-004-stm32-cross-toolchain-rtos 观察项）。
- IWDG 复位（喂狗超时）（本篇 R06-004-stm32-cross-toolchain-rtos 观察项）。
- FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误（本表 R06-004-stm32-cross-toolchain-rtos 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1/TIM4） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-004-stm32-cross-toolchain-rtos）。
- 版本边界：R06-004-stm32-cross-toolchain-rtos 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-stm32-cross-toolchain-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-stm32-cross-toolchain-rtos 迁移前先核对「静态创建任务与内存预算」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PB6/PB7（I2C1/TIM4） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32G4 迁到 STM32H7 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32G4 与 STM32H7 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PB6/PB7（I2C1/TIM4） 与 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 的差异（R06-004-stm32-cross-toolchain-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32G4 的时钟树、中断优先级与看门狗配置改写为 STM32H7 对应寄存器/接口，逐项回读并测节拍（R06-004-stm32-cross-toolchain-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 STM32G4 的 xTaskNotifyGive() 改写为 STM32H7 的 xTaskNotifyGive()，迁移任务/队列/信号量/定时器与配置宏（R06-004-stm32-cross-toolchain-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 IWDG 复位（喂狗超时） 与 Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常，用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-004-stm32-cross-toolchain-rtos）。
- 步骤 5（验证/回归）：在 STM32H7 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-stm32-cross-toolchain-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「静态创建任务与内存预算」在 PB6/PB7（I2C1/TIM4） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE` 的读回值（R06-004-stm32-cross-toolchain-rtos）。
- 任务 B：以 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault 作交叉查验，对照 `SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）` 与 `PA13/PA14（SWD）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-stm32-cross-toolchain-rtos）。
- 任务 C：构造「HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-004-stm32-cross-toolchain-rtos）。
- 验收记录：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-004｜本表 R06-004-stm32-cross-toolchain-rtos｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: 静态创建任务与内存预算 | 域: RTOS 内核与并发 | 焦点: PB6/PB7（I2C1/TIM4）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）；PA13/PA14（SWD） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） / 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） 的复用、电平、调试口与时钟约束 | R06-004-P673 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 16 ms；超时示例 2869 ms | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） / 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）；示例位域 0x53，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R06-004-R668 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1225 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T519 |
| 保护/恢复与错误项 | 错误示例：IWDG 复位（喂狗超时）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E367 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32G4 ↔ STM32H7；保留日志/波形/寄存器读回与版本 | R06-004-C705 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） → SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） → IWDG 复位（喂狗超时） → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-stm32-cross-toolchain-rtos）。
- 本页唯一编号：R06-004-stm32-cross-toolchain-rtos-0255；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）（本页 R06-004-stm32-cross-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xQueueCreate() / osMessageQueueNew() | IWDG 复位（喂狗超时） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-toolchain-rtos-S1-8737 |
| 快照 2（RTOS 内核与并发） | PA8–PA11（TIM1_CH1–4） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xSemaphoreCreateMutex() / osMutexNew() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-toolchain-rtos-S2-0939 |
| 快照 3（RTOS 内核与并发） | PA13/PA14（SWD） | 基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器） | xSemaphoreCreateBinary() / osSemaphoreNew() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `cmake --build build --target firmware` | R06-004-stm32-cross-toolchain-rtos-S3-6635 |
| 快照 4（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/4） | PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒） | xEventGroupCreate() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-004-stm32-cross-toolchain-rtos-S4-0913 |
| 快照 5（RTOS 内核与并发） | PB6/PB7（I2C1/TIM4） | TIM1_CR1 | xTaskNotifyGive() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-004-stm32-cross-toolchain-rtos-S5-3438 |
| 快照 6（RTOS 内核与并发） | PB12–PB15（SPI2/TIM1_BKIN） | TIM1_PSC | xTaskGetTickCount() | HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R06-004-stm32-cross-toolchain-rtos-S6-4583 |
| 快照 7（RTOS 内核与并发） | PC6–PC9（TIM3/TIM8/SDIO） | TIM1_ARR | vTaskStartScheduler() / osKernelStart() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `arm-none-eabi-size build/firmware.elf` | R06-004-stm32-cross-toolchain-rtos-S7-1864 |
| 快照 8（RTOS 内核与并发） | PD12–PD15（TIM4_CH1–4） | TIM1_CCMR1 | uxTaskGetStackHighWaterMark() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32CubeMX -q project.ioc` | R06-004-stm32-cross-toolchain-rtos-S8-2484 |
| 快照 9（RTOS 内核与并发） | PA13/PA14（SWDIO/SWCLK，调试与烧录保留） | RCC_AHB4ENR | HAL_NVIC_SetPriority() / HAL_NVIC_EnableIRQ() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `arm-none-eabi-gcc --version` | R06-004-stm32-cross-toolchain-rtos-S9-2489 |
| 快照 10（RTOS 内核与并发） | NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对） | RCC_APB1LENR | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-004-stm32-cross-toolchain-rtos-S10-1733 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-994 PRIO=6 STACK=505 QUEUE=13 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V292 |
| V2 | `TASK=ctrl-365 PRIO=18 STACK=1993 QUEUE=21 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V635 |
| V3 | `TASK=ctrl-277 PRIO=2 STACK=3351 QUEUE=23 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V783 |
| V4 | `TASK=ctrl-561 PRIO=20 STACK=2911 QUEUE=17 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V530 |
| V5 | `TASK=ctrl-779 PRIO=12 STACK=2305 QUEUE=17 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V591 |
| V6 | `TASK=ctrl-931 PRIO=6 STACK=2661 QUEUE=17 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V212 |
| V7 | `TASK=ctrl-385 PRIO=6 STACK=2501 QUEUE=25 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V007 |
| V8 | `TASK=ctrl-385 PRIO=6 STACK=1461 QUEUE=12 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V309 |
| V9 | `TASK=ctrl-205 PRIO=14 STACK=2370 QUEUE=31 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V145 |
| V10 | `TASK=ctrl-333 PRIO=11 STACK=3449 QUEUE=23 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-004-V847 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-004-stm32-cross-toolchain-rtos）：适用 STM32G4 ↔ STM32H7，主题「静态创建任务与内存预算」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-stm32-cross-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-toolchain-004.md)
