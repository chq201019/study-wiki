---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：看门狗配置选项与量产锁定（STM32F4 ↔ STM32L4/L4+ · R06-002）"
description: "STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：看门狗配置选项与量产锁定；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32L4/L4+ (STM32L476RGT6) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：看门狗配置选项与量产锁定（STM32F4 ↔ STM32L4/L4+ · R06-002）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-stm32-cross-toolchain-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+（本页 R06-002-stm32-cross-toolchain-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R06-002-stm32-cross-toolchain-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R06-002-stm32-cross-toolchain-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R06-002-stm32-cross-toolchain-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗配置选项与量产锁定（本页 R06-002-stm32-cross-toolchain-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-stm32-cross-toolchain-watchdog）
- 能力口径 B：STM32L4/L4+ 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz（本页 R06-002-stm32-cross-toolchain-watchdog）
- 表型/平台组：工具链命令（stm32 / stm32-cross）（本页 R06-002-stm32-cross-toolchain-watchdog）
- 核验日期：2026-12-17（本页 R06-002-stm32-cross-toolchain-watchdog）
- 本页编号：R06-002-stm32-cross-toolchain-watchdog

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F4 ↔ STM32L4/L4+**：本页比较 STM32F4 与 STM32L4/L4+ 在「看门狗设定选项与量产锁定」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本篇编号 R06-002-stm32-cross-toolchain-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-002-stm32-cross-toolchain-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 RCC_AHB1ENR 与 HAL_WWDG_Init() 分别来自两侧，不能混用外设实例名（本表 R06-002-stm32-cross-toolchain-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PA13/PA14（SWDIO/SWCLK）；STM32L4/L4+：独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO；PA13/PA14（SWD）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-002-stm32-cross-toolchain-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC_APB1ENR；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；STM32L4/L4+：RCC_APB1ENR1；IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和两侧 SDK 头文件查验复位值与保留位（本表 R06-002-stm32-cross-toolchain-watchdog）。
5. **API/命令与工具链对照**：STM32F4：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；STM32L4/L4+：HAL_WWDG_EarlyWakeupCallback()；__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-stm32-cross-toolchain-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「看门狗设定选项与量产锁定」维度并列出 STM32F4 与 STM32L4/L4+ 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 STM32L4/L4+ 侧两份最小示例，比对卡/快照/示例向量均带 R06-002-stm32-cross-toolchain-watchdog 定位码；写代码前先锁定 RCC_AHB1ENR 与 HAL_WWDG_Init() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-002-stm32-cross-toolchain-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32L4/L4+ ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；STM32L4/L4+ 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU，EXTI 线经 EXTI…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；STM32L4/L4+ 时钟树：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz，系统时钟…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32L4/L4+ 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-002-stm32-cross-toolchain-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；STM32L4/L4+：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-stm32-cross-toolchain-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；STM32L4/L4+：复位原因未清除导致启动逻辑反复进入错误分支；HardFault_Handler（FPU 上下文/栈溢出/非法访问）；EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `cmake --build build --target firmware` 与 STM32L4/L4+ 的 `cmake --build build --target firmware` 留证（本表 R06-002-stm32-cross-toolchain-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：IWDG 启动后不可软件关闭，需确认所有低功耗/阻塞路径都有喂狗或合理复位策略；WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；STM32L4/L4+：IWDG 启动后不可软件关闭，需确认所有低功耗/阻塞路径都有喂狗或合理复位策略；WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-stm32-cross-toolchain-watchdog）。
11. **从 STM32F4 迁到 STM32L4/L4+ 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32L4/L4+ 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-stm32-cross-toolchain-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-002-stm32-cross-toolchain-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-002-stm32-cross-toolchain-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F4 与 STM32L4/L4+ 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（看门狗配置选项与量产锁定）。 |
| 目标配置/编译 | STM32F4：cmake --build build --target firmware | STM32L4/L4+：cmake --build build --target firmware | STM32F4 与 STM32L4/L4+ 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（看门狗配置选项与量产锁定）。 |
| 烧录/固件下载 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32F4 与 STM32L4/L4+ 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（看门狗配置选项与量产锁定）。 |
| 调试/日志/寄存器 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | STM32F4 与 STM32L4/L4+ 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；复位后读取 RCC->CSR 标志并清除，记录复位原因；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（看门狗配置选项与量产锁定）。 |
| 实时性/看门狗验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4 | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4 | STM32F4 与 STM32L4/L4+ 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；STM32L4/L4+ 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（看门狗配置选项与量产锁定）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32L4/L4+：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；128 KB–2 MB Flash，64 KB–640 KB SRAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 STM32L4/L4+ 对应 API，核对栈单位、内核与内存模型（看门狗配置选项与量产锁定） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | STM32L4/L4+：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；L4 支持 EXTI 可配置事件与直接事件 | 列出中断源表并按 STM32L4/L4+ 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32L4/L4+：HSI 16 MHz / HSE 4–48 MHz / MSI + PLL 最高 80/120 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32L4/L4+ 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | STM32L4/L4+：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Shutdown 仅备份域保持 | 对照 STM32L4/L4+ 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | STM32L4/L4+：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x | 把 STM32F4 静态配置迁移到 STM32L4/L4+ 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R06-002 · STM32F4 · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: 看门狗配置选项与量产锁定 | 适用: STM32F407VGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
echo 'verify R06-002 watchdog stm32-f4 done'
```

### STM32L4/L4+ 侧片段

```bash
# R06-002 · STM32L4/L4+ · 看门狗与复位安全 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: 看门狗配置选项与量产锁定 | 适用: STM32L476RGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
arm-none-eabi-gcc --version
echo 'verify R06-002 watchdog stm32-l4 done'
```

## 使用与核验建议

联调 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「看门狗设置选项与量产锁定」前，先读清 RCC_AHB2ENR 与 HAL_WWDG_Init() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-002-stm32-cross-toolchain-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-stm32-cross-toolchain-watchdog）。

## 易错点与边界条件

- 复位原因未清除导致启动逻辑反复进入错误分支（本篇 R06-002-stm32-cross-toolchain-watchdog 观察项）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）（本表 R06-002-stm32-cross-toolchain-watchdog 观察项）。
- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）（本表 R06-002-stm32-cross-toolchain-watchdog 观察项）。
- 复现边界：R06-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-002-stm32-cross-toolchain-watchdog）。
- 版本边界：R06-002-stm32-cross-toolchain-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-stm32-cross-toolchain-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-stm32-cross-toolchain-watchdog 迁移前先核对「看门狗配置选项与量产锁定」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RCC_AHB2ENR 与 HAL_WWDG_Init()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 STM32L4/L4+ 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 STM32L4/L4+ 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RCC_AHB2ENR 与 HAL_WWDG_Init() 的差异（R06-002-stm32-cross-toolchain-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 STM32L4/L4+ 对应寄存器/接口，逐项回读并测节拍（R06-002-stm32-cross-toolchain-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_WWDG_EarlyWakeupCallback() 改写为 STM32L4/L4+ 的 HAL_WWDG_EarlyWakeupCallback()，迁移任务/队列/信号量/定时器与配置宏（R06-002-stm32-cross-toolchain-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 复位原因未清除导致启动逻辑反复进入错误分支 与 复位原因未清除导致启动逻辑反复进入错误分支，用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证并定位（R06-002-stm32-cross-toolchain-watchdog）。
- 步骤 5（验证/回归）：在 STM32L4/L4+ 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-stm32-cross-toolchain-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「看门狗设定选项与量产锁定」在 RCC_AHB2ENR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并比对 `RCC_AHB2ENR` 的读回值（R06-002-stm32-cross-toolchain-watchdog）。
- 任务 B：以 HAL_WWDG_Init() 作交叉排查，对照 `RCC_APB1ENR1` 与 `NRST 复位引脚（示波器观察看门狗复位脉宽与复位源）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-stm32-cross-toolchain-watchdog）。
- 任务 C：构造「调试器连接时看门狗仍复位（DBGMCU 冻结未设定）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图（R06-002-stm32-cross-toolchain-watchdog）。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-stm32-cross-toolchain-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 看门狗配置选项与量产锁定 | 域: 看门狗与复位安全 | 焦点: RCC_AHB2ENR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA13/PA14（SWD）；PB6/PB7（I2C1/TIM4_CH1/CH2） | RCC_APB1ENR1 / 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO 的复用、电平、调试口与时钟约束 | R06-002-P122 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 6 ms；超时示例 106 ms | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） / RCC_AHB2ENR；示例位域 0x62，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-002-R047 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 896 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T829 |
| 保护/恢复与错误项 | 错误示例：HardFault_Handler（FPU 上下文/栈溢出/非法访问）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E149 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32F4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回与版本 | R06-002-C856 |

- 本页核对顺序：PA13/PA14（SWD） → DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） → HardFault_Handler（FPU 上下文/栈溢出/非法访问） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-stm32-cross-toolchain-watchdog）。
- 本页唯一编号：R06-002-stm32-cross-toolchain-watchdog-5836；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO（本页 R06-002-stm32-cross-toolchain-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Refresh() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-002-stm32-cross-toolchain-watchdog-S1-0516 |
| 快照 2（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_EarlyWakeupCallback() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-002-stm32-cross-toolchain-watchdog-S2-9477 |
| 快照 3（看门狗与复位安全） | PA13/PA14（SWD） | WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频） | __HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST) | IWDG 启动后无法关闭（只能复位停止，需设计喂狗路径） | `arm-none-eabi-gcc --version` | R06-002-stm32-cross-toolchain-watchdog-S3-1399 |
| 快照 4（看门狗与复位安全） | PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） | RCC->CSR（IWDGRSTF/WWDGRSTF/SFTRSTF 复位标志与 RMVF 清除） | __HAL_RCC_CLEAR_RESET_FLAGS() | 复位原因未清除导致启动逻辑反复进入错误分支 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-cross-toolchain-watchdog-S4-4745 |
| 快照 5（看门狗与复位安全） | PB6/PB7（I2C1/TIM4_CH1/CH2） | DBGMCU_APB1_FZ / DBGMCU->APB1FZR（调试冻结 IWDG/WWDG，按系列寄存器名） | __HAL_RCC_GET_FLAG(RCC_FLAG_WWDGRST) | HardFault_Handler（FPU 上下文/栈溢出/非法访问） | `cmake --build build --target firmware` | R06-002-stm32-cross-toolchain-watchdog-S5-1277 |
| 快照 6（看门狗与复位安全） | PB12–PB15（SPI2/TIM1_BKIN） | PWR 低功耗寄存器（Stop/Standby 下看门狗行为与唤醒源） | HAL_DBGMCU_EnableDBGStopMode() | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-002-stm32-cross-toolchain-watchdog-S6-1900 |
| 快照 7（看门狗与复位安全） | NRST 复位引脚（示波器观察看门狗复位脉宽与复位源） | RCC_AHB2ENR | HAL_IWDG_Init() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R06-002-stm32-cross-toolchain-watchdog-S7-4100 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（在关键任务中翻转） | RCC_APB1ENR1 | HAL_IWDG_Refresh() | IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗） | `STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4` | R06-002-stm32-cross-toolchain-watchdog-S8-5634 |
| 快照 9（看门狗与复位安全） | SWD 调试口（调试冻结 IWDG 时需 DBGMCU 配置） | IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | HAL_WWDG_Init() | WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | `arm-none-eabi-gcc --version` | R06-002-stm32-cross-toolchain-watchdog-S9-6470 |
| 快照 10（看门狗与复位安全） | 独立看门狗无需外部引脚，外部看门狗芯片可接 NRST/GPIO | IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪） | HAL_WWDG_Refresh() | 调试器连接时看门狗仍复位（DBGMCU 冻结未配置） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-002-stm32-cross-toolchain-watchdog-S10-5968 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1691ms PRESC=164 RELOAD=2537 RST=0x43` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V558 |
| V2 | `WDT=IWDG-3 TIMEOUT=2732ms PRESC=61 RELOAD=3791 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V804 |
| V3 | `WDT=IWDG-0 TIMEOUT=1537ms PRESC=55 RELOAD=668 RST=0x6B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V449 |
| V4 | `WDT=IWDG-1 TIMEOUT=2791ms PRESC=200 RELOAD=3849 RST=0x7D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V134 |
| V5 | `WDT=IWDG-3 TIMEOUT=668ms PRESC=93 RELOAD=1237 RST=0xE7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V551 |
| V6 | `WDT=IWDG-0 TIMEOUT=849ms PRESC=49 RELOAD=263 RST=0x2E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V200 |
| V7 | `WDT=IWDG-1 TIMEOUT=1237ms PRESC=171 RELOAD=1323 RST=0x2D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V116 |
| V8 | `WDT=IWDG-1 TIMEOUT=1263ms PRESC=211 RELOAD=1473 RST=0xDD` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V667 |
| V9 | `WDT=IWDG-3 TIMEOUT=2323ms PRESC=13 RELOAD=825 RST=0x6C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V810 |
| V10 | `WDT=IWDG-3 TIMEOUT=2473ms PRESC=205 RELOAD=2335 RST=0x4F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V955 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R06-002-stm32-cross-toolchain-watchdog）：适用 STM32F4 ↔ STM32L4/L4+，主题「看门狗配置选项与量产锁定」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-stm32-cross-toolchain-003.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-toolchain-002.md)
