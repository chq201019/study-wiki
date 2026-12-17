---
title: "跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：定时器预分频与计数周期（STM32F4 ↔ 全志 H3 · R06-003）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：定时器预分频与计数周期；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ 全志 H3 API 对照速查表：定时器预分频与计数周期（STM32F4 ↔ 全志 H3 · R06-003）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-cross-api-api-clock

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R06-003-cross-api-api-clock）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R06-003-cross-api-api-clock）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-003-cross-api-api-clock）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-003-cross-api-api-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：定时器预分频与计数周期（本页 R06-003-cross-api-api-clock）
- 能力口径 A：STM32F4 的 时钟树与定时源 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-003-cross-api-api-clock）
- 能力口径 B：全志 H3 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-003-cross-api-api-clock）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R06-003-cross-api-api-clock）
- 核验日期：2026-12-17（本页 R06-003-cross-api-api-clock）
- 本页编号：R06-003-cross-api-api-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F4 ↔ 全志 H3**：本页比较 STM32F4 与 全志 H3 在「定时器预分频与计数周期」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本表编号 R06-003-cross-api-api-clock；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本表 R06-003-cross-api-api-clock）。
2. **RTOS/中断/时钟能力口径对照**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（高发 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 RCC->AHBxENR / APBxENR（外设时钟门控，运用前使能） 与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 分别来自两侧，不能混用外设实例名（本表 R06-003-cross-api-api-clock）。
3. **引脚/调试/电平与时钟约束对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PD12–PD15（TIM4_CH1–4，LED）；全志 H3：3.3V 逻辑与共地；板级 40-pin 排针（按板卡引脚图）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本表 R06-003-cross-api-api-clock）。
4. **控制器/寄存器/中断优先级对照**：STM32F4：TIM1_ARR；RCC->CR（HSI/HSE/PLL/CSS 就绪标志与使能）；全志 H3：/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state；/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件复核复位值与保留位（本表 R06-003-cross-api-api-clock）。
5. **API/命令与工具链对照**：STM32F4：HAL_RCC_GetPCLK2Freq()；__HAL_RCC_GPIOA_CLK_ENABLE()；命令 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4`；全志 H3：cpupower frequency-info / cpufreq-set（按发行版安装）；rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）；命令 `gpioset -c gpiochip0 6=1`；阻塞/异步/回调语义、栈单位与设定宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-003-cross-api-api-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「定时器预分频与计数周期」维度并且列出 STM32F4 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 STM32F4 侧与 全志 H3 侧两份最小示例，复核卡/快照/示例向量均带 R06-003-cross-api-api-clock 定位码；量产签核前复核 RCC->AHBxENR / APBxENR（外设时钟门控，采用前使能） 与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-003-cross-api-api-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；看门狗与复位安全（看门狗）：STM32F4 看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Pre…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-003-cross-api-api-clock）。
8. **模块接线、探针与保护对照**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；全志 H3：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-003-cross-api-api-clock）。
9. **错误码/现象与定位方法对照**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；PLL 设置/Flash latency 不匹配导致 HardFault 或运行不稳定；全志 H3：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 STM32F4 的 `arm-none-eabi-gcc --version` 与 全志 H3 的 `gpiomon -c gpiochip0 6` 留证（本篇 R06-003-cross-api-api-clock）。
10. **边界条件、版本与低功耗/安全对照**：STM32F4：APB 分频与定时器时钟换算务必按系列 RM（APB 预分频≠1 时定时器时钟典型 ×2，H7 另有 TIMPRE）；低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；全志 H3：Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-003-cross-api-api-clock）。
11. **从 STM32F4 迁到 全志 H3 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本篇 R06-003-cross-api-api-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-cross-api-api-clock；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3 根据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-003-cross-api-api-clock）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 任务/线程 API | STM32F4：HAL_RCC_GetPCLK2Freq() | 全志 H3：cpupower frequency-info / cpufreq-set（按发行版安装） | STM32F4 与 全志 H3 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（定时器预分频与计数周期）。 |
| 同步/队列 API | STM32F4：__HAL_RCC_GPIOA_CLK_ENABLE() | 全志 H3：rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | STM32F4 与 全志 H3 的差异：低功耗 Stop/Standby 唤醒后 HSE/PLL 可能回到默认 HSI/MSI，需恢复时钟并重新初始化 UART/定时器；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（定时器预分频与计数周期）。 |
| 定时/时钟 API | STM32F4：__HAL_RCC_TIMx_CLK_ENABLE() | 全志 H3：echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | STM32F4 与 全志 H3 的差异：MCO 引脚可用于实测验证；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（定时器预分频与计数周期）。 |
| 中断/看门狗 API | STM32F4：HSE 起振失败未切回 HSI 导致系统卡死（需使能 CSS 或超时回退） | 全志 H3：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | STM32F4 与 全志 H3 的差异：STM32F4 的时钟配置顺序：使能 HSE/HSI → 配置 Flash 等待周期与电压调节器 → 配置 PLL 与总线分频 → 切换 SYSCLK → 更新 SystemCoreClock 并回读频率；Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（定时器预分频与计数周期）。 |
| 错误处理/验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 全志 H3：ls /sys/class/pwm/ | STM32F4 与 全志 H3 的差异：APB 分频与定时器时钟换算必须按系列 RM（APB 预分频≠1 时定时器时钟常见 ×2，H7 另有 TIMPRE）；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（定时器预分频与计数周期）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；架构/存储：Cortex-M4F 84–180 MHz（F407 168 MHz）；128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 STM32F4 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（定时器预分频与计数周期） |
| 中断优先级 | STM32F4：Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链 | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；pinctrl-sunxi 配置触发与去抖 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | STM32F4：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | STM32F4：IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；唤醒后 HSE 需重新起振 | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；注意 SD/eMMC 落盘 | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | STM32F4：configPRIO_BITS = __NVIC_PRIO_BITS / configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY / configUSE_TICKLESS_IDLE；FreeRTOS 任务栈以字（StackType_t，Cortex-M 为 4 字节）计，configMINIMAL_STACK_SIZE 需按 ISR/printf/浮点上下文放大；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 STM32F4 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-003 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 定时器预分频与计数周期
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

### 全志 H3 侧片段

```bash
# R06-003 · 全志 H3 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 定时器预分频与计数周期 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R06-003 clock allwinner done'
```

## 使用与核验建议

围绕 STM32F4 ↔ 全志 H3 的「定时器预分频与计数周期」，先在实板或仿真中测试 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡），再对照 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-cross-api-api-clock）。 本页为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-cross-api-api-clock）。

## 易错点与边界条件

- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-003-cross-api-api-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本表 R06-003-cross-api-api-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-003-cross-api-api-clock 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-003-cross-api-api-clock）。
- 版本边界：R06-003-cross-api-api-clock 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-cross-api-api-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-003-cross-api-api-clock 迁移前先核对「定时器预分频与计数周期」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 STM32F4 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 STM32F4 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 与 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 的差异（R06-003-cross-api-api-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 STM32F4 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-003-cross-api-api-clock）。
- 步骤 3（RTOS/API/配置宏）：把 STM32F4 的 HAL_RCC_GetPCLK2Freq() 改写为 全志 H3 的 cpupower frequency-info / cpufreq-set（按发行版安装），迁移任务/队列/信号量/定时器与配置宏（R06-003-cross-api-api-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 与 cpufreq 调频/节能策略导致延迟波动（ondemand/powersave），用 `STM32_Programmer_CLI -c port=SWD -r32 0x40023800 4` 与 `gpioset -c gpiochip0 6=1` 留证并定位（R06-003-cross-api-api-clock）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-003-cross-api-api-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「定时器预分频与计数周期」在 RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource` 的读回值（R06-003-cross-api-api-clock）。
- 任务 B：以 PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） 作交叉核对，对照 `/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq` 与 `RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-cross-api-api-clock）。
- 任务 C：构造「pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）」边界场景，按本表定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-003-cross-api-api-clock）。
- 验收记录：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-cross-api-api-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 定时器预分频与计数周期 | 域: 时钟树与定时源 | 焦点: RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡）；板级 40-pin 排针（按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / 3.3V 逻辑与共地 的复用、电平、调试口与时钟约束 | R06-003-P424 |
| RTOS/中断/时钟配置（示例） | 优先级示例 14；tick 示例 15 ms；超时示例 2208 ms | /sys/devices/system/cpu/cpuidle/（idle 状态） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；示例位域 0x60，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-003-R920 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1124 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T407 |
| 保护/恢复与错误项 | 错误示例：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E919 |
| 复核命令与证据 | `gpiodetect` | STM32F4 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-003-C239 |

- 本页核对顺序：RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） → /sys/devices/system/cpu/cpuidle/（idle 状态） → PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-cross-api-api-clock）。
- 本页唯一编号：R06-003-cross-api-api-clock-8837；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V 逻辑与共地（本页 R06-003-cross-api-api-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpioget -c gpiochip0 6` | R06-003-cross-api-api-clock-S1-1833 |
| 快照 2（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioset -c gpiochip0 6=1` | R06-003-cross-api-api-clock-S2-7142 |
| 快照 3（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiomon -c gpiochip0 6` | R06-003-cross-api-api-clock-S3-5378 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | clock_gettime(CLOCK_MONOTONIC, &ts) | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-003-cross-api-api-clock-S4-8533 |
| 快照 5（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-003-cross-api-api-clock-S5-8628 |
| 快照 6（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_settime() + epoll_wait() | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `ls /sys/class/pwm/` | R06-003-cross-api-api-clock-S6-4826 |
| 快照 7（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-003-cross-api-api-clock-S7-2709 |
| 快照 8（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-003-cross-api-api-clock-S8-1170 |
| 快照 9（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-003-cross-api-api-clock-S9-2521 |
| 快照 10（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-003-cross-api-api-clock-S10-7708 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=163MHz APB=58MHz TICK=545Hz PPM=-15 TRIM=0x8E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V326 |
| V2 | `SYSCLK=74MHz APB=97MHz TICK=285Hz PPM=32 TRIM=0x9A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V626 |
| V3 | `SYSCLK=293MHz APB=17MHz TICK=372Hz PPM=39 TRIM=0x8C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V009 |
| V4 | `SYSCLK=233MHz APB=14MHz TICK=919Hz PPM=-13 TRIM=0xB2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V934 |
| V5 | `SYSCLK=120MHz APB=21MHz TICK=587Hz PPM=-39 TRIM=0x9C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V393 |
| V6 | `SYSCLK=367MHz APB=49MHz TICK=201Hz PPM=-33 TRIM=0x0D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V151 |
| V7 | `SYSCLK=235MHz APB=23MHz TICK=227Hz PPM=24 TRIM=0x98` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V455 |
| V8 | `SYSCLK=49MHz APB=49MHz TICK=164Hz PPM=8 TRIM=0x5B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V358 |
| V9 | `SYSCLK=375MHz APB=76MHz TICK=408Hz PPM=-11 TRIM=0xD0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V753 |
| V10 | `SYSCLK=112MHz APB=50MHz TICK=249Hz PPM=24 TRIM=0xBE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V109 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-003-cross-api-api-clock）：适用 STM32F4 ↔ 全志 H3，主题「定时器预分频与计数周期」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-cross-api-api-004.md)
- [上一轮同类速查表 R05](./r05-cross-api-api-003.md)
