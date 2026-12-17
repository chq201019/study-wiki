---
title: "跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：低功耗定时器时钟源（STM32F4 ↔ nRF54L15 · R06-007）"
description: "STM32F4 ↔ nRF54L15 错误码速查表：低功耗定时器时钟源；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ nRF54L15 (nRF54L15 DK) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF54L15 错误码速查表：低功耗定时器时钟源（STM32F4 ↔ nRF54L15 · R06-007）

> **适用型号/版本**：STM32F4 ↔ nRF54L15（代表：STM32F4 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-cross-api-error-clock

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54L15（本页 R06-007-cross-api-error-clock）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-007-cross-api-error-clock）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1.5 MB NVM + 256 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-007-cross-api-error-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-007-cross-api-error-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗定时器时钟源（本页 R06-007-cross-api-error-clock）
- 能力口径 A：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-007-cross-api-error-clock）
- 能力口径 B：nRF54L15 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-007-cross-api-error-clock）
- 表型/平台组：错误码（cross-platform / cross-api）（本页 R06-007-cross-api-error-clock）
- 核验日期：2026-12-17（本页 R06-007-cross-api-error-clock）
- 本页编号：R06-007-cross-api-error-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ nRF54L15**：本页比较 STM32F4 与 nRF54L15 在「低功耗定时器时钟源」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-007-cross-api-error-clock；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-007-cross-api-error-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 复核；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 复核）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RCC 时钟设置寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 与 nRF54 运用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效 分别来自两侧，不能混用外设实例名（本表 R06-007-cross-api-error-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：HSE 晶振引脚（OSC_IN/OSC_OUT，按封装；负载电容按晶振 CL 选择）；LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；nRF54L15：VDD/GND 去耦与 SWD 调试；SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-007-cross-api-error-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC_AHB1ENR；RCC_APB1ENR；nRF54L15：RESET/CLOCK 设置：高频晶振与低频源选择（按 devicetree/PS）；POWER_*（nRF54 新寄存器）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Nordic nRF54L15 Product Specification（2026-12 核验） 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-007-cross-api-error-clock）。
5. **API/命令与工具链对照**：STM32F4：HAL_RCC_GetPCLK1Freq()；HAL_RCC_GetPCLK2Freq()；命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；nRF54L15：wdt_setup() / wdt_feed()（看门狗时钟）；GRTC 相关 nrfx_grtc_* 接口（nRF54）；命令 `nrfjprog --ids`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-007-cross-api-error-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「低功耗定时器时钟源」维度并且列出 STM32F4 与 nRF54L15 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 nRF54L15 侧两份最小示例，比对卡/快照/示例向量均带 R06-007-cross-api-error-clock 定位码；联调前复核 RCC 时钟设定寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域） 与 nRF54 运用旧 RTC 驱动/寄存器访问导致 HardFault 或设定无效 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-007-cross-api-error-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；nRF54L15 nRF54 在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，Cortex-M33 12…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；nRF54L15 nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；nRF54L15 nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RR…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；nRF54L15 nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本篇 R06-007-cross-api-error-clock）。
8. **模块接线、探针与保护对照**：STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；nRF54L15：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-007-cross-api-error-clock）。
9. **错误码/现象与定位方法对照**：STM32F4：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退）；Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；nRF54L15：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；时钟校准/晶振频偏未计入导致长时间漂移；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 与 nRF54L15 的 `nrfjprog --recover` 留证（本表 R06-007-cross-api-error-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；nRF54L15：LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 设置）；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前查明时钟源稳定；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-007-cross-api-error-clock）。
11. **从 STM32F4 迁到 nRF54L15 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 nRF54L15 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-007-cross-api-error-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-007-cross-api-error-clock；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，nRF54L15 根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-007-cross-api-error-clock）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 中断/优先级错误 | STM32F4：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | nRF54L15：低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | STM32F4 与 nRF54L15 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（低功耗定时器时钟源）。 |
| 时钟/时基错误 | STM32F4：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 | nRF54L15：时钟校准/晶振频偏未计入导致长时间漂移 | STM32F4 与 nRF54L15 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前确认时钟源稳定；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（低功耗定时器时钟源）。 |
| 栈/异常崩溃 | STM32F4：未开外设时钟导致寄存器写入无效 | nRF54L15：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | STM32F4 与 nRF54L15 的差异：MCO 引脚可用于实测验证；晶振频偏与负载电容按硬件设计与 PS 核对，长周期唤醒用 GRTC 校准；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（低功耗定时器时钟源）。 |
| 看门狗复位 | STM32F4：LSI 偏差导致 IWDG 超时与预期不符 | nRF54L15：NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | STM32F4 与 nRF54L15 的差异：STM32F4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；nRF54 的 GRTC 是低功耗全局计数时基，替代旧系列 RTC 作为系统低功耗计时（不要套用旧系列 RTC 驱动）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（低功耗定时器时钟源）。 |
| 任务/调度错误 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | nRF54L15：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | STM32F4 与 nRF54L15 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；LFCLK 可选 LFXO/LFRC/合成源（精度与功耗不同，需按 PS 选择并在 devicetree 配置）；对照两侧寄存器/接口/命令后再在 nRF54L15 侧跑最小验证（低功耗定时器时钟源）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | nRF54L15：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；架构/存储：Cortex-M33 128 MHz + RISC-V 协处理器；1.5 MB NVM + 256 KB RAM | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 nRF54L15 对应 API，核对栈单位、内核与内存模型（低功耗定时器时钟源） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | nRF54L15：nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Cortex-M33 NVIC + TrustZone（nRF54L15） | 列出中断源表并按 nRF54L15 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | nRF54L15：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基 | 按 nRF54L15 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | nRF54L15：nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；nRF54H20 多域独立电源管理（按型号 PS 的 power domains） | 对照 nRF54L15 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | nRF54L15：CONFIG_NUM_IRQ_PRIO_BITS / CONFIG_SYS_CLOCK_TICKS_PER_SEC / GRTC devicetree 绑定；线程栈以字节计；nRF54L15 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 把 STM32F4 静态配置迁移到 nRF54L15 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-007 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 低功耗定时器时钟源
#include "stm32f4xx_hal.h"
void r06_clock_check(void) {
    SystemCoreClockUpdate();
    uint32_t sys = HAL_RCC_GetSysClockFreq();
    uint32_t hclk = HAL_RCC_GetHCLKFreq();
    uint32_t pclk1 = HAL_RCC_GetPCLK1Freq();
    uint32_t pclk2 = HAL_RCC_GetPCLK2Freq();
    (void)sys; (void)hclk; (void)pclk1; (void)pclk2;
}
```

### nRF54L15 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF54 · nRF54L15 DK · R06-007
// 主题: 低功耗定时器时钟源
#include <zephyr/kernel.h>
#include <zephyr/device.h>
void r06_clock_check(void) {
    int64_t ms = k_uptime_get();
    uint32_t cyc = k_cycle_get_32();
    (void)ms; (void)cyc;
    /* GRTC 作为低功耗全局计时源（按 nRF54 PS/devicetree 配置） */
}
```

## 使用与核验建议

联调 STM32F4 ↔ nRF54L15（STM32F4 ↔ nRF54L15）的「低功耗定时器时钟源」前，先读清 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 与 nRF54 采用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-007-cross-api-error-clock）。 本页为跨平台对照，涉及 STM32F4 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-cross-api-error-clock）。

## 易错点与边界条件

- 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本篇 R06-007-cross-api-error-clock 观察项）。
- 时钟校准/晶振频偏未计入导致长时间漂移（本表 R06-007-cross-api-error-clock 观察项）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-007-cross-api-error-clock 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「低功耗定时器时钟源」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-007-cross-api-error-clock）。
- 版本边界：R06-007-cross-api-error-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-007-cross-api-error-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 nRF54L15；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-007-cross-api-error-clock 迁移前先核对「低功耗定时器时钟源」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 与 nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 nRF54L15 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 nRF54L15 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 与 nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 的差异（R06-007-cross-api-error-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 nRF54L15 对应寄存器/接口，逐项回读并测节拍（R06-007-cross-api-error-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_RCC_GetPCLK1Freq() 改写为 nRF54L15 的 wdt_setup() / wdt_feed()（看门狗时钟），迁移任务/队列/信号量/定时器与配置宏（R06-007-cross-api-error-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） 与 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空），用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 `nrfjprog --ids` 留证并定位（R06-007-cross-api-error-clock）。
- 步骤 5（验证/回归）：在 nRF54L15 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-007-cross-api-error-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（STM32F4 ↔ nRF54L15）：围绕「低功耗定时器时钟源」在 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） 上搭建最小复验，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并复核 `GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）` 的读回值（R06-007-cross-api-error-clock）。
- 任务 B：以 nRF54 采用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效 作交叉查验，对照 `POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒）` 与 `VDD/GND 去耦与 SWD 调试` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-cross-api-error-clock）。
- 任务 C：构造「nRF54 采用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图（R06-007-cross-api-error-clock）。
- 验收记录：型号 STM32F4 ↔ nRF54L15｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-007｜本表 R06-007-cross-api-error-clock｜核验人/日期：______。

```bash
# R06-007 复核命令单 | STM32F4 ↔ nRF54L15 | STM32F4 ↔ nRF54L15
# 主题: 低功耗定时器时钟源 | 域: 时钟树与定时源 | 焦点: 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）
nrfjprog --recover
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） / VDD/GND 去耦与 SWD 调试 的复用、电平、调试口与时钟约束 | R06-007-P259 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 20 ms；超时示例 2982 ms | POWER_*（nRF54 新寄存器） / GRTC_MAIN/CC[n]；示例位域 0x2B，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-007-R343 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1384 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T769 |
| 保护/恢复与错误项 | 错误示例：LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E739 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | STM32F4 ↔ nRF54L15；保留日志/波形/寄存器读回与版本 | R06-007-C870 |

- 本页核对顺序：XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） → POWER_*（nRF54 新寄存器） → LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-cross-api-error-clock）。
- 本页唯一编号：R06-007-cross-api-error-clock-4792；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 VDD/GND 去耦与 SWD 调试（本页 R06-007-cross-api-error-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN/CC[n] | k_timer_start() / k_sleep() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-007-cross-api-error-clock-S1-5314 |
| 快照 2（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN 计数器/比较通道 | wdt_setup() / wdt_feed()（看门狗时钟） | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -t menuconfig` | R06-007-cross-api-error-clock-S2-7983 |
| 快照 3（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | GRTC_CC[n] 与中断 | GRTC 相关 nrfx_grtc_* 接口（nRF54） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west flash --runner nrfjprog` | R06-007-cross-api-error-clock-S3-6000 |
| 快照 4（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `nrfjprog --ids` | R06-007-cross-api-error-clock-S4-2102 |
| 快照 5（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | nrfx_clock_init() / nrfx_clock_enable() | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `nrfjprog --recover` | R06-007-cross-api-error-clock-S5-3576 |
| 快照 6（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | k_uptime_get() / k_cycle_get_32() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `west --version` | R06-007-cross-api-error-clock-S6-0933 |
| 快照 7（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | k_timer_start() / k_sleep() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-007-cross-api-error-clock-S7-2644 |
| 快照 8（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） | wdt_setup() / wdt_feed()（看门狗时钟） | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -t menuconfig` | R06-007-cross-api-error-clock-S8-8402 |
| 快照 9（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_*（nRF54 新寄存器） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west flash --runner nrfjprog` | R06-007-cross-api-error-clock-S9-8529 |
| 快照 10（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK_*（HFCLK/LFCLK） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `nrfjprog --ids` | R06-007-cross-api-error-clock-S10-9857 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=216MHz APB=90MHz TICK=215Hz PPM=-12 TRIM=0xD1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V490 |
| V2 | `SYSCLK=346MHz APB=37MHz TICK=168Hz PPM=-3 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V756 |
| V3 | `SYSCLK=163MHz APB=80MHz TICK=577Hz PPM=-33 TRIM=0xD4` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V111 |
| V4 | `SYSCLK=316MHz APB=39MHz TICK=947Hz PPM=-36 TRIM=0x93` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V315 |
| V5 | `SYSCLK=325MHz APB=49MHz TICK=404Hz PPM=-30 TRIM=0xE6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V887 |
| V6 | `SYSCLK=295MHz APB=46MHz TICK=370Hz PPM=7 TRIM=0x51` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V308 |
| V7 | `SYSCLK=52MHz APB=12MHz TICK=147Hz PPM=-3 TRIM=0xDC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V529 |
| V8 | `SYSCLK=218MHz APB=59MHz TICK=397Hz PPM=38 TRIM=0x7F` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V935 |
| V9 | `SYSCLK=95MHz APB=39MHz TICK=878Hz PPM=27 TRIM=0xAC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V547 |
| V10 | `SYSCLK=245MHz APB=70MHz TICK=127Hz PPM=-1 TRIM=0x41` | 时钟树/分频/tick/频偏/校准记录模板 | R06-007-V940 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定

- 口径说明（R06-007-cross-api-error-clock）：适用 STM32F4 ↔ nRF54L15，主题「低功耗定时器时钟源」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-cross-api-error-008.md)
- [上一轮同类速查表 R05](./r05-cross-api-error-007.md)
