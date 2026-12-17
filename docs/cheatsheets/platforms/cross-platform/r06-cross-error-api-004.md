---
title: "跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：抢占与子优先级配置（STM32F4 ↔ 全志 H3 · R06-004）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：抢占与子优先级配置；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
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
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台错误码对照｜STM32F4 ↔ 全志 H3 API 对照速查表：抢占与子优先级配置（STM32F4 ↔ 全志 H3 · R06-004）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-error-api-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R06-004-cross-error-api-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R06-004-cross-error-api-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-004-cross-error-api-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-004-cross-error-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：抢占与子优先级配置（本页 R06-004-cross-error-api-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-004-cross-error-api-interrupt）
- 能力口径 B：全志 H3 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-004-cross-error-api-interrupt）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R06-004-cross-error-api-interrupt）
- 核验日期：2026-12-17（本页 R06-004-cross-error-api-interrupt）
- 本页编号：R06-004-cross-error-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ 全志 H3**：本页比较 STM32F4 与 全志 H3 在「抢占与子优先级设定」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-004-cross-error-api-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-004-cross-error-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 PA13/PA14（SWDIO/SWCLK） 与 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用） 分别来自两侧，不能混用外设实例名（本表 R06-004-cross-error-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；全志 H3：GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；调试串口/USB（保留，不与目标 GPIO 冲突）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-error-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：TIM1_ARR；NVIC->ISER / ICER / IPR / IP（使能与优先级，HAL_NVIC_SetPriority/EnableIRQ 封装）；全志 H3：内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件比对复位值与保留位（本表 R06-004-cross-error-api-interrupt）。
5. **API/命令与工具链对照**：STM32F4：__disable_irq() / __enable_irq()；NVIC_SetPriority() / NVIC_EnableIRQ()；命令 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'`；全志 H3：epoll_wait() 监听 GPIO event fd；libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()；命令 `ls /sys/class/pwm/`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-004-cross-error-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「抢占与子优先级设定」维度并且列出 STM32F4 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 全志 H3 侧两份最小示例，查验卡/快照/示例向量均带 R06-004-cross-error-api-interrupt 定位码；量产签核前复核 PA13/PA14（SWDIO/SWCLK） 与 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-004-cross-error-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-004-cross-error-api-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；全志 H3：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-004-cross-error-api-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：共享中断/未使能 NVIC 导致回调不进；HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；全志 H3：pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-gcc --version` 与 全志 H3 的 `cat /proc/interrupts / head -30` 留证（本篇 R06-004-cross-error-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（涵盖 FromISR）；全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-004-cross-error-api-interrupt）。
11. **从 STM32F4 迁到 全志 H3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-004-cross-error-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-004-cross-error-api-interrupt；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-004-cross-error-api-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：__disable_irq() / __enable_irq() | 全志 H3：epoll_wait() 监听 GPIO event fd | STM32F4 与 全志 H3 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（抢占与子优先级配置）。 |
| 同步/队列 API | STM32F4：NVIC_SetPriority() / NVIC_EnableIRQ() | 全志 H3：libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | STM32F4 与 全志 H3 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（抢占与子优先级配置）。 |
| 定时/时钟 API | STM32F4：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 全志 H3：libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | STM32F4 与 全志 H3 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（抢占与子优先级配置）。 |
| 中断/看门狗 API | STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | 全志 H3：用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | STM32F4 与 全志 H3 的差异：按 RM 设置分组后统一初始化各外设优先级；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（抢占与子优先级配置）。 |
| 错误处理/验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 全志 H3：gpioinfo | STM32F4 与 全志 H3 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（抢占与子优先级配置）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（抢占与子优先级配置） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 下核心域掉电 | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 STM32F4 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-004 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 抢占与子优先级配置
#include "stm32f4xx_hal.h"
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

### 全志 H3 侧片段

```bash
# R06-004 · 全志 H3 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 抢占与子优先级配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /proc/interrupts | head -20
echo 'verify R06-004 interrupt allwinner done'
```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ 全志 H3 的「抢占与子优先级设定」查验清单复核 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-004-cross-error-api-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-cross-error-api-interrupt）。

## 易错点与边界条件

- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-004-cross-error-api-interrupt 观察项）。
- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本表 R06-004-cross-error-api-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-004-cross-error-api-interrupt 观察项）。
- 复现边界：R06-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-cross-error-api-interrupt）。
- 版本边界：R06-004-cross-error-api-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-004-cross-error-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-error-api-interrupt 迁移前先核对「抢占与子优先级配置」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） 的差异（R06-004-cross-error-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-error-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __disable_irq() / __enable_irq() 改写为 全志 H3 的 epoll_wait() 监听 GPIO event fd，迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-error-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 共享中断/未使能 NVIC 导致回调不进 与 pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复），用 `arm-none-eabi-readelf -S build/firmware.elf / grep -E 'isr_vector/text'` 与 `ls /sys/class/pwm/` 留证并定位（R06-004-cross-error-api-interrupt）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-error-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「抢占与子优先级设定」在 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并比对 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 的读回值（R06-004-cross-error-api-interrupt）。
- 任务 B：以 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用） 作交叉查验，对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-error-api-interrupt）。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `cat /proc/interrupts / head -30` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-error-api-interrupt）。
- 验收记录：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-cross-error-api-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 抢占与子优先级配置 | 域: 中断优先级与响应 | 焦点: /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；3.3V/5V/GND 排针引脚 | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 的复用、电平、调试口与时钟约束 | R06-004-P602 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 17 ms；超时示例 1150 ms | 设备树：interrupt-parent / interrupts 属性与触发类型 / libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；示例位域 0x45，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-004-R671 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2859 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T634 |
| 保护/恢复与错误项 | 错误示例：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E622 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | STM32F4 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-004-C521 |

- 本页核对顺序：示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） → 设备树：interrupt-parent / interrupts 属性与触发类型 → 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-error-api-interrupt）。
- 本页唯一编号：R06-004-cross-error-api-interrupt-9242；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖）（本页 R06-004-cross-error-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-004-cross-error-api-interrupt-S1-5211 |
| 快照 2（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `ls /sys/class/pwm/` | R06-004-cross-error-api-interrupt-S2-0151 |
| 快照 3（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /proc/interrupts / head -30` | R06-004-cross-error-api-interrupt-S3-3098 |
| 快照 4（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-004-cross-error-api-interrupt-S4-2283 |
| 快照 5（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiodetect` | R06-004-cross-error-api-interrupt-S5-6698 |
| 快照 6（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioinfo` | R06-004-cross-error-api-interrupt-S6-5331 |
| 快照 7（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpioget -c gpiochip0 6` | R06-004-cross-error-api-interrupt-S7-4444 |
| 快照 8（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioset -c gpiochip0 6=1` | R06-004-cross-error-api-interrupt-S8-8104 |
| 快照 9（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `gpiomon -c gpiochip0 6` | R06-004-cross-error-api-interrupt-S9-8375 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-004-cross-error-api-interrupt-S10-1440 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI9 PRIO=10 GROUP=NVIC_2 LAT=13us FLAGS=0x93` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V632 |
| V2 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_0 LAT=18us FLAGS=0xE0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V554 |
| V3 | `IRQ=EXTI2 PRIO=7 GROUP=NVIC_3 LAT=8us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V861 |
| V4 | `IRQ=EXTI4 PRIO=4 GROUP=NVIC_1 LAT=27us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V351 |
| V5 | `IRQ=EXTI15 PRIO=8 GROUP=NVIC_2 LAT=29us FLAGS=0xFE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V824 |
| V6 | `IRQ=EXTI13 PRIO=13 GROUP=NVIC_0 LAT=36us FLAGS=0x6B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V034 |
| V7 | `IRQ=EXTI2 PRIO=5 GROUP=NVIC_3 LAT=37us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V840 |
| V8 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_2 LAT=34us FLAGS=0xF4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V232 |
| V9 | `IRQ=EXTI11 PRIO=13 GROUP=NVIC_1 LAT=34us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V792 |
| V10 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_3 LAT=39us FLAGS=0x95` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V131 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-004-cross-error-api-interrupt）：适用 STM32F4 ↔ 全志 H3，主题「抢占与子优先级配置」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-error-api-005.md)
- [上一轮同类速查表 R05](./r05-cross-error-api-004.md)
