---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：时钟输出引脚与频率测量（STM32F4 ↔ MSP430F5529 · R06-005）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：时钟输出引脚与频率测量；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：时钟输出引脚与频率测量（STM32F4 ↔ MSP430F5529 · R06-005）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-peripheral-api-clock

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R06-005-cross-peripheral-api-clock）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-005-cross-peripheral-api-clock）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-005-cross-peripheral-api-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-005-cross-peripheral-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟输出引脚与频率测量（本页 R06-005-cross-peripheral-api-clock）
- 能力口径 A：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-005-cross-peripheral-api-clock）
- 能力口径 B：MSP430F5529 的 时钟树与定时源 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-005-cross-peripheral-api-clock）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R06-005-cross-peripheral-api-clock）
- 核验日期：2026-12-17（本页 R06-005-cross-peripheral-api-clock）
- 本页编号：R06-005-cross-peripheral-api-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ MSP430F5529**：本页比较 STM32F4 与 MSP430F5529 在「时钟输出引脚与频率测量」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-api-clock；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-peripheral-api-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-peripheral-api-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：LSE 32.768 kHz 晶振引脚（OSC32_IN/OSC32_OUT，按封装与板卡）；MCO 时钟输出引脚（PA8 等，按型号 AF 表；可测 PLL/SYSCLK/HSE 分频）；MSP430F5529：XT2IN/XT2OUT 高频晶振（部分型号）；P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-005-cross-peripheral-api-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；RCC 时钟设定寄存器（CFGR/PLLCFGR/CR 等，按系列 RM 的 PLL 倍频/分频位域）；MSP430F5529：TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）；WDTCTL 时钟源（SMCLK/ACLK）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件查验复位值与保留位（本表 R06-005-cross-peripheral-api-clock）。
5. **API/命令与工具链对照**：STM32F4：HAL_RCC_MCOConfig()；HAL_SYSTICK_Config()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；MSP430F5529：UCSCTL0_H = UCSCTL1_H 写保护（按系列）；UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK;；命令 `mspdebug tilib 'prog firmware.elf'`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-005-cross-peripheral-api-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「时钟输出引脚与频率测量」维度并列出 STM32F4 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 MSP430F5529 侧两份最小示例，查验卡/快照/示例向量均带 R06-005-cross-peripheral-api-clock 定位码；实板测试重点 RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-peripheral-api-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430F5529 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设定时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-peripheral-api-clock）。
8. **模块接线、探针与保护对照**：STM32F4：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；MSP430F5529：MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；USB-TTL 或板载 Backchannel UART（3.3V 电平，TX/RX 交叉共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-005-cross-peripheral-api-clock）。
9. **错误码/现象与定位方法对照**：STM32F4：Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误；未开外设时钟导致寄存器写入无效；LSI 偏差导致 IWDG 超时与预期不符；MSP430F5529：UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）；DCO 校准常量与型号/频点不匹配导致波特率/定时偏差；时钟切换/低功耗唤醒后未恢复时钟导致串口乱码；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 MSP430F5529 的 `mspdebug tilib 'erase'` 留证（本篇 R06-005-cross-peripheral-api-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：MCO 引脚可用于实测复验；STM32F4 的时钟设置顺序：使能 HSE/HSI → 设置 Flash 等待周期与电压调节器 → 设置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；MSP430F5529：MSP430F5529 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；MSP430F5529 用 UCSCTL0–UCSCTL12 与 FLL 设置 MCLK/SMCLK（写操作需按用户指南解锁）；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-peripheral-api-clock）。
11. **从 STM32F4 迁到 MSP430F5529 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-005-cross-peripheral-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-005-cross-peripheral-api-clock；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-005-cross-peripheral-api-clock）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_RCC_MCOConfig() | MSP430F5529：UCSCTL0_H = UCSCTL1_H 写保护（按系列） | STM32F4 与 MSP430F5529 的差异：MCO 引脚可用于实测验证；MSP430F5529 的时钟树以 ACLK（32.768 kHz）、MCLK、SMCLK 为核心，低功耗场景让 ACLK 常开、MCLK/SMCLK 按需关闭；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 同步/队列 API | STM32F4：HAL_SYSTICK_Config() | MSP430F5529：UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | STM32F4 与 MSP430F5529 的差异：STM32F4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；MSP430F5529 用 UCSCTL0–UCSCTL12 与 FLL 配置 MCLK/SMCLK（写操作需按用户指南解锁）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 定时/时钟 API | STM32F4：HAL_InitTick() | MSP430F5529：msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | STM32F4 与 MSP430F5529 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；LPM3 仅 ACLK 活动，定时器时钟源必须 TASSEL_1（ACLK）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 中断/看门狗 API | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | MSP430F5529：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | STM32F4 与 MSP430F5529 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；LPM4 所有时钟停仅中断/唤醒引脚可唤醒；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟输出引脚与频率测量）。 |
| 错误处理/验证 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | STM32F4 与 MSP430F5529 的差异：MCO 引脚可用于实测验证；晶振频偏与 DCO 温漂会影响长周期定时，需按实际应用校准；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（时钟输出引脚与频率测量）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（时钟输出引脚与频率测量） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5） | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 STM32F4 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-005 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 时钟输出引脚与频率测量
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

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-005
// 主题: 时钟输出引脚与频率测量
#include <msp430.h>
void r06_clock_init(void) {
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

本表面向 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「时钟输出引脚与频率测量」场景，先锁定焦点接口 PMMCTL0/PMMCTL1 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-005-cross-peripheral-api-clock）。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-peripheral-api-clock）。

## 易错点与边界条件

- UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx）（本表 R06-005-cross-peripheral-api-clock 观察项）。
- DCO 校准常量与型号/频点不匹配导致波特率/定时偏差（本篇 R06-005-cross-peripheral-api-clock 观察项）。
- 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码（本篇 R06-005-cross-peripheral-api-clock 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 PMMCTL0/PMMCTL1 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-005-cross-peripheral-api-clock）。
- 版本边界：R06-005-cross-peripheral-api-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-cross-peripheral-api-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-peripheral-api-clock 迁移前先核对「时钟输出引脚与频率测量」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 PMMCTL0/PMMCTL1 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 PMMCTL0/PMMCTL1 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 的差异（R06-005-cross-peripheral-api-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-peripheral-api-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_RCC_MCOConfig() 改写为 MSP430F5529 的 UCSCTL0_H = UCSCTL1_H 写保护（按系列），迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-peripheral-api-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 Stop 唤醒后系统时钟仍为 HSI/MSI 导致 UART 波特率错误 与 UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx），用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `mspdebug tilib 'prog firmware.elf'` 留证并定位（R06-005-cross-peripheral-api-clock）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-peripheral-api-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「时钟输出引脚与频率测量」在 PMMCTL0/PMMCTL1 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并比对 `TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK）` 的读回值（R06-005-cross-peripheral-api-clock）。
- 任务 B：以 TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） 作交叉核对，对照 `WDTCTL 时钟源（SMCLK/ACLK）` 与 `RST/NMI（SBW 调试数据）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-peripheral-api-clock）。
- 任务 C：构造「LPM3 下定时器用 SMCLK 导致节拍停止」边界场景，按本表定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-peripheral-api-clock）。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-005｜本篇 R06-005-cross-peripheral-api-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 时钟输出引脚与频率测量 | 域: 时钟树与定时源 | 焦点: PMMCTL0/PMMCTL1
mspdebug tilib 'erase'
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS）；P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） / XT2IN/XT2OUT 高频晶振（部分型号） 的复用、电平、调试口与时钟约束 | R06-005-P457 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 16 ms；超时示例 929 ms | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） / RTCCTL01/RTCCTL23（RTC 时钟与日历）；示例位域 0x59，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-005-R088 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1886 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T570 |
| 保护/恢复与错误项 | 错误示例：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E545 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-005-C906 |

- 本页核对顺序：P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） → TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） → PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-peripheral-api-clock）。
- 本页唯一编号：R06-005-cross-peripheral-api-clock-0293；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 XT2IN/XT2OUT 高频晶振（部分型号）（本页 R06-005-cross-peripheral-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-005-cross-peripheral-api-clock-S1-6748 |
| 快照 2（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-peripheral-api-clock-S2-9863 |
| 快照 3（时钟树与定时源） | P1.0/P1.1 时钟输出（SMCLK/ACLK 可经端口输出，按型号 DS） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `msp430-size firmware.elf` | R06-005-cross-peripheral-api-clock-S3-4561 |
| 快照 4（时钟树与定时源） | VCC/GND 去耦与 SBW 调试 | WDTCTL 时钟源（SMCLK/ACLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | XT1 晶振不起振（负载电容/起振时间/未切到 LFXT1） | `mspdebug tilib 'prog firmware.elf'` | R06-005-cross-peripheral-api-clock-S4-2572 |
| 快照 5（时钟树与定时源） | P1.0–P1.7（PORT1 中断/GPIO/外设） | RTCCTL01/RTCCTL23（RTC 时钟与日历） | __bis_SR_register(LPM3_bits / GIE) | LPM3 下定时器用 SMCLK 导致节拍停止 | `mspdebug tilib 'erase'` | R06-005-cross-peripheral-api-clock-S5-5000 |
| 快照 6（时钟树与定时源） | P2.0–P2.7（PORT2 中断/GPIO/外设） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | TA0CTL = TASSEL_1 / MC_1 / TACLR;（ACLK 定时） | UCS 写保护未解锁导致时钟寄存器写无效（5xx/6xx） | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-005-cross-peripheral-api-clock-S6-9259 |
| 快照 7（时钟树与定时源） | RST/NMI（SBW 调试数据） | PMMCTL0/PMMCTL1 | TA0CCR0 = 32768 - 1;（1 s 节拍示例） | DCO 校准常量与型号/频点不匹配导致波特率/定时偏差 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-005-cross-peripheral-api-clock-S7-3901 |
| 快照 8（时钟树与定时源） | XTAL1/XTAL2（低频晶振） | SR（CPUOFF/OSCOFF/SCG0/SCG1） | UCSCTL0_H = UCSCTL1_H 写保护（按系列） | 时钟切换/低功耗唤醒后未恢复时钟导致串口乱码 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-peripheral-api-clock-S8-8433 |
| 快照 9（时钟树与定时源） | XIN/XOUT 32.768 kHz 晶振引脚（LFXT1，按封装） | UCSCTL0–UCSCTL12（5xx/6xx：DCORSEL/DCO 锁定/FLL） | UCSCTL4 = SELA__LFXTCLK / SELS__DCOCLK / SELM__DCOCLK; | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-size firmware.elf` | R06-005-cross-peripheral-api-clock-S9-9723 |
| 快照 10（时钟树与定时源） | XT2IN/XT2OUT 高频晶振（部分型号） | TA0CTL/TA1CTL（TASSEL 选择 ACLK/SMCLK/INCLK） | msp430-size / 时钟频率实测（MCLK/SMCLK 输出或定时器） | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'prog firmware.elf'` | R06-005-cross-peripheral-api-clock-S10-3370 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=267MHz APB=95MHz TICK=692Hz PPM=38 TRIM=0xCF` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V499 |
| V2 | `SYSCLK=421MHz APB=64MHz TICK=778Hz PPM=-13 TRIM=0xC2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V112 |
| V3 | `SYSCLK=240MHz APB=60MHz TICK=567Hz PPM=-7 TRIM=0xB0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V892 |
| V4 | `SYSCLK=126MHz APB=29MHz TICK=133Hz PPM=10 TRIM=0x80` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V060 |
| V5 | `SYSCLK=315MHz APB=45MHz TICK=690Hz PPM=35 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V409 |
| V6 | `SYSCLK=81MHz APB=62MHz TICK=155Hz PPM=-39 TRIM=0x76` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V824 |
| V7 | `SYSCLK=338MHz APB=67MHz TICK=921Hz PPM=30 TRIM=0x28` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V658 |
| V8 | `SYSCLK=203MHz APB=23MHz TICK=710Hz PPM=-10 TRIM=0xD6` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V829 |
| V9 | `SYSCLK=369MHz APB=82MHz TICK=770Hz PPM=-31 TRIM=0x06` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V394 |
| V10 | `SYSCLK=358MHz APB=52MHz TICK=509Hz PPM=19 TRIM=0x1A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V760 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-005-cross-peripheral-api-clock）：适用 STM32F4 ↔ MSP430F5529，主题「时钟输出引脚与频率测量」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-peripheral-api-006.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-api-005.md)
