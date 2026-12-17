---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：软件定时器与定时器服务任务（STM32F4 ↔ 全志 H3 · R06-008）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：软件定时器与定时器服务任务；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ 全志 H3 API 对照速查表：软件定时器与定时器服务任务（STM32F4 ↔ 全志 H3 · R06-008）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-cross-peripheral-api-rtos

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R06-008-cross-peripheral-api-rtos）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R06-008-cross-peripheral-api-rtos）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-008-cross-peripheral-api-rtos）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-008-cross-peripheral-api-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：软件定时器与定时器服务任务（本页 R06-008-cross-peripheral-api-rtos）
- 能力口径 A：STM32F4 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-008-cross-peripheral-api-rtos）
- 能力口径 B：全志 H3 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-008-cross-peripheral-api-rtos）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R06-008-cross-peripheral-api-rtos）
- 核验日期：2026-12-17（本页 R06-008-cross-peripheral-api-rtos）
- 本页编号：R06-008-cross-peripheral-api-rtos

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ 全志 H3**：本页比较 STM32F4 与 全志 H3 在「软件定时器与定时器服务任务」（RTOS 内核与并发，关键词 RTOS）上的真实差异，核验日期 2026-12-17，本表编号 R06-008-cross-peripheral-api-rtos；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-008-cross-peripheral-api-rtos）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 USART1 TX/RX 或板载 VCP（日志打印） 与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 分别来自两侧，不能混用外设实例名（本表 R06-008-cross-peripheral-api-rtos）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PD12–PD15（TIM4_CH1–4，LED）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；全志 H3：板载 LED/按键（gpio-leds/gpio-keys）；调试串口 UART0（ttyS0，115200 8N1）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-008-cross-peripheral-api-rtos）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：TIM1_PSC；TIM1_ARR；全志 H3：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-008-cross-peripheral-api-rtos）。
5. **API/命令与工具链对照**：STM32F4：xTaskCreate() / osThreadNew()；vTaskDelay() / osDelay()；命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；全志 H3：sched_setscheduler()；mlockall(MCL_CURRENT / MCL_FUTURE)；命令 `chrt --version`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-008-cross-peripheral-api-rtos）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「软件定时器与定时器服务任务」维度并列出 STM32F4 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 全志 H3 侧两份最小示例，比对卡/快照/示例向量均带 R06-008-cross-peripheral-api-rtos 定位码；设置前排查 USART1 TX/RX 或板载 VCP（日志打印） 与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-008-cross-peripheral-api-rtos）。
7. **五类主题跨平台交叉对照**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本篇 R06-008-cross-peripheral-api-rtos）。
8. **模块接线、探针与保护对照**：STM32F4：USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-008-cross-peripheral-api-rtos）。
9. **错误码/现象与定位方法对照**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；全志 H3：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 与 全志 H3 的 `taskset --version` 留证（本篇 R06-008-cross-peripheral-api-rtos）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux 实时性取决于内核抢占设置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；勿在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本表 R06-008-cross-peripheral-api-rtos）。
11. **从 STM32F4 迁到 全志 H3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-008-cross-peripheral-api-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-008-cross-peripheral-api-rtos；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-008-cross-peripheral-api-rtos）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：xTaskCreate() / osThreadNew() | 全志 H3：sched_setscheduler() | STM32F4 与 全志 H3 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Allwinner H3（四核 Cortex-A7） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 同步/队列 API | STM32F4：vTaskDelay() / osDelay() | 全志 H3：mlockall(MCL_CURRENT / MCL_FUTURE) | STM32F4 与 全志 H3 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 定时/时钟 API | STM32F4：vTaskDelayUntil() | 全志 H3：clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | STM32F4 与 全志 H3 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 中断/看门狗 API | STM32F4：RCC 外设时钟未使能，寄存器写入无效 | 全志 H3：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | STM32F4 与 全志 H3 的差异：STM32F4 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 错误处理/验证 | STM32F4：STM32CubeMX -q project.ioc | 全志 H3：dmesg / grep -iE 'sunxi/axp/pwm/watchdog' | STM32F4 与 全志 H3 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Allwinner H3（四核 Cortex-A7） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（软件定时器与定时器服务任务） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；唤醒后 HSE 需重新起振 | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；注意 SD/eMMC 落盘 | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 STM32F4 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-008 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 软件定时器与定时器服务任务
#include "stm32f4xx_hal.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
static QueueHandle_t q;
static SemaphoreHandle_t mtx;
static void ctrl_task(void *arg) {
    (void)arg;
    uint32_t v = 0;
    for (;;) {
        if (xQueueReceive(q, &v, pdMS_TO_TICKS(100)) == pdTRUE) {
            xSemaphoreTake(mtx, portMAX_DELAY);
            xSemaphoreGive(mtx);
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
void r06_rtos_init(void) {
    q = xQueueCreate(8, sizeof(uint32_t));
    mtx = xSemaphoreCreateMutex();
    xTaskCreate(ctrl_task, "ctrl", 256, NULL, 4, NULL);
}
```

### 全志 H3 侧片段

```bash
# R06-008 · 全志 H3 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 软件定时器与定时器服务任务 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
echo 'verify R06-008 rtos allwinner done'
```

## 使用与核验建议

处理 STM32F4 ↔ 全志 H3（STM32F4 ↔ 全志 H3）的「软件定时器与定时器服务任务」时，把 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 作为入口、cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-008-cross-peripheral-api-rtos）。 本页为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-008-cross-peripheral-api-rtos）。

## 易错点与边界条件

- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本表 R06-008-cross-peripheral-api-rtos 观察项）。
- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本篇 R06-008-cross-peripheral-api-rtos 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本篇 R06-008-cross-peripheral-api-rtos 观察项）。
- 复现边界：R06-008 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-008-cross-peripheral-api-rtos）。
- 版本边界：R06-008-cross-peripheral-api-rtos 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-008-cross-peripheral-api-rtos）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-008-cross-peripheral-api-rtos 迁移前先核对「软件定时器与定时器服务任务」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 的差异（R06-008-cross-peripheral-api-rtos）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-008-cross-peripheral-api-rtos）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 xTaskCreate() / osThreadNew() 改写为 全志 H3 的 sched_setscheduler()，迁移任务/队列/信号量/定时器与配置宏（R06-008-cross-peripheral-api-rtos）。
- 步骤 4（错误码/日志/波形）：对照两侧 HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） 与 isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持），用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 `chrt --version` 留证并定位（R06-008-cross-peripheral-api-rtos）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-008-cross-peripheral-api-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「软件定时器与定时器服务任务」在 GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） 上搭建最小测试，记录 `gpiomon -c gpiochip0 6` 的输出，并查验 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 的读回值（R06-008-cross-peripheral-api-rtos）。
- 任务 B：以 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 作交叉排查，对照 `资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l` 与 `电源（5V/12V 按板卡，独立供电与散热）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-cross-peripheral-api-rtos）。
- 任务 C：构造「chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）」边界场景，按本表定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图（R06-008-cross-peripheral-api-rtos）。
- 验收记录：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-008｜本篇 R06-008-cross-peripheral-api-rtos｜核验人/日期：______。

```bash
# R06-008 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 软件定时器与定时器服务任务 | 域: RTOS 内核与并发 | 焦点: GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg / grep -i sunxi
uname -a
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册）；I2C/SPI/UART/TWI 复用引脚 | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） / 板载 LED/按键（gpio-leds/gpio-keys） 的复用、电平、调试口与时钟约束 | R06-008-P248 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 15 ms；超时示例 1620 ms | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） / 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；示例位域 0x4B，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-008-R087 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1936 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T239 |
| 保护/恢复与错误项 | 错误示例：RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E367 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40` | STM32F4 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-008-C462 |

- 本页核对顺序：PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册） → cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） → RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-cross-peripheral-api-rtos）。
- 本页唯一编号：R06-008-cross-peripheral-api-rtos-4954；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板载 LED/按键（gpio-leds/gpio-keys）（本页 R06-008-cross-peripheral-api-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `dmesg / grep -i sunxi` | R06-008-cross-peripheral-api-rtos-S1-3715 |
| 快照 2（RTOS 内核与并发） | 3.3V/5V/GND 排针引脚 | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `uname -a` | R06-008-cross-peripheral-api-rtos-S2-8720 |
| 快照 3（RTOS 内核与并发） | 板载 LED/按键（gpio-leds/gpio-keys） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /proc/cmdline` | R06-008-cross-peripheral-api-rtos-S3-7639 |
| 快照 4（RTOS 内核与并发） | 调试串口 UART0（ttyS0，115200 8N1） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /proc/interrupts` | R06-008-cross-peripheral-api-rtos-S4-5526 |
| 快照 5（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | timerfd_create() / timerfd_settime() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-008-cross-peripheral-api-rtos-S5-8215 |
| 快照 6（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | taskset / sched_setaffinity() | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-008-cross-peripheral-api-rtos-S6-8717 |
| 快照 7（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `lscpu` | R06-008-cross-peripheral-api-rtos-S7-7972 |
| 快照 8（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | chrt -f 80 ./realtime_app | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `nproc` | R06-008-cross-peripheral-api-rtos-S8-4654 |
| 快照 9（RTOS 内核与并发） | PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | cat /proc/sys/kernel/sched_rt_runtime_us | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /sys/power/state` | R06-008-cross-peripheral-api-rtos-S9-0792 |
| 快照 10（RTOS 内核与并发） | 板级 40-pin 排针（按板卡引脚图） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | pthread_create() + pthread_setschedparam() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `chrt --version` | R06-008-cross-peripheral-api-rtos-S10-9111 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-708 PRIO=13 STACK=584 QUEUE=12 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V968 |
| V2 | `TASK=ctrl-532 PRIO=13 STACK=1784 QUEUE=23 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V267 |
| V3 | `TASK=ctrl-852 PRIO=1 STACK=2573 QUEUE=24 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V163 |
| V4 | `TASK=ctrl-620 PRIO=2 STACK=4200 QUEUE=18 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V531 |
| V5 | `TASK=ctrl-661 PRIO=13 STACK=1092 QUEUE=4 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V272 |
| V6 | `TASK=ctrl-812 PRIO=17 STACK=896 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V147 |
| V7 | `TASK=ctrl-236 PRIO=13 STACK=2154 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V833 |
| V8 | `TASK=ctrl-672 PRIO=3 STACK=755 QUEUE=13 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V496 |
| V9 | `TASK=ctrl-682 PRIO=16 STACK=4227 QUEUE=5 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V732 |
| V10 | `TASK=ctrl-715 PRIO=12 STACK=3337 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-008-V881 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-008-cross-peripheral-api-rtos）：适用 STM32F4 ↔ 全志 H3，主题「软件定时器与定时器服务任务」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-cross-peripheral-api-009.md)
- [上一轮同类速查表 R05](./r05-cross-peripheral-api-008.md)
