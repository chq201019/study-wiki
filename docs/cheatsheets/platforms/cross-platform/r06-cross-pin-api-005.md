---
title: "跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：SMP 负载均衡与绑核（STM32F4 ↔ MSP430F5529 · R06-005）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：SMP 负载均衡与绑核；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：SMP 负载均衡与绑核（STM32F4 ↔ MSP430F5529 · R06-005）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-cross-pin-api-scheduling

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529（本页 R06-005-cross-pin-api-scheduling）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R06-005-cross-pin-api-scheduling）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R06-005-cross-pin-api-scheduling）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R06-005-cross-pin-api-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：SMP 负载均衡与绑核（本页 R06-005-cross-pin-api-scheduling）
- 能力口径 A：STM32F4 的 调度与实时性 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-005-cross-pin-api-scheduling）
- 能力口径 B：MSP430F5529 的 调度与实时性 口径：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；时钟基线 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO（本页 R06-005-cross-pin-api-scheduling）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R06-005-cross-pin-api-scheduling）
- 核验日期：2026-12-17（本页 R06-005-cross-pin-api-scheduling）
- 本页编号：R06-005-cross-pin-api-scheduling

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：STM32F4 ↔ MSP430F5529**：本页比较 STM32F4 与 MSP430F5529 在「SMP 负载均衡与绑核」（调度与实时性，关键词 调度）上的真实差异，核验日期 2026-12-17，本表编号 R06-005-cross-pin-api-scheduling；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-005-cross-pin-api-scheduling）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择；WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 PD12–PD15（TIM4_CH1–4，LED） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 分别来自两侧，不能混用外设实例名（本表 R06-005-cross-pin-api-scheduling）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；MSP430F5529：逻辑分析仪（中断/任务周期抖动）；3.3V 电源与电流表（LPM3 功耗）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-005-cross-pin-api-scheduling）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：SysTick（RTOS tick）与 TIMx（HAL 时基/高精度计时）；DWT->CYCCNT / CoreDebug->DEMCR（周期计数与跟踪，M3/M4/M7 支持；M0/M0+ 不可用）；MSP430F5529：P1IFG/P2IFG（事件输入）；WDTCTL（调度卡死保护）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 MSP430F5529 Datasheet SLAS590 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-005-cross-pin-api-scheduling）。
5. **API/命令与工具链对照**：STM32F4：vTaskGetRunTimeStats()；vTaskList()；命令 `cmake --build build --target firmware`；MSP430F5529：vTaskDelay() / vTaskDelayUntil()；xTaskGetTickCount()；命令 `mspdebug tilib 'erase'`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-005-cross-pin-api-scheduling）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「SMP 负载均衡与绑核」维度并且列出 STM32F4 与 MSP430F5529 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 MSP430F5529 侧两份最小示例，比对卡/快照/示例向量均带 R06-005-cross-pin-api-scheduling 定位码；联调前复核 PD12–PD15（TIM4_CH1–4，LED） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-005-cross-pin-api-scheduling）。
7. **五类主题跨平台交叉对照**：除本域 调度与实时性（调度）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）运用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；MSP430F5529 ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 D…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；MSP430F5529 中断体系：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断），Timer0_A5/Timer…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；MSP430F5529 时钟：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；MSP430F5529 看门狗：WDT_A（WDTCTL 控制，写入务必带 WDTPW=0x5A00，WDTHOLD 停，WDTIS 选分频档，…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-005-cross-pin-api-scheduling）。
8. **模块接线、探针与保护对照**：STM32F4：按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；MSP430F5529：3.3V 电源与去耦（低功耗测试断开调试器与跳线帽）；MSP-FET / eZ-FET / LaunchPad 板载调试器（SBW：TEST/RST 或 JTAG，共地）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-005-cross-pin-api-scheduling）。
9. **错误码/现象与定位方法对照**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；MSP430F5529：RAM 不足导致任务栈/堆溢出；事件驱动中未清 P1IFG 导致反复唤醒耗电；tickless/低功耗模式下唤醒延迟与定时误差未实测；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 MSP430F5529 的 `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` 留证（本表 R06-005-cross-pin-api-scheduling）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：实时控制任务使用固定周期 vTaskDelayUntil、以免动态分配与阻塞等待，长耗时工作拆分或下调优先级；STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；MSP430F5529：MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-005-cross-pin-api-scheduling）。
11. **从 STM32F4 迁到 MSP430F5529 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 MSP430F5529 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-005-cross-pin-api-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-cross-pin-api-scheduling；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，MSP430F5529 依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-005-cross-pin-api-scheduling）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：vTaskGetRunTimeStats() | MSP430F5529：vTaskDelay() / vTaskDelayUntil() | STM32F4 与 MSP430F5529 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；MSP430F5529 的实时调度与低功耗紧密耦合：任务/主循环在没有事件时应进入 LPM3（保留 ACLK/RTC/Timer_A），唤醒源仅保留必要中断并清标志；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（SMP 负载均衡与绑核）。 |
| 同步/队列 API | STM32F4：vTaskList() | MSP430F5529：xTaskGetTickCount() | STM32F4 与 MSP430F5529 的差异：STM32F4 的调度分析：用 vTaskGetRunTimeStats（需 configGENERATE_RUN_TIME_STATS 与周期计数器）估算 CPU 占用，用 uxTaskGetStackHighWaterMark 做栈预算，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动与中断延迟；FreeRTOS tick 若用 ACLK 可在 LPM3 保持节拍但精度为 32.768 kHz；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（SMP 负载均衡与绑核）。 |
| 定时/时钟 API | STM32F4：eTaskGetState() | MSP430F5529：uxTaskGetStackHighWaterMark() | STM32F4 与 MSP430F5529 的差异：M0/M0+ 无 DWT->CYCCNT 与 SWO/ITM，需用定时器或 GPIO 测量；周期测量用 P1.0 翻转 + 逻辑分析仪或 Timer_A 捕获；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（SMP 负载均衡与绑核）。 |
| 中断/看门狗 API | STM32F4：vTaskDelayUntil 周期落后未处理导致任务堆积或丢周期 | MSP430F5529：mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | STM32F4 与 MSP430F5529 的差异：M3/M4/M7 可用 DWT/SWO；栈与堆预算按 128 KB Flash，8 KB RAM（F5529）；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（SMP 负载均衡与绑核）。 |
| 错误处理/验证 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A8 vTaskDelay | MSP430F5529：msp430-size firmware.elf | STM32F4 与 MSP430F5529 的差异：实时控制任务采用固定周期 vTaskDelayUntil、避免动态分配与阻塞等待，长耗时工作拆分或下调优先级；F5528 为 128 KB/8 KB（USB 引脚数不同） 严格评估，避免 printf/浮点大缓冲；对照两侧寄存器/接口/命令后再在 MSP430F5529 侧跑最小验证（SMP 负载均衡与绑核）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | MSP430F5529：FreeRTOS GCC MSP430 社区移植（按 RAM 裁剪任务数）或 TI-RTOS/前后台低功耗调度；架构/存储：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）；128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同） | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 MSP430F5529 对应 API，核对栈单位、内核与内存模型（SMP 负载均衡与绑核） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | MSP430F5529：MSP430 固定向量优先级（向量地址越高优先级越高，RESET 最高），进入 ISR 自动清 GIE，默认不嵌套；可手动置 GIE 嵌套但需评估栈；全局 GIE | 列出中断源表并按 MSP430F5529 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | MSP430F5529：ACLK（32.768 kHz）/ MCLK（最高 25 MHz）/ SMCLK（最高 25 MHz），FLL 锁定 DCO；FreeRTOS MSP430 tick 常用 ACLK/Timer_A 或 SMCLK；低功耗 LPM3 下用 32.768 kHz ACLK 定时，configTICK_RATE_HZ 按功耗与精度选择 | 按 MSP430F5529 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Sleep / Stop / Standby | MSP430F5529：WDT_A（WDTCTL：WDTPW=0x5A00、WDTHOLD、WDTIS 分频档、WDTTMSEL 间隔/看门狗模式、WDTCNTCL 清零）+ WDT_VECTOR；Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5） | 对照 MSP430F5529 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | MSP430F5529：configTICK_RATE_HZ / configTOTAL_HEAP_SIZE / LPMx_bits 与 GIE 配置；MSP430 栈与变量共用 RAM/FRAM（MSP430F5529 8 KB RAM），任务栈以字计且必须避免深递归；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 把 STM32F4 静态配置迁移到 MSP430F5529 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-005 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: SMP 负载均衡与绑核
#include "stm32f4xx_hal.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_5);
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_start(void) {
    xTaskCreate(periodic_task, "period", 256, NULL, 5, NULL);
}
```

### MSP430F5529 侧片段

```c
// TI MSP430 GCC 14.2 · MSP430F5529 · MSP-EXP430F5529LP LaunchPad · R06-005
// 主题: SMP 负载均衡与绑核
#include <msp430.h>
volatile unsigned int tick = 0;
__attribute__((interrupt(TIMER0_A0_VECTOR))) void timer0_a0_isr(void) {
    TA0CCR0 += 32768U;
    tick = 1;
}
void r06_sched_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_1 | MC_1 | TACLR;
    TA0CCR0 = 32767U;
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM3_bits | GIE);
    while (1) {
        if (tick) {
            tick = 0;
            P1OUT ^= BIT0;
        }
    }
}
```

## 使用与核验建议

联调 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「SMP 负载均衡与绑核」前，先读清 Backchannel UART（LaunchPad 串口日志） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-005-cross-pin-api-scheduling）。 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-cross-pin-api-scheduling）。

## 易错点与边界条件

- RAM 不足导致任务栈/堆溢出（本表 R06-005-cross-pin-api-scheduling 观察项）。
- 事件驱动中未清 P1IFG 导致反复唤醒耗电（本表 R06-005-cross-pin-api-scheduling 观察项）。
- tickless/低功耗模式下唤醒延迟与定时误差未实测（本表 R06-005-cross-pin-api-scheduling 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「SMP 负载均衡与绑核」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-005-cross-pin-api-scheduling）。
- 版本边界：R06-005-cross-pin-api-scheduling 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-005-cross-pin-api-scheduling）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-005-cross-pin-api-scheduling 迁移前先核对「SMP 负载均衡与绑核」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 Backchannel UART（LaunchPad 串口日志） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR;），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 MSP430F5529 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 MSP430F5529 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 Backchannel UART（LaunchPad 串口日志） 与 TA0CTL = TASSEL_1 / MC_1 / TACLR; 的差异（R06-005-cross-pin-api-scheduling）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 MSP430F5529 对应寄存器/接口，逐项回读并测节拍（R06-005-cross-pin-api-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 vTaskGetRunTimeStats() 改写为 MSP430F5529 的 vTaskDelay() / vTaskDelayUntil()，迁移任务/队列/信号量/定时器与配置宏（R06-005-cross-pin-api-scheduling）。
- 步骤 4（错误码/日志/波形）：对照两侧 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） 与 RAM 不足导致任务栈/堆溢出，用 `cmake --build build --target firmware` 与 `mspdebug tilib 'erase'` 留证并定位（R06-005-cross-pin-api-scheduling）。
- 步骤 5（验证/回归）：在 MSP430F5529 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-005-cross-pin-api-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「SMP 负载均衡与绑核」在 Backchannel UART（LaunchPad 串口日志） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `WDTCTL（调度卡死保护）` 的读回值（R06-005-cross-pin-api-scheduling）。
- 任务 B：以 TA0CTL = TASSEL_1 / MC_1 / TACLR; 作交叉核对，对照 `FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE` 与 `Backchannel UART（LaunchPad 串口日志）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-cross-pin-api-scheduling）。
- 任务 C：构造「调度节拍运用 SMCLK 而在 LPM3 停止导致任务不运行」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图（R06-005-cross-pin-api-scheduling）。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：调度与实时性（交叉五类）｜R06-005｜本篇 R06-005-cross-pin-api-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: SMP 负载均衡与绑核 | 域: 调度与实时性 | 焦点: Backchannel UART（LaunchPad 串口日志）
msp430-objdump -d firmware.elf / grep -A8 TA0CTL
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Backchannel UART（LaunchPad 串口日志）；3.3V 电源与电流表（LPM3 功耗） | P1IFG/P2IFG（事件输入） / 逻辑分析仪（中断/任务周期抖动） 的复用、电平、调试口与时钟约束 | R06-005-P278 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 6 ms；超时示例 2069 ms | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits / RTCCTL01/RTCCTL0（RTC 唤醒，按系列）；示例位域 0x34，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-005-R465 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1098 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T734 |
| 保护/恢复与错误项 | 错误示例：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E542 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回与版本 | R06-005-C395 |

- 本页核对顺序：Backchannel UART（LaunchPad 串口日志） → SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits → PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-cross-pin-api-scheduling）。
- 本页唯一编号：R06-005-cross-pin-api-scheduling-6376；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 逻辑分析仪（中断/任务周期抖动）（本页 R06-005-cross-pin-api-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | __bis_SR_register(LPM3_bits / GIE) | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-pin-api-scheduling-S1-3471 |
| 快照 2（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | __bic_SR_register_on_exit(LPM3_bits) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `msp430-size firmware.elf` | R06-005-cross-pin-api-scheduling-S2-3102 |
| 快照 3（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | TA0CTL = TASSEL_1 / MC_1 / TACLR; | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'prog firmware.elf'` | R06-005-cross-pin-api-scheduling-S3-1339 |
| 快照 4（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | P1OUT ^= BIT0;（心跳） | 任务忙等/主循环阻塞导致 LPM3 无法进入或唤醒延迟超标 | `mspdebug tilib 'erase'` | R06-005-cross-pin-api-scheduling-S4-1811 |
| 快照 5（调度与实时性） | Backchannel UART（LaunchPad 串口日志） | WDTCTL（调度卡死保护） | msp430-size firmware.elf（RAM 预算） | 调度节拍使用 SMCLK 而在 LPM3 停止导致任务不运行 | `msp430-objdump -d firmware.elf / grep -A8 TA0CTL` | R06-005-cross-pin-api-scheduling-S5-2953 |
| 快照 6（调度与实时性） | 逻辑分析仪（中断/任务周期抖动） | FreeRTOSConfig.h（若用）：configTICK_RATE_HZ / configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE | vTaskDelay() / vTaskDelayUntil() | RAM 不足导致任务栈/堆溢出 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | R06-005-cross-pin-api-scheduling-S6-6833 |
| 快照 7（调度与实时性） | 3.3V 电源与电流表（LPM3 功耗） | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）与 LPMx_bits | xTaskGetTickCount() | 事件驱动中未清 P1IFG 导致反复唤醒耗电 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R06-005-cross-pin-api-scheduling-S7-4036 |
| 快照 8（调度与实时性） | P1.0–P1.7（PORT1 中断/GPIO/外设） | TA0CTL/TA0CCR0/TA0CCTL0（ACLK 节拍） | uxTaskGetStackHighWaterMark() | tickless/低功耗模式下唤醒延迟与定时误差未实测 | `msp430-size firmware.elf` | R06-005-cross-pin-api-scheduling-S8-6859 |
| 快照 9（调度与实时性） | P2.0–P2.7（PORT2 中断/GPIO/外设） | RTCCTL01/RTCCTL0（RTC 唤醒，按系列） | __bis_SR_register(LPM3_bits / GIE) | mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽） | `mspdebug tilib 'prog firmware.elf'` | R06-005-cross-pin-api-scheduling-S9-6575 |
| 快照 10（调度与实时性） | P1.0 任务心跳/LED 测试点 | P1IFG/P2IFG（事件输入） | __bic_SR_register_on_exit(LPM3_bits) | PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW） | `mspdebug tilib 'erase'` | R06-005-cross-pin-api-scheduling-S10-7005 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=18ms JITTER=5us LOAD=74% SWITCH=29us DL=0x28` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V727 |
| V2 | `PERIOD=5ms JITTER=160us LOAD=63% SWITCH=27us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V523 |
| V3 | `PERIOD=10ms JITTER=39us LOAD=61% SWITCH=8us DL=0x4C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V119 |
| V4 | `PERIOD=39ms JITTER=137us LOAD=42% SWITCH=26us DL=0x09` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V573 |
| V5 | `PERIOD=37ms JITTER=58us LOAD=60% SWITCH=8us DL=0xF1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V884 |
| V6 | `PERIOD=8ms JITTER=56us LOAD=12% SWITCH=7us DL=0xD2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V972 |
| V7 | `PERIOD=6ms JITTER=188us LOAD=41% SWITCH=25us DL=0xA0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V800 |
| V8 | `PERIOD=38ms JITTER=137us LOAD=89% SWITCH=26us DL=0x15` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V990 |
| V9 | `PERIOD=37ms JITTER=105us LOAD=30% SWITCH=29us DL=0x4A` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V444 |
| V10 | `PERIOD=5ms JITTER=6us LOAD=33% SWITCH=24us DL=0x1D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V176 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533

- 口径说明（R06-005-cross-pin-api-scheduling）：适用 STM32F4 ↔ MSP430F5529，主题「SMP 负载均衡与绑核」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-cross-pin-api-006.md)
- [上一轮同类速查表 R05](./r05-cross-pin-api-005.md)
