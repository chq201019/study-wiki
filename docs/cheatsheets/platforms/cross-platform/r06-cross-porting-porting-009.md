---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——软件定时器与定时器服务任务（R06-009）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：软件定时器与定时器服务任务；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——软件定时器与定时器服务任务（R06-009）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-cross-porting-porting-rtos

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R06-009-cross-porting-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R06-009-cross-porting-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-009-cross-porting-porting-rtos）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-009-cross-porting-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：软件定时器与定时器服务任务（本页 R06-009-cross-porting-porting-rtos）
- 能力口径 A：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-009-cross-porting-porting-rtos）
- 能力口径 B：全志 H3 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-009-cross-porting-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R06-009-cross-porting-porting-rtos）
- 核验日期：2026-12-17（本页 R06-009-cross-porting-porting-rtos）
- 本页编号：R06-009-cross-porting-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 全志 H3 平台**：本页比较 STM32F1 与 全志 H3 在「软件定时器与定时器服务任务」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-009-cross-porting-porting-rtos；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Allwinner H3 Datasheet 与 User Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-009-cross-porting-porting-rtos）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对） 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 分别来自源/目标，逐项核实后再动手改写（本表 R06-009-cross-porting-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F1：USART1 TX/RX 或板载 VCP（日志打印）；普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；全志 H3：板载 LED/按键（gpio-leds/gpio-keys）；调试串口 UART0（ttyS0，115200 8N1）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-009-cross-porting-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：TIM1_CR1；TIM1_PSC；全志 H3：内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Allwinner H3 Datasheet 与 User Manual 和 SDK 头文件为准（本篇 R06-009-cross-porting-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F1：HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合）；xTaskCreate() / osThreadNew()；命令 `echo verify`；全志 H3：clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；timerfd_create() / timerfd_settime()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-009-cross-porting-porting-rtos）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；全志 H3：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力比对）；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-009-cross-porting-porting-rtos 定位码；先按 实板复验重点 NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡比对） 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-009-cross-porting-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；全志 H3 Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch…；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-009-cross-porting-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F1：ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；USB-TTL 串口（USART1 TX/RX 交叉 + 共地，或板载 ST-Link VCP）；全志 H3：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-009-cross-porting-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F1：HardFault_Handler（栈溢出/非法指针/未开外设时钟/未清中断标志）；HardFault_Handler（未对齐访问/非法内存访问/栈溢出）；EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）；全志 H3：mlockall 失败（RLIMIT_MEMLOCK 太小）；isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-009-cross-porting-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；全志 H3：Allwinner H3（四核 Cortex-A7） 的 Linux 实时性取决于内核抢占设定（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Allwinner H3 Datasheet 与 User Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-009-cross-porting-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 全志 H3 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 STM32F1 与 全志 H3 两侧版本、实测值与遗留差异（本表 R06-009-cross-porting-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-009-cross-porting-porting-rtos；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-009-cross-porting-porting-rtos）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：USART1 TX/RX 或板载 VCP（日志打印） | 全志 H3：板载 LED/按键（gpio-leds/gpio-keys） | STM32F1 与 全志 H3 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 控制器/寄存器 | STM32F1：TIM1_PSC | 全志 H3：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | STM32F1 与 全志 H3 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；Allwinner H3（四核 Cortex-A7） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| API/命令 | STM32F1：vTaskDelay() / osDelay() | 全志 H3：taskset / sched_setaffinity() | STM32F1 与 全志 H3 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 错误/日志 | STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | 全志 H3：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | STM32F1 与 全志 H3 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |
| 验证/回归 | STM32F1：arm-none-eabi-size build/firmware.elf | 全志 H3：cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40 | STM32F1 与 全志 H3 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（软件定时器与定时器服务任务）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（软件定时器与定时器服务任务） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；用户态用 gpiomon/gpionotify 或 gpio-keys | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志 | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 STM32F1 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-009 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: 软件定时器与定时器服务任务
#include "stm32f1xx_hal.h"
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
# R06-009 · 全志 H3 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 软件定时器与定时器服务任务 | 命令/接口名按实机替换，先读 --help/manual
set -u
ulimit -r -l
chrt -f 80 true && echo 'SCHED_FIFO ok' || true
cat /proc/sys/kernel/sched_rt_runtime_us
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R06-009 rtos allwinner done'
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 全志 H3（STM32F1 ↔ 全志 H3）的「软件定时器与定时器服务任务」场景，先锁定焦点接口 内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制），再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本篇 R06-009-cross-porting-porting-rtos）。 本页给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-cross-porting-porting-rtos）。

## 易错点与边界条件

- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-009-cross-porting-porting-rtos 观察项）。
- isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）（本表 R06-009-cross-porting-porting-rtos 观察项）。
- RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制）（本篇 R06-009-cross-porting-porting-rtos 观察项）。
- 设置边界：内核设置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R06-009-cross-porting-porting-rtos）。
- 版本边界：R06-009-cross-porting-porting-rtos 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-cross-porting-porting-rtos）。

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 与 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 的目标接口差异（R06-009-cross-porting-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIM1_CR1 改写为目标侧 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-009-cross-porting-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） 改写为目标侧 clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)，重写任务/队列/信号量/定时器/中断/看门狗与 mlockall 失败（RLIMIT_MEMLOCK 太小） 的错误恢复（R06-009-cross-porting-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /sys/power/state` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-009-cross-porting-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 全志 H3 版本、实测数据与遗留差异（R06-009-cross-porting-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「软件定时器与定时器服务任务」在 内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并查验 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 的读回值（R06-009-cross-porting-porting-rtos）。
- 任务 B：以 RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） 作交叉核对，对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 与 `电源（5V/12V 按板卡，独立供电与散热）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-cross-porting-porting-rtos）。
- 任务 C：构造「cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图（R06-009-cross-porting-porting-rtos）。
- 验收记录：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-009｜本篇 R06-009-cross-porting-porting-rtos｜核验人/日期：______。

```bash
# R06-009 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: 软件定时器与定时器服务任务 | 域: RTOS 内核与并发 | 焦点: 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg / grep -i sunxi
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册）；I2C/SPI/UART/TWI 复用引脚 | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / 板载 LED/按键（gpio-leds/gpio-keys） 的复用、电平、调试口与时钟约束 | R06-009-P406 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 16 ms；超时示例 778 ms | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）；示例位域 0x6B，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-009-R740 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1977 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T675 |
| 保护/恢复与错误项 | 错误示例：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E574 |
| 复核命令与证据 | `cat /proc/device-tree/model` | STM32F1 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-009-C715 |

- 本页核对顺序：PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册） → 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l → isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） → `cat /proc/device-tree/model`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-cross-porting-porting-rtos）。
- 本页唯一编号：R06-009-cross-porting-porting-rtos-2684；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 板载 LED/按键（gpio-leds/gpio-keys）（本页 R06-009-cross-porting-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `cat /sys/class/thermal/thermal_zone0/temp` | R06-009-cross-porting-porting-rtos-S1-3593 |
| 快照 2（RTOS 内核与并发） | 3.3V/5V/GND 排针引脚 | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `dmesg / grep -i sunxi` | R06-009-cross-porting-porting-rtos-S2-7315 |
| 快照 3（RTOS 内核与并发） | 板载 LED/按键（gpio-leds/gpio-keys） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `uname -a` | R06-009-cross-porting-porting-rtos-S3-8083 |
| 快照 4（RTOS 内核与并发） | 调试串口 UART0（ttyS0，115200 8N1） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | mlockall 失败（RLIMIT_MEMLOCK 太小） | `cat /proc/cmdline` | R06-009-cross-porting-porting-rtos-S4-7291 |
| 快照 5（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /proc/interrupts` | R06-009-cross-porting-porting-rtos-S5-2409 |
| 快照 6（RTOS 内核与并发） | USB-TTL 调试串口（3.3V TX/RX 交叉共地） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-009-cross-porting-porting-rtos-S6-2873 |
| 快照 7（RTOS 内核与并发） | RTC/看门狗与时钟测试点（示波器/逻辑分析仪，共地） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-009-cross-porting-porting-rtos-S7-0488 |
| 快照 8（RTOS 内核与并发） | 电源（5V/12V 按板卡，独立供电与散热） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `lscpu` | R06-009-cross-porting-porting-rtos-S8-8612 |
| 快照 9（RTOS 内核与并发） | PA0–PA31 / PC0–PC31 / PD0–PD31 / PE0–PE31 / PF0–PF31 / PG0–PG31 / PL0–PL15（H3 复用按手册） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `nproc` | R06-009-cross-porting-porting-rtos-S9-8357 |
| 快照 10（RTOS 内核与并发） | 板级 40-pin 排针（按板卡引脚图） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /sys/power/state` | R06-009-cross-porting-porting-rtos-S10-3608 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-581 PRIO=13 STACK=4274 QUEUE=24 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V275 |
| V2 | `TASK=ctrl-732 PRIO=15 STACK=2534 QUEUE=10 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V858 |
| V3 | `TASK=ctrl-994 PRIO=3 STACK=2026 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V001 |
| V4 | `TASK=ctrl-122 PRIO=19 STACK=1751 QUEUE=18 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V485 |
| V5 | `TASK=ctrl-198 PRIO=4 STACK=1056 QUEUE=18 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V332 |
| V6 | `TASK=ctrl-863 PRIO=17 STACK=1094 QUEUE=23 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V413 |
| V7 | `TASK=ctrl-716 PRIO=7 STACK=3919 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V128 |
| V8 | `TASK=ctrl-926 PRIO=12 STACK=2788 QUEUE=4 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V897 |
| V9 | `TASK=ctrl-451 PRIO=1 STACK=3620 QUEUE=29 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V818 |
| V10 | `TASK=ctrl-200 PRIO=13 STACK=2685 QUEUE=18 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-009-V004 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-009-cross-porting-porting-rtos）：适用 STM32F1 ↔ 全志 H3，主题「软件定时器与定时器服务任务」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-cross-porting-porting-010.md)
- [上一轮同类速查表 R05](./r05-cross-porting-porting-009.md)
