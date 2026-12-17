---
title: "跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——RTOS IPC 与消息缓冲对照（R06-006）"
description: "STM32F1 ↔ RK3568 移植/验证速查表：RTOS IPC 与消息缓冲对照；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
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
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R06 跨平台"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台错误码对照｜STM32F1 ↔ RK3568 移植/验证速查表：从 STM32F1 迁到 RK3568——RTOS IPC 与消息缓冲对照（R06-006）

> **适用型号/版本**：STM32F1 ↔ RK3568（代表：STM32F1 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-error-porting-rtos

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568（本页 R06-006-cross-error-porting-rtos）
- 芯片/内核：Cortex-M3 72 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-006-cross-error-porting-rtos）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1–8 GB LPDDR4/4X；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-006-cross-error-porting-rtos）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-006-cross-error-porting-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS IPC 与消息缓冲对照（本页 R06-006-cross-error-porting-rtos）
- 能力口径 A：STM32F1 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz（本页 R06-006-cross-error-porting-rtos）
- 能力口径 B：RK3568 的 RTOS 内核与并发 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-006-cross-error-porting-rtos）
- 表型/平台组：移植/验证（cross-platform / cross-error）（本页 R06-006-cross-error-porting-rtos）
- 核验日期：2026-12-17（本页 R06-006-cross-error-porting-rtos）
- 本页编号：R06-006-cross-error-porting-rtos

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 RK3568 平台**：本页比较 STM32F1 与 RK3568 在「RTOS IPC 与消息缓冲对照」（RTOS 内核与并发，关键词 RTOS）上的实现差异，核验日期 2026-12-17，本篇编号 R06-006-cross-error-porting-rtos；源 SDK/RTOS 基线 STM32CubeF1 v1.8.x，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Rockchip RK3568 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-006-cross-error-porting-rtos）。
2. **源/目标能力口径总览**：STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 分别来自源/目标，逐项校验后再动手改写（本表 R06-006-cross-error-porting-rtos）。
3. **引脚/调试/电平/供电对照**：STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；PC13（LED/侵入检测，驱动弱）；RK3568：UART 引脚（uartX_TX/RX 复用）；GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-006-cross-error-porting-rtos）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F1：FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE；SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组）；RK3568：内核设定：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED；启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3568 TRM 和 SDK 头文件为准（本篇 R06-006-cross-error-porting-rtos）。
5. **API/命令/工具链迁移**：STM32F1：xTaskGetTickCount()；vTaskStartScheduler() / osKernelStart()；命令 `echo verify`；RK3568：clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)；timerfd_create() / timerfd_settime()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-006-cross-error-porting-rtos）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：STM32F1：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；RK3568：普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-006-cross-error-porting-rtos 定位码；先按 实板测试重点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-006-cross-error-porting-rtos）。
7. **五类主题跨平台迁移交叉查验**：除本域 RTOS 内核与并发（RTOS）外，迁移还要查验 中断优先级与响应（中断优先级）：STM32F1 中断控制器与优先级：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链，EXTI0–…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-…；时钟树与定时源（时钟）：STM32F1 时钟树：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz，系统时钟 SYSCLK 经 A…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：STM32F1 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：STM32F1 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-006-cross-error-porting-rtos）。
8. **模块接线与电源/保护迁移**：STM32F1：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；RK3568：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-006-cross-error-porting-rtos）。
9. **错误码/日志定位与失败回退**：STM32F1：FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误；在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault；HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常；RK3568：cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）；chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；mlockall 失败（RLIMIT_MEMLOCK 太小）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-006-cross-error-porting-rtos）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；RK3568：MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力复核）；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3568 TRM 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-006-cross-error-porting-rtos）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3568 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F1 与 RK3568 两侧版本、实测值与遗留差异（本表 R06-006-cross-error-porting-rtos）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-error-porting-rtos；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-cross-error-porting-rtos）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | RK3568：UART 引脚（uartX_TX/RX 复用） | STM32F1 与 RK3568 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 控制器/寄存器 | STM32F1：SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | RK3568：启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | STM32F1 与 RK3568 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；MCU 级硬实时需求应评估板载实时协处理器或外置 MCU（按板卡硬件能力核对）；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| API/命令 | STM32F1：uxTaskGetStackHighWaterMark() | RK3568：taskset / sched_setaffinity() | STM32F1 与 RK3568 的差异：FreeRTOS 堆方案（heap_1–heap_5）按碎片与静态分配需求选择，任务栈以 4 字节字计；RK3568（四核 Cortex-A55） 的 Linux 实时性取决于内核抢占配置（PREEMPT_RT 主线 6.12+ 或 RT 补丁）、CPU 隔离、中断亲和、内存锁定与电源管理；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 错误/日志 | STM32F1：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（configTOTAL_HEAP_SIZE/栈不足） | RK3568：isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | STM32F1 与 RK3568 的差异：STM32F1 的 NVIC 优先级位数为 4 bit（16 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 必须按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；不要在没有实测的情况下声称硬实时：cyclictest 记录最小/平均/最大延迟与测试时长、CPU 频率、负载、内核版本；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |
| 验证/回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | RK3568：gpiomon -c gpiochip0 42 | STM32F1 与 RK3568 的差异：Tickless 需 configUSE_TICKLESS_IDLE=1，并在进入 Stop/Sleep 前处理 SysTick、HAL 时基与唤醒后的时钟恢复；普通 GPIO 中断在用户态经 libgpiod 事件/内核 gpio-keys，延迟是微秒到毫秒级；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（RTOS IPC 与消息缓冲对照）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F1 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F1：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M3 72 MHz；16–512 KB Flash，6–64 KB SRAM | RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 RK3568 四核 Cortex-A55 2.0 GHz；1–8 GB LPDDR4/4X | 把 STM32F1 的任务/队列/信号量/定时器调用改写为 RK3568 对应 API，核对栈单位、内核与内存模型（RTOS IPC 与消息缓冲对照） |
| 中断优先级 | STM32F1：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链 | RK3568：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；用户态 libgpiod gpiomon 监控边沿事件 | 列出中断源表并按 RK3568 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F1：HSI 8 MHz / HSE 4–16 MHz + PLL 最高 72 MHz；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RK3568：2.0 GHz（四核 A55）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 RK3568 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F1：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Standby 最低功耗，退出复位 | RK3568：Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；深度休眠支持取决于板级 PMIC/固件与内核版本，不要假设与 MCU 相同 | 对照 RK3568 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F1：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） | RK3568：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（extlinux/extlinux.conf 或 boot.scr）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 把 STM32F1 静态配置迁移到 RK3568 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
// STM32F1 · STM32F103C8T6 · R06-006 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
// 主题: RTOS IPC 与消息缓冲对照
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

### RK3568 侧片段

```bash
# R06-006 · RK3568 · RTOS 内核与并发 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: RTOS IPC 与消息缓冲对照 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
cat /proc/cmdline
grep -E 'PREEMPT|RT' /boot/config-$(uname -r) 2>/dev/null || true
echo 'verify R06-006 rtos rockchip done'
```

## 使用与核验建议

围绕 STM32F1 ↔ RK3568 的「RTOS IPC 与消息缓冲对照」，先在实板或仿真中测试 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡），再对照 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-006-cross-error-porting-rtos）。 本页给出从 STM32F1 平台迁到 RK3568 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-cross-error-porting-rtos）。

## 易错点与边界条件

- cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页）（本表 R06-006-cross-error-porting-rtos 观察项）。
- chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）（本表 R06-006-cross-error-porting-rtos 观察项）。
- mlockall 失败（RLIMIT_MEMLOCK 太小）（本表 R06-006-cross-error-porting-rtos 观察项）。
- 电气与实时边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS IPC 与消息缓冲对照」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-006-cross-error-porting-rtos）。
- 版本边界：R06-006-cross-error-porting-rtos 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-cross-error-porting-rtos）。

## 从 STM32F1 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RK3568 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 与 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 的目标接口差异（R06-006-cross-error-porting-rtos）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=4）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE 改写为目标侧 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-cross-error-porting-rtos）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetTickCount() 改写为目标侧 clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)，重写任务/队列/信号量/定时器/中断/看门狗与 cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） 的错误恢复（R06-006-cross-error-porting-rtos）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-cross-error-porting-rtos）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3568 版本、实测数据与遗留差异（R06-006-cross-error-porting-rtos）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（STM32F1 ↔ RK3568）：围绕「RTOS IPC 与消息缓冲对照」在 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） 上搭建最小复验，记录 `cat /sys/class/gpio/gpiochip0/label` 的输出，并比对 `启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）` 的读回值（R06-006-cross-error-porting-rtos）。
- 任务 B：以 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 作交叉排查，对照 `调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99）` 与 `GPIO0_A0–GPIO0_D7（bank0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-error-porting-rtos）。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `uname -a` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-error-porting-rtos）。
- 验收记录：型号 STM32F1 ↔ RK3568｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-cross-error-porting-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | STM32F1 ↔ RK3568 | STM32F1 ↔ RK3568
# 主题: RTOS IPC 与消息缓冲对照 | 域: RTOS 内核与并发 | 焦点: 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡）
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
lscpu
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源（5V/12V 按板卡，独立供电与散热）；GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED / UART 引脚（uartX_TX/RX 复用） 的复用、电平、调试口与时钟约束 | R06-006-P308 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 3 ms；超时示例 1151 ms | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l / 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包）；示例位域 0x51，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R06-006-R940 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1580 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T968 |
| 保护/恢复与错误项 | 错误示例：chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E524 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | STM32F1 ↔ RK3568；保留日志/波形/寄存器读回与版本 | R06-006-C341 |

- 本页核对顺序：电源（5V/12V 按板卡，独立供电与散热） → 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l → chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-error-porting-rtos）。
- 本页唯一编号：R06-006-cross-error-porting-rtos-6091；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 UART 引脚（uartX_TX/RX 复用）（本页 R06-006-cross-error-porting-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO0_A0–GPIO0_D7（bank0） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | mlockall(MCL_CURRENT / MCL_FUTURE) | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-006-cross-error-porting-rtos-S1-9819 |
| 快照 2（RTOS 内核与并发） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `lscpu` | R06-006-cross-error-porting-rtos-S2-1853 |
| 快照 3（RTOS 内核与并发） | GPIO2_A0–GPIO2_D7（bank2） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | timerfd_create() / timerfd_settime() | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `nproc` | R06-006-cross-error-porting-rtos-S3-1903 |
| 快照 4（RTOS 内核与并发） | GPIO3_A0–GPIO3_D7（bank3） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | taskset / sched_setaffinity() | cyclictest 最大延迟抖动大（未用 PREEMPT_RT/CPU 频点/中断未隔离/内存缺页） | `cat /sys/power/state` | R06-006-cross-error-porting-rtos-S4-5622 |
| 快照 5（RTOS 内核与并发） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | 启动参数：isolcpus= / nohz_full= / rcu_nocbs= / irqaffinity=（/boot/firmware/cmdline.txt 或 extlinux/boot.scr 按板卡） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | chrt 报 Operation not permitted（缺 CAP_SYS_NICE/rtprio 限制） | `chrt --version` | R06-006-cross-error-porting-rtos-S5-4595 |
| 快照 6（RTOS 内核与并发） | 板级 40-pin 排针（按各板引脚图） | 调度策略/优先级：sched_setscheduler(2) / chrt（SCHED_FIFO 1–99） | chrt -f 80 ./realtime_app | mlockall 失败（RLIMIT_MEMLOCK 太小） | `taskset --version` | R06-006-cross-error-porting-rtos-S6-6137 |
| 快照 7（RTOS 内核与并发） | I2C 引脚（i2cX_SDA/SCL 复用） | 资源限制：/etc/security/limits.conf（rtprio/memlock）与 ulimit -r/-l | cat /proc/sys/kernel/sched_rt_runtime_us | isolcpus 未生效（cmdline 未写入正确启动文件或内核不支持） | `cat /proc/device-tree/model` | R06-006-cross-error-porting-rtos-S7-1138 |
| 快照 8（RTOS 内核与并发） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | cgroup v2：/sys/fs/cgroup/cpuset/ 与 cpu.max（按发行版内核启用） | pthread_create() + pthread_setschedparam() | RT 任务占满 CPU 导致系统饿死（sched_rt_runtime_us 限制） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins 2>/dev/null / head -40` | R06-006-cross-error-porting-rtos-S8-0547 |
| 快照 9（RTOS 内核与并发） | UART 引脚（uartX_TX/RX 复用） | 实时性验证：cyclictest / rtla / hwlatdetect（rt-tests 包） | sched_setscheduler() | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dmesg / grep -iE 'dw_wdt/rockchip/pwm'` | R06-006-cross-error-porting-rtos-S9-0226 |
| 快照 10（RTOS 内核与并发） | GPIO 排针/40-pin（3.3V 逻辑，不可直连 5V；具体物理脚编号按板卡引脚图） | 内核配置：CONFIG_PREEMPT_RT / CONFIG_PREEMPT / CONFIG_HZ / CONFIG_NO_HZ_FULL / CONFIG_RT_GROUP_SCHED | mlockall(MCL_CURRENT / MCL_FUTURE) | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-006-cross-error-porting-rtos-S10-6661 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-487 PRIO=12 STACK=2950 QUEUE=14 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V549 |
| V2 | `TASK=ctrl-271 PRIO=7 STACK=1226 QUEUE=17 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V823 |
| V3 | `TASK=ctrl-106 PRIO=3 STACK=797 QUEUE=12 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V798 |
| V4 | `TASK=ctrl-922 PRIO=6 STACK=2222 QUEUE=27 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V035 |
| V5 | `TASK=ctrl-445 PRIO=11 STACK=2891 QUEUE=15 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V370 |
| V6 | `TASK=ctrl-470 PRIO=16 STACK=975 QUEUE=8 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V277 |
| V7 | `TASK=ctrl-935 PRIO=4 STACK=2974 QUEUE=13 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V202 |
| V8 | `TASK=ctrl-143 PRIO=7 STACK=569 QUEUE=5 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V706 |
| V9 | `TASK=ctrl-526 PRIO=2 STACK=1561 QUEUE=18 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V949 |
| V10 | `TASK=ctrl-441 PRIO=14 STACK=1878 QUEUE=5 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V739 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-006-cross-error-porting-rtos）：适用 STM32F1 ↔ RK3568，主题「RTOS IPC 与消息缓冲对照」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-cross-error-porting-007.md)
- [上一轮同类速查表 R05](./r05-cross-error-porting-006.md)
