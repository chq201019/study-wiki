---
title: "跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：看门狗在 Tickless 下的处理（STM32F4 ↔ MSP430G2 LaunchPad · R06-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：看门狗在 Tickless 下的处理；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：看门狗在 Tickless 下的处理（STM32F4 ↔ MSP430G2 LaunchPad · R06-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-pin-api-watchdog

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad（本页 R06-004-cross-pin-api-watchdog）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R06-004-cross-pin-api-watchdog）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R06-004-cross-pin-api-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R06-004-cross-pin-api-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗在 Tickless 下的处理（本页 R06-004-cross-pin-api-watchdog）
- 能力口径 A：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-004-cross-pin-api-watchdog）
- 能力口径 B：MSP430G2 LaunchPad 的 看门狗与复位安全 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK（本页 R06-004-cross-pin-api-watchdog）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R06-004-cross-pin-api-watchdog）
- 核验日期：2026-12-17（本页 R06-004-cross-pin-api-watchdog）
- 本页编号：R06-004-cross-pin-api-watchdog

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：STM32F4 ↔ MSP430G2 LaunchPad**：本页比较 STM32F4 与 MSP430G2 LaunchPad 在「看门狗在 Tickless 下的处理」（看门狗与复位安全，关键词 看门狗）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-pin-api-watchdog；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-pin-api-watchdog）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PA13/PA14（SWDIO/SWCLK） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-pin-api-watchdog）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；PB6/PB7（I2C1，TIM4_CH1/CH2）；MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1）；P1.2（TA0.1/UCA0TXD/A2）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-pin-api-watchdog）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；WWDG->CR（T[6:0] 计数器、W[6:0] 窗口、WDGA 激活）/ WWDG->CFR（EWI 与预分频）；MSP430G2 LaunchPad：SR（GIE/LPMx）；PMM/复位状态（按系列）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 MSP430G2553 Datasheet SLAS735 和两侧 SDK 头文件复核复位值与保留位（本表 R06-004-cross-pin-api-watchdog）。
5. **API/命令与工具链对照**：STM32F4：HAL_IWDG_Refresh()；HAL_WWDG_Init()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；MSP430G2 LaunchPad：WDTCTL = WDTPW / WDTCNTCL;（喂狗）；WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位）；命令 `msp430-objcopy -O ihex firmware.elf firmware.hex`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-pin-api-watchdog）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「看门狗在 Tickless 下的处理」维度并且列出 STM32F4 与 MSP430G2 LaunchPad 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-pin-api-watchdog 定位码；设定前查验 PA13/PA14（SWDIO/SWCLK） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-pin-api-watchdog）。
7. **五类主题跨平台交叉对照**：除本域 看门狗与复位安全（看门狗）外，同页还需比对 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430G2 LaunchPad ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK）运行 FreeRT…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；MSP430G2 LaunchPad 中断体系：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断，Timer0_…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；MSP430G2 LaunchPad 时钟：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK，ACLK 通…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；MSP430G2 LaunchPad 的单核 MSP430 调度：FreeRTOS 移植运用固定优先级抢占式调度（无 SMP），或前后台 + LPM3 低功耗…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-pin-api-watchdog）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；MSP430G2 LaunchPad：按键 + LED 实验（P1.1/P1.0 等 LaunchPad 板载外设，注意端口中断）；3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-pin-api-watchdog）。
9. **错误码/现象与定位方法对照**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；IWDG 复位（喂狗超时、LSI 偏差或低功耗下未按周期喂狗）；MSP430G2 LaunchPad：SBW 接线错误（RST/NMI 与 TEST 接反或未接）；写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位；看门狗超时复位循环（主循环/任务卡死或未喂狗）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `cmake --build build --target firmware` 与 MSP430G2 LaunchPad 的 `msp430-size firmware.elf` 留证（本篇 R06-004-cross-pin-api-watchdog）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：WWDG 需并且满足窗口与下限，适合检测任务运行过快/过慢；调试时可按需用 DBGMCU 冻结看门狗，但量产固件务必复验不冻结条件下的复位与恢复流程；MSP430G2 LaunchPad：MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位务必写 WDTPW=0x5A00，否则触发 PUC 复位；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-cross-pin-api-watchdog）。
11. **从 STM32F4 迁到 MSP430G2 LaunchPad 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430G2 LaunchPad 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-pin-api-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-cross-pin-api-watchdog；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-cross-pin-api-watchdog）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_IWDG_Refresh() | MSP430G2 LaunchPad：WDTCTL = WDTPW / WDTCNTCL;（喂狗） | STM32F4 与 MSP430G2 LaunchPad 的差异：WWDG 需同时满足窗口与下限，适合检测任务运行过快/过慢；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 同步/队列 API | STM32F4：HAL_WWDG_Init() | MSP430G2 LaunchPad：WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | STM32F4 与 MSP430G2 LaunchPad 的差异：调试时可按需用 DBGMCU 冻结看门狗，但量产固件必须验证不冻结条件下的复位与恢复流程；超时分频档（WDTIS）与时钟源（SMCLK/ACLK）按具体系列用户指南计算，ACLK 32.768 kHz 下可得到较长低功耗超时；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 定时/时钟 API | STM32F4：HAL_WWDG_Refresh() | MSP430G2 LaunchPad：__bis_SR_register(LPM3_bits / GIE) | STM32F4 与 MSP430G2 LaunchPad 的差异：复位后读取 RCC->CSR 标志并清除，记录复位原因；WDT 可配置为间隔定时器产生 WDT_VECTOR 中断，但此时不再具备看门狗复位保护，需明确选择；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 中断/看门狗 API | STM32F4：WWDG 复位（刷新早于窗口或晚于 0x40 下溢） | MSP430G2 LaunchPad：WDT 间隔模式中断标志未清导致反复进入 | STM32F4 与 MSP430G2 LaunchPad 的差异：STM32F4 的 IWDG 由 LSI 驱动，LSI 典型频率与公差按具体系列数据手册（如 F1 约 40 kHz 典型、F4 约 32 kHz 典型，范围随系列不同），超时计算必须用 LSI 最小/最大公差留余量（不能只用典型 32 kHz 标称值）；低功耗调试时注意调试器是否冻结看门狗与复位引脚复用；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗在 Tickless 下的处理）。 |
| 错误处理/验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -r32 0x40003000 4 | MSP430G2 LaunchPad：msp430-objdump -d firmware.elf / grep -A8 WDTCTL | STM32F4 与 MSP430G2 LaunchPad 的差异：IWDG 启动后不可软件关闭，需确保所有低功耗/阻塞路径都有喂狗或合理复位策略；MSP430G2 LaunchPad 的 WDT_A 控制寄存器 WDTCTL 高 8 位必须写 WDTPW=0x5A00，否则触发 PUC 复位；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（看门狗在 Tickless 下的处理）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | MSP430G2 LaunchPad：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 MSP430G2 LaunchPad 对应 API，核对栈单位、内核与内存模型（看门狗在 Tickless 下的处理） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | MSP430G2 LaunchPad：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断 | 列出中断源表并按 MSP430G2 LaunchPad 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430G2 LaunchPad：ACLK（LFXT1 32.768 kHz）/ MCLK（DCO 最高 16 MHz）/ SMCLK；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430G2 LaunchPad 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 下核心域掉电 | MSP430G2 LaunchPad：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停） | 对照 MSP430G2 LaunchPad 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | MSP430G2 LaunchPad：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430G2553 仅 512 B RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 把 STM32F4 静态配置迁移到 MSP430G2 LaunchPad 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-004 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 看门狗在 Tickless 下的处理
#include "stm32f4xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### MSP430G2 LaunchPad 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · R06-004
// 主题: 看门狗在 Tickless 下的处理
#include <msp430.h>
void r06_wdt_init(void) {
    WDTCTL = WDTPW | WDTHOLD;
}
void r06_wdt_feed(void) {
    WDTCTL = WDTPW | WDTCNTCL | WDTIS_2;
}
```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「看门狗在 Tickless 下的处理」，先在实板或仿真中测试 IFG1/WDTIFG（间隔定时标志，G2），再对照 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-004-cross-pin-api-watchdog）。 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-pin-api-watchdog）。

## 易错点与边界条件

- SBW 接线错误（RST/NMI 与 TEST 接反或未接）（本表 R06-004-cross-pin-api-watchdog 观察项）。
- 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位（本表 R06-004-cross-pin-api-watchdog 观察项）。
- 看门狗超时复位循环（主循环/任务卡死或未喂狗）（本篇 R06-004-cross-pin-api-watchdog 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 IFG1/WDTIFG（间隔定时标志，G2） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-004-cross-pin-api-watchdog）。
- 版本边界：R06-004-cross-pin-api-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-pin-api-watchdog）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-pin-api-watchdog 迁移前先核对「看门狗在 Tickless 下的处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 IFG1/WDTIFG（间隔定时标志，G2） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 MSP430G2 LaunchPad 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 MSP430G2 LaunchPad 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 IFG1/WDTIFG（间隔定时标志，G2） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 的差异（R06-004-cross-pin-api-watchdog）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 MSP430G2 LaunchPad 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-pin-api-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_IWDG_Refresh() 改写为 MSP430G2 LaunchPad 的 WDTCTL = WDTPW / WDTCNTCL;（喂狗），迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-pin-api-watchdog）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 与 SBW 接线错误（RST/NMI 与 TEST 接反或未接），用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 `msp430-objcopy -O ihex firmware.elf firmware.hex` 留证并定位（R06-004-cross-pin-api-watchdog）。
- 步骤 5（验证/回归）：在 MSP430G2 LaunchPad 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-pin-api-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「看门狗在 Tickless 下的处理」在 IFG1/WDTIFG（间隔定时标志，G2） 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG）` 的读回值（R06-004-cross-pin-api-watchdog）。
- 任务 B：以 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 作交叉核对，对照 `IE1（WDTIE 使能，G2）` 与 `SBW/LaunchPad 调试（低功耗测复位时断开）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-pin-api-watchdog）。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-pin-api-watchdog）。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本篇 R06-004-cross-pin-api-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 看门狗在 Tickless 下的处理 | 域: 看门狗与复位安全 | 焦点: IFG1/WDTIFG（间隔定时标志，G2）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
msp430-objdump -d firmware.elf / grep -A8 WDTCTL
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P1.2（TA0.1/UCA0TXD/A2）；RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | SR（GIE/LPMx） / P1.1（TA0.1/UCA0RXD/A1） 的复用、电平、调试口与时钟约束 | R06-004-P151 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 15 ms；超时示例 328 ms | PMM/复位状态（按系列） / IE1（WDTIE 使能，G2）；示例位域 0x6C，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-004-R947 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1431 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T228 |
| 保护/恢复与错误项 | 错误示例：低功耗 LPM3 下 WDT 时钟源选择与预期不符；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E023 |
| 复核命令与证据 | `mspdebug rf2500 'erase'` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回与版本 | R06-004-C289 |

- 本页核对顺序：P1.2（TA0.1/UCA0TXD/A2） → PMM/复位状态（按系列） → 低功耗 LPM3 下 WDT 时钟源选择与预期不符 → `mspdebug rf2500 'erase'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-pin-api-watchdog）。
- 本页唯一编号：R06-004-cross-pin-api-watchdog-3407；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P1.1（TA0.1/UCA0RXD/A1）（本页 R06-004-cross-pin-api-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | IE1（WDTIE 使能，G2） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `mspdebug rf2500 'erase'` | R06-004-cross-pin-api-watchdog-S1-6541 |
| 快照 2（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | IFG1/WDTIFG（间隔定时标志，G2） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | WDT 间隔模式中断标志未清导致反复进入 | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-004-cross-pin-api-watchdog-S2-3800 |
| 快照 3（看门狗与复位安全） | P1.2（TA0.1/UCA0TXD/A2） | SR（GIE/LPMx） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-004-cross-pin-api-watchdog-S3-1519 |
| 快照 4（看门狗与复位安全） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | PMM/复位状态（按系列） | __bis_SR_register(LPM3_bits / GIE) | 复位后未区分 WDT 复位与上电/BOR 复位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-cross-pin-api-watchdog-S4-3631 |
| 快照 5（看门狗与复位安全） | RST/NMI 复位引脚（看门狗复位观测，注意与 SBW 复用） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | #pragma vector=WDT_VECTOR __interrupt void WDT_ISR(void) | mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | `msp430-size firmware.elf` | R06-004-cross-pin-api-watchdog-S5-2384 |
| 快照 6（看门狗与复位安全） | P1.0 喂狗心跳/LED 测试点 | IE1（WDTIE 使能，G2） | WDTIFG = 0;（清标志） | SBW 接线错误（RST/NMI 与 TEST 接反或未接） | `mspdebug rf2500 'prog firmware.elf'` | R06-004-cross-pin-api-watchdog-S6-3917 |
| 快照 7（看门狗与复位安全） | SBW/LaunchPad 调试（低功耗测复位时断开） | IFG1/WDTIFG（间隔定时标志，G2） | wdt_hold / WDTCTL = WDTPW / WDTHOLD; | 写 WDTCTL 未带 WDTPW=0x5A00 触发 PUC 复位 | `mspdebug rf2500 'erase'` | R06-004-cross-pin-api-watchdog-S7-9519 |
| 快照 8（看门狗与复位安全） | VCC/GND 去耦 | SR（GIE/LPMx） | WDTCTL = WDTPW / WDTCNTCL;（喂狗） | 看门狗超时复位循环（主循环/任务卡死或未喂狗） | `msp430-objdump -d firmware.elf / grep -A8 WDTCTL` | R06-004-cross-pin-api-watchdog-S8-0057 |
| 快照 9（看门狗与复位安全） | P1.0（LED1/TA0.0/A0/普通 IO） | PMM/复位状态（按系列） | WDTCTL = WDTPW / WDTTMSEL / WDTIS_1 / WDTCNTCL;（间隔定时示例，按档位） | WDT 间隔模式中断标志未清导致反复进入 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R06-004-cross-pin-api-watchdog-S9-9400 |
| 快照 10（看门狗与复位安全） | P1.1（TA0.1/UCA0RXD/A1） | WDTCTL（WDTPW=0x5A00、WDTHOLD、WDTIS、WDTTMSEL、WDTCNTCL、WDTIE、WDTIFG） | __bis_SR_register(LPM3_bits / GIE) | 低功耗 LPM3 下 WDT 时钟源选择与预期不符 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-004-cross-pin-api-watchdog-S10-4613 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1221ms PRESC=248 RELOAD=1540 RST=0x24` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V053 |
| V2 | `WDT=IWDG-1 TIMEOUT=476ms PRESC=104 RELOAD=2210 RST=0xF9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V330 |
| V3 | `WDT=IWDG-0 TIMEOUT=2540ms PRESC=34 RELOAD=1381 RST=0x39` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V652 |
| V4 | `WDT=IWDG-0 TIMEOUT=1210ms PRESC=193 RELOAD=4056 RST=0x3F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V654 |
| V5 | `WDT=IWDG-2 TIMEOUT=1381ms PRESC=252 RELOAD=3170 RST=0xB8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V902 |
| V6 | `WDT=IWDG-1 TIMEOUT=1056ms PRESC=66 RELOAD=2022 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V470 |
| V7 | `WDT=IWDG-0 TIMEOUT=1170ms PRESC=46 RELOAD=4088 RST=0x2B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V329 |
| V8 | `WDT=IWDG-2 TIMEOUT=3022ms PRESC=116 RELOAD=2474 RST=0x52` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V957 |
| V9 | `WDT=IWDG-2 TIMEOUT=1088ms PRESC=30 RELOAD=2151 RST=0xE2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V598 |
| V10 | `WDT=IWDG-0 TIMEOUT=474ms PRESC=163 RELOAD=3782 RST=0x85` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V715 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R06-004-cross-pin-api-watchdog）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「看门狗在 Tickless 下的处理」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-pin-api-005.md)
- [上一轮同类速查表 R05](./r05-cross-pin-api-004.md)
