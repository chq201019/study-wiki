---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：定时器时钟与 PWM 频率（STM32F4 ↔ STM32H7 · R06-001）"
description: "STM32F4 ↔ STM32H7 工具链命令速查表：定时器时钟与 PWM 频率；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32H7 (STM32H743ZIT6) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 工具链命令速查表：定时器时钟与 PWM 频率（STM32F4 ↔ STM32H7 · R06-001）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-stm32-cross-toolchain-clock

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7（本页 R06-001-stm32-cross-toolchain-clock）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（本页 R06-001-stm32-cross-toolchain-clock）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R06-001-stm32-cross-toolchain-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R06-001-stm32-cross-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器时钟与 PWM 频率（本页 R06-001-stm32-cross-toolchain-clock）
- 能力口径 A：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-001-stm32-cross-toolchain-clock）
- 能力口径 B：STM32H7 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）（本页 R06-001-stm32-cross-toolchain-clock）
- 表型/平台组：工具链命令（stm32 / stm32-cross）（本页 R06-001-stm32-cross-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-001-stm32-cross-toolchain-clock）
- 本页编号：R06-001-stm32-cross-toolchain-clock

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32F4 ↔ STM32H7**：本页比较 STM32F4 与 STM32H7 在「定时器时钟与 PWM 频率」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-001-stm32-cross-toolchain-clock；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-001-stm32-cross-toolchain-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 TIM1_CR1 与 HAL_RCC_GetHCLKFreq() 分别来自两侧，不能混用外设实例名（本篇 R06-001-stm32-cross-toolchain-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PD12–PD15（TIM4_CH1–4，LED）；PH0/PH1（HSE 晶振）；STM32H7：PH0/PH1（HSE 晶振）；NRST/BOOT0/SWD 引脚；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-001-stm32-cross-toolchain-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能）；RCC->CSR（LSI/LSE 就绪、复位标志）；STM32H7：RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能）；RCC->CSR（LSI/LSE 就绪、复位标志）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 ST RM0433 STM32H742/743/750 Reference Manual 和两侧 SDK 头文件比对复位值与保留位（本表 R06-001-stm32-cross-toolchain-clock）。
5. **API/命令与工具链对照**：STM32F4：HAL_SYSTICK_Config()；HAL_InitTick()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；STM32H7：HAL_SYSTICK_Config()；HAL_InitTick()；命令 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-001-stm32-cross-toolchain-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「定时器时钟与 PWM 频率」维度并且列出 STM32F4 与 STM32H7 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 STM32H7 侧两份最小示例，查验卡/快照/示例向量均带 R06-001-stm32-cross-toolchain-clock 定位码；联调前复核 TIM1_CR1 与 HAL_RCC_GetHCLKFreq() 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-001-stm32-cross-toolchain-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；STM32H7 运用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；STM32H7 中断控制器与优先级：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU，EX…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；STM32H7 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；STM32H7 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-001-stm32-cross-toolchain-clock）。
8. **模块接线、探针与保护对照**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；STM32H7：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-001-stm32-cross-toolchain-clock）。
9. **错误码/现象与定位方法对照**：STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；STM32H7：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 与 STM32H7 的 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 留证（本篇 R06-001-stm32-cross-toolchain-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：MCO 引脚可用于实测复验；STM32F4 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32H7：MCO 引脚可用于实测复验；STM32H7 的时钟设定顺序：使能 HSE/HSI → 设定 Flash 等待周期与电压调节器 → 设定 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-001-stm32-cross-toolchain-clock）。
11. **从 STM32F4 迁到 STM32H7 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 STM32H7 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-001-stm32-cross-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-stm32-cross-toolchain-clock；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-001-stm32-cross-toolchain-clock）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | STM32H7：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | STM32F4 与 STM32H7 的差异：MCO 引脚可用于实测验证；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 目标配置/编译 | STM32F4：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32H7：STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4 | STM32F4 与 STM32H7 的差异：STM32F4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；STM32H7 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 烧录/固件下载 | STM32F4：arm-none-eabi-gcc --version | STM32H7：arm-none-eabi-gcc --version | STM32F4 与 STM32H7 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 调试/日志/寄存器 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32H7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F4 与 STM32H7 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（定时器时钟与 PWM 频率）。 |
| 实时性/看门狗验证 | STM32F4：cmake --build build --target firmware | STM32H7：cmake --build build --target firmware | STM32F4 与 STM32H7 的差异：MCO 引脚可用于实测验证；MCO 引脚可用于实测验证；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（定时器时钟与 PWM 频率）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | STM32H7：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M7 480–550 MHz；128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 STM32H7 对应 API，核对栈单位、内核与内存模型（定时器时钟与 PWM 频率） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | STM32H7：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；EXTI0–15 经 SYSCFG_EXTICR 路由 | 列出中断源表并按 STM32H7 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | STM32H7：HSI 64 MHz / HSE 4–50 MHz + PLL1/PLL2/PLL3 最高 550 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 按 STM32H7 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；F4 的 Stop 进入前需配置 PWR_CR 并清 PWR_CSR.WU | STM32H7：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 退出等同复位 | 对照 STM32H7 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | STM32H7：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x | 把 STM32F4 静态配置迁移到 STM32H7 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R06-001 · STM32F4 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: 定时器时钟与 PWM 频率 | 适用: STM32F407VGT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-001 clock stm32-f4 done'
```

### STM32H7 侧片段

```bash
# R06-001 · STM32H7 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 定时器时钟与 PWM 频率 | 适用: STM32H743ZIT6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R06-001 clock stm32-h7 done'
```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ STM32H7 的「定时器时钟与 PWM 频率」查验清单复核 TIM1_CR1 与 HAL_RCC_GetHCLKFreq()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-001-stm32-cross-toolchain-clock）。 本页为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-stm32-cross-toolchain-clock）。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）（本篇 R06-001-stm32-cross-toolchain-clock 观察项）。
- PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定（本表 R06-001-stm32-cross-toolchain-clock 观察项）。
- HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）（本表 R06-001-stm32-cross-toolchain-clock 观察项）。
- 设定边界：TIM1_CR1 与 HAL_RCC_GetHCLKFreq() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R06-001-stm32-cross-toolchain-clock）。
- 版本边界：R06-001-stm32-cross-toolchain-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-stm32-cross-toolchain-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-001-stm32-cross-toolchain-clock 迁移前先核对「定时器时钟与 PWM 频率」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 TIM1_CR1 与 HAL_RCC_GetHCLKFreq()），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 STM32H7 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 STM32H7 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 TIM1_CR1 与 HAL_RCC_GetHCLKFreq() 的差异（R06-001-stm32-cross-toolchain-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 STM32H7 对应寄存器/接口，逐项回读并测节拍（R06-001-stm32-cross-toolchain-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_SYSTICK_Config() 改写为 STM32H7 的 HAL_SYSTICK_Config()，迁移任务/队列/信号量/定时器与配置宏（R06-001-stm32-cross-toolchain-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错），用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 留证并定位（R06-001-stm32-cross-toolchain-clock）。
- 步骤 5（验证/回归）：在 STM32H7 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-001-stm32-cross-toolchain-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「定时器时钟与 PWM 频率」在 TIM1_CR1 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `RCC_APB2ENR` 的读回值（R06-001-stm32-cross-toolchain-clock）。
- 任务 B：以 HAL_RCC_GetHCLKFreq() 作交叉查验，对照 `TIM1_CR1` 与 `SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-stm32-cross-toolchain-clock）。
- 任务 C：构造「HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误高发）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图（R06-001-stm32-cross-toolchain-clock）。
- 验收记录：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-001｜本表 R06-001-stm32-cross-toolchain-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: 定时器时钟与 PWM 频率 | 域: 时钟树与定时源 | 焦点: TIM1_CR1
STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | NRST/BOOT0/SWD 引脚；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） / PH0/PH1（HSE 晶振） 的复用、电平、调试口与时钟约束 | R06-001-P464 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 9 ms；超时示例 1273 ms | TIM1_CR1 / TIM1_ARR；示例位域 0x38，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-001-R734 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 745 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T120 |
| 保护/恢复与错误项 | 错误示例：PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E183 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32H7；保留日志/波形/寄存器读回与版本 | R06-001-C356 |

- 本页核对顺序：NRST/BOOT0/SWD 引脚 → TIM1_CR1 → PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-stm32-cross-toolchain-clock）。
- 本页唯一编号：R06-001-stm32-cross-toolchain-clock-7784；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PH0/PH1（HSE 晶振）（本页 R06-001-stm32-cross-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | PA13/PA14（SWD） | RCC_APB2ENR | HAL_RCC_MCOConfig() | LSI 偏差导致 IWDG 超时与预期不符 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-cross-toolchain-clock-S1-1398 |
| 快照 2（时钟树与定时源） | PH0/PH1（HSE 晶振） | TIM1_CR1 | HAL_SYSTICK_Config() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `cmake --build build --target firmware` | R06-001-stm32-cross-toolchain-clock-S2-1872 |
| 快照 3（时钟树与定时源） | NRST/BOOT0/SWD 引脚 | TIM1_PSC | HAL_InitTick() | EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-cross-toolchain-clock-S3-1387 |
| 快照 4（时钟树与定时源） | HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择） | TIM1_ARR | HAL_RCC_OscConfig() | TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-001-stm32-cross-toolchain-clock-S4-0261 |
| 快照 5（时钟树与定时源） | LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡） | RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） | HAL_RCC_ClockConfig() | PLL 配置/Flash latency 不匹配导致 HardFault 或运行不稳定 | `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` | R06-001-stm32-cross-toolchain-clock-S5-6033 |
| 快照 6（时钟树与定时源） | MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频） | RCC 时钟配置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） | HAL_RCC_GetSysClockFreq() | HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | `arm-none-eabi-gcc --version` | R06-001-stm32-cross-toolchain-clock-S6-5981 |
| 快照 7（时钟树与定时源） | SWO/SWD 调试（M3/M4/M7 可输出 SWO；M0/M0+ 用 GPIO 翻转） | RCC->AHBxENR / APBxENR（外设时钟门控，使用前使能） | HAL_RCC_GetHCLKFreq() | Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-001-stm32-cross-toolchain-clock-S7-9493 |
| 快照 8（时钟树与定时源） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | RCC->CSR（LSI/LSE 就绪、复位标志） | HAL_RCC_GetPCLK1Freq() | 未开外设时钟导致寄存器写入无效 | `cmake --build build --target firmware` | R06-001-stm32-cross-toolchain-clock-S8-6584 |
| 快照 9（时钟树与定时源） | PA13/PA14（SWD） | FLASH->ACR（Flash 等待周期，需随 HCLK 主频调整） | HAL_RCC_GetPCLK2Freq() | LSI 偏差导致 IWDG 超时与预期不符 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-001-stm32-cross-toolchain-clock-S9-2906 |
| 快照 10（时钟树与定时源） | PH0/PH1（HSE 晶振） | RTC 时钟与分频寄存器（RTC->CR/PRER 或 RTC_CRL/CRH，按系列 RM） | __HAL_RCC_GPIOA_CLK_ENABLE() | HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 配置错误常见） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R06-001-stm32-cross-toolchain-clock-S10-2248 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=302MHz APB=15MHz TICK=812Hz PPM=-26 TRIM=0xC6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V432 |
| V2 | `SYSCLK=311MHz APB=94MHz TICK=334Hz PPM=31 TRIM=0xD7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V794 |
| V3 | `SYSCLK=260MHz APB=66MHz TICK=151Hz PPM=4 TRIM=0xA9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V410 |
| V4 | `SYSCLK=382MHz APB=63MHz TICK=144Hz PPM=-8 TRIM=0x87` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V236 |
| V5 | `SYSCLK=199MHz APB=56MHz TICK=772Hz PPM=39 TRIM=0x2D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V390 |
| V6 | `SYSCLK=92MHz APB=54MHz TICK=779Hz PPM=4 TRIM=0x58` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V807 |
| V7 | `SYSCLK=320MHz APB=61MHz TICK=184Hz PPM=-18 TRIM=0x9E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V002 |
| V8 | `SYSCLK=127MHz APB=96MHz TICK=562Hz PPM=30 TRIM=0x13` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V019 |
| V9 | `SYSCLK=332MHz APB=24MHz TICK=550Hz PPM=-18 TRIM=0xF3` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V125 |
| V10 | `SYSCLK=310MHz APB=12MHz TICK=102Hz PPM=19 TRIM=0x96` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V756 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R06-001-stm32-cross-toolchain-clock）：适用 STM32F4 ↔ STM32H7，主题「定时器时钟与 PWM 频率」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-stm32-cross-toolchain-002.md)
- [上一轮同类速查表 R05](./r05-stm32-cross-toolchain-001.md)
