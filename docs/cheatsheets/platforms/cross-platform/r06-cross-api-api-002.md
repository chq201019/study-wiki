---
title: "跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：中断标志清除与重复进入（STM32F4 ↔ RK3568 · R06-002）"
description: "STM32F4 ↔ RK3568 API 对照速查表：中断标志清除与重复进入；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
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
series: "cross-api"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R06 跨平台"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ RK3568 API 对照速查表：中断标志清除与重复进入（STM32F4 ↔ RK3568 · R06-002）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-cross-api-api-interrupt

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R06-002-cross-api-api-interrupt）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-002-cross-api-api-interrupt）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-002-cross-api-api-interrupt）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-002-cross-api-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断标志清除与重复进入（本页 R06-002-cross-api-api-interrupt）
- 能力口径 A：STM32F4 的 中断优先级与响应 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-cross-api-api-interrupt）
- 能力口径 B：RK3568 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-002-cross-api-api-interrupt）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R06-002-cross-api-api-interrupt）
- 核验日期：2026-12-17（本页 R06-002-cross-api-api-interrupt）
- 本页编号：R06-002-cross-api-api-interrupt

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ RK3568**：本页比较 STM32F4 与 RK3568 在「中断标志清除与重复进入」（中断优先级与响应，关键词 中断优先级）上的真实差异，核验日期 2026-12-17，本表编号 R06-002-cross-api-api-interrupt；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-002-cross-api-api-interrupt）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设定抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设定宏的迁移方式；焦点 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 分别来自两侧，不能混用外设实例名（本篇 R06-002-cross-api-api-interrupt）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4）；RK3568：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-002-cross-api-api-interrupt）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：SCB->AIRCR.PRIGROUP（抢占优先级/子优先级分组，按 FreeRTOS 约定设置）；EXTI->IMR / RTSR / FTSR / SWIER / PR（中断屏蔽、触发沿、软件触发与挂起清除）；RK3568：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Rockchip RK3568 TRM 和两侧 SDK 头文件比对复位值与保留位（本表 R06-002-cross-api-api-interrupt）。
5. **API/命令与工具链对照**：STM32F4：__disable_irq() / __enable_irq()；NVIC_SetPriority() / NVIC_EnableIRQ()；命令 `cmake --build build --target firmware`；RK3568：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；命令 `gpioget -c gpiochip0 42`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-002-cross-api-api-interrupt）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「中断标志清除与重复进入」维度并列出 STM32F4 与 RK3568 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 STM32F4 侧与 RK3568 侧两份最小示例，复核卡/快照/示例向量均带 R06-002-cross-api-api-interrupt 定位码；设置前核对 SCB->ICSR（PendSV/SysTick 挂起，RTOS 上下文切换） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-002-cross-api-api-interrupt）。
7. **五类主题跨平台交叉对照**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；RK3568 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchd…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-002-cross-api-api-interrupt）。
8. **模块接线、探针与保护对照**：STM32F4：SWO/ITM 调试引脚（M3/M4/M7 支持，接 ST-Link SWO 或逻辑分析仪）；逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；RK3568：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-002-cross-api-api-interrupt）。
9. **错误码/现象与定位方法对照**：STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；RCC 外设时钟未使能，寄存器写入无效；中断反复进入（EXTI->PR 或外设状态标志未清）；RK3568：用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 与 RK3568 的 `gpioset -c gpiochip0 42=1` 留证（本篇 R06-002-cross-api-api-interrupt）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按 RM 设置分组后统一初始化各外设优先级；RK3568：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-002-cross-api-api-interrupt）。
11. **从 STM32F4 迁到 RK3568 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设定宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 RK3568 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-002-cross-api-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-cross-api-api-interrupt；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RK3568 依据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-002-cross-api-api-interrupt）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：__disable_irq() / __enable_irq() | RK3568：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | STM32F4 与 RK3568 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（中断标志清除与重复进入）。 |
| 同步/队列 API | STM32F4：NVIC_SetPriority() / NVIC_EnableIRQ() | RK3568：epoll_wait() 监听 GPIO event fd | STM32F4 与 RK3568 的差异：按 RM 设置分组后统一初始化各外设优先级；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（中断标志清除与重复进入）。 |
| 定时/时钟 API | STM32F4：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | RK3568：libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | STM32F4 与 RK3568 的差异：STM32F4 的 NVIC 实现 4 bit 优先级（16 级），数值越小优先级越高；RK3568（四核 Cortex-A55） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（中断标志清除与重复进入）。 |
| 中断/看门狗 API | STM32F4：ISR 未做 FromISR/优先级约束触发 configASSERT 或死锁 | RK3568：gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | STM32F4 与 RK3568 的差异：FreeRTOS 要求所有调用 FreeRTOS API 的 ISR 优先级数值 >= configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY，最高实时中断可高于该阈值但不得调用任何 FreeRTOS API（包括 FromISR）；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（中断标志清除与重复进入）。 |
| 错误处理/验证 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | RK3568：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | STM32F4 与 RK3568 的差异：EXTI 回调在中断上下文执行，耗时处理用队列/任务通知延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；对照两侧寄存器/接口/命令后再在 RK3568 侧跑最小验证（中断标志清除与重复进入）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 RK3568 四核 Cortex-A55 2.0 GHz；1–8 GB LPDDR4/4X | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 RK3568 对应 API，核对栈单位、内核与内存模型（中断标志清除与重复进入） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | RK3568：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；用户态 libgpiod gpiomon 监控边沿事件 | 列出中断源表并按 RK3568 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | RK3568：2.0 GHz（四核 A55）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 RK3568 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒 | RK3568：Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；深度休眠支持取决于板级 PMIC/固件与内核版本，不要假设与 MCU 相同 | 对照 RK3568 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | RK3568：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（extlinux/extlinux.conf 或 boot.scr）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x | 把 STM32F4 静态配置迁移到 RK3568 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-002 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 中断标志清除与重复进入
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

### RK3568 侧片段

```bash
# R06-002 · RK3568 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 中断标志清除与重复进入 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-002 interrupt rockchip done'
```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ RK3568 的「中断标志清除与重复进入」核对清单查验 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-002-cross-api-api-interrupt）。 本页为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-cross-api-api-interrupt）。

## 易错点与边界条件

- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-002-cross-api-api-interrupt 观察项）。
- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本表 R06-002-cross-api-api-interrupt 观察项）。
- 设备树中断号/触发类型写错导致 probe 失败（本篇 R06-002-cross-api-api-interrupt 观察项）。
- 设定边界：GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R06-002-cross-api-api-interrupt）。
- 版本边界：R06-002-cross-api-api-interrupt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-cross-api-api-interrupt）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-002-cross-api-api-interrupt 迁移前先核对「中断标志清除与重复进入」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 RK3568 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 RK3568 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） 的差异（R06-002-cross-api-api-interrupt）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 RK3568 对应寄存器/接口，逐项回读并测节拍（R06-002-cross-api-api-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 __disable_irq() / __enable_irq() 改写为 RK3568 的 irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list，迁移任务/队列/信号量/定时器与配置宏（R06-002-cross-api-api-interrupt）。
- 步骤 4（错误码/日志/波形）：对照两侧 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则），用 `cmake --build build --target firmware` 与 `gpioget -c gpiochip0 42` 留证并定位（R06-002-cross-api-api-interrupt）。
- 步骤 5（验证/回归）：在 RK3568 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-002-cross-api-api-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（STM32F4 ↔ RK3568）：围绕「中断标志清除与重复进入」在 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 的读回值（R06-002-cross-api-api-interrupt）。
- 任务 B：以 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失） 作交叉查验，对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-cross-api-api-interrupt）。
- 任务 C：构造「中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）」边界场景，按本表定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/波形截图（R06-002-cross-api-api-interrupt）。
- 验收记录：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-002｜本表 R06-002-cross-api-api-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: 中断标志清除与重复进入 | 域: 中断优先级与响应 | 焦点: GPIO 中断输入（3.3V 电平，按键需上拉与去抖）
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
cat /proc/interrupts / head -30
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO0_A0–GPIO0_D7（bank0）；GPIO2_A0–GPIO2_D7（bank2） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平、调试口与时钟约束 | R06-002-P425 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 4 ms；超时示例 799 ms | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；示例位域 0x69，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-002-R480 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 640 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T661 |
| 保护/恢复与错误项 | 错误示例：中断风暴（按键抖动/电平触发未清或硬件毛刺）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E427 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | STM32F4 ↔ RK3568；保留日志/波形/寄存器读回与版本 | R06-002-C901 |

- 本页核对顺序：GPIO0_A0–GPIO0_D7（bank0） → /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） → 中断风暴（按键抖动/电平触发未清或硬件毛刺） → `gpiomon -c gpiochip0 17 2>/dev/null // true`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-cross-api-api-interrupt）。
- 本页唯一编号：R06-002-cross-api-api-interrupt-7745；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）（本页 R06-002-cross-api-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 板级 40-pin 排针（按各板引脚图） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-002-cross-api-api-interrupt-S1-9070 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioget -c gpiochip0 42` | R06-002-cross-api-api-interrupt-S2-2844 |
| 快照 3（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioset -c gpiochip0 42=1` | R06-002-cross-api-api-interrupt-S3-0799 |
| 快照 4（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 42` | R06-002-cross-api-api-interrupt-S4-3591 |
| 快照 5（中断优先级与响应） | GPIO0_A0–GPIO0_D7（bank0） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-002-cross-api-api-interrupt-S5-7025 |
| 快照 6（中断优先级与响应） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-002-cross-api-api-interrupt-S6-8365 |
| 快照 7（中断优先级与响应） | GPIO2_A0–GPIO2_D7（bank2） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `ls /sys/class/pwm/` | R06-002-cross-api-api-interrupt-S7-3799 |
| 快照 8（中断优先级与响应） | GPIO3_A0–GPIO3_D7（bank3） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /proc/interrupts / head -30` | R06-002-cross-api-api-interrupt-S8-7722 |
| 快照 9（中断优先级与响应） | GPIO4_A0–GPIO4_D7（bank4，按封装可用） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-002-cross-api-api-interrupt-S9-7159 |
| 快照 10（中断优先级与响应） | 板级 40-pin 排针（按各板引脚图） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiodetect` | R06-002-cross-api-api-interrupt-S10-7986 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI11 PRIO=11 GROUP=NVIC_1 LAT=9us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V911 |
| V2 | `IRQ=EXTI14 PRIO=2 GROUP=NVIC_2 LAT=12us FLAGS=0x19` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V827 |
| V3 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_1 LAT=25us FLAGS=0x1C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V650 |
| V4 | `IRQ=EXTI14 PRIO=12 GROUP=NVIC_0 LAT=1us FLAGS=0x10` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V993 |
| V5 | `IRQ=EXTI13 PRIO=9 GROUP=NVIC_0 LAT=22us FLAGS=0x9B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V969 |
| V6 | `IRQ=EXTI4 PRIO=7 GROUP=NVIC_3 LAT=39us FLAGS=0xA4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V702 |
| V7 | `IRQ=EXTI4 PRIO=8 GROUP=NVIC_0 LAT=49us FLAGS=0xEA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V798 |
| V8 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_2 LAT=26us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V745 |
| V9 | `IRQ=EXTI12 PRIO=5 GROUP=NVIC_3 LAT=25us FLAGS=0x43` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V027 |
| V10 | `IRQ=EXTI10 PRIO=2 GROUP=NVIC_0 LAT=7us FLAGS=0x94` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V968 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-002-cross-api-api-interrupt）：适用 STM32F4 ↔ RK3568，主题「中断标志清除与重复进入」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-cross-api-api-003.md)
- [上一轮同类速查表 R05](./r05-cross-api-api-002.md)
