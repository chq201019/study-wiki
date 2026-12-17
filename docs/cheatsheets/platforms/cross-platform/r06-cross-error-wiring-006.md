---
title: "跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ 树莓派 5 · R06-006）"
description: "ESP32 classic ↔ 树莓派 5 模块接线速查表：外部晶振与内部 RC 时钟切换；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R06 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
---

# 跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：外部晶振与内部 RC 时钟切换（ESP32 classic ↔ 树莓派 5 · R06-006）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 5（代表：ESP32 classic ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-cross-error-wiring-clock

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 5（本页 R06-006-cross-error-wiring-clock）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-006-cross-error-wiring-clock）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-006-cross-error-wiring-clock）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-006-cross-error-wiring-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：外部晶振与内部 RC 时钟切换（本页 R06-006-cross-error-wiring-clock）
- 能力口径 A：ESP32 classic 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-cross-error-wiring-clock）
- 能力口径 B：树莓派 5 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-006-cross-error-wiring-clock）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R06-006-cross-error-wiring-clock）
- 核验日期：2026-12-17（本页 R06-006-cross-error-wiring-clock）
- 本页编号：R06-006-cross-error-wiring-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ 树莓派 5**：本页比较 ESP32 classic 与 树莓派 5 在「外部晶振与内部 RC 时钟切换」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-006-cross-error-wiring-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-006-cross-error-wiring-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 TIMG_T0ALARMHI_REG 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 分别来自两侧，不能混用外设实例名（本篇 R06-006-cross-error-wiring-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32 classic：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出比对）；测试点：GPIO 翻转输出时钟/定时中断供示波器测量；树莓派 5：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-006-cross-error-wiring-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；树莓派 5：/sys/class/thermal/thermal_zone*/temp；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32 Technical Reference Manual v5.3 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 和两侧 SDK 头文件比对复位值与保留位（本篇 R06-006-cross-error-wiring-clock）。
5. **API/命令与工具链对照**：ESP32 classic：esp_sleep_enable_timer_wakeup()；esp_rtc_get_time_us()；命令 `idf.py -p /dev/ttyACM0 flash monitor`；树莓派 5：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；命令 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本篇 R06-006-cross-error-wiring-clock）。
6. **主对照表、RTOS 差异表、双平台代码与测试方法**：主表 5 行按「外部晶振与内部 RC 时钟切换」维度并且列出 ESP32 classic 与 树莓派 5 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设定宏逐项对照，代码片段含 ESP32 classic 侧与 树莓派 5 侧两份最小示例，查验卡/快照/示例向量均带 R06-006-cross-error-wiring-clock 定位码；先查验 TIMG_T0ALARMHI_REG 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本表 R06-006-cross-error-wiring-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 运用 ESP-IDF Free…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；中断优先级与响应（中断优先级）：ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；看门狗与复位安全（看门狗）：ESP32 classic 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watch…；调度与实时性（调度）：ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-006-cross-error-wiring-clock）。
8. **模块接线、探针与保护对照**：ESP32 classic：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；树莓派 5：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本篇 R06-006-cross-error-wiring-clock）。
9. **错误码/现象与定位方法对照**：ESP32 classic：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；树莓派 5：cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32 classic 的 `idf.py build` 与 树莓派 5 的 `gpiodetect --version` 留证（本篇 R06-006-cross-error-wiring-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32 classic：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本复核；树莓派 5：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-006-cross-error-wiring-clock）。
11. **从 ESP32 classic 迁到 树莓派 5 的 5 步方法与测试**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 树莓派 5 上逐项测试任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-006-cross-error-wiring-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-cross-error-wiring-clock；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，树莓派 5 依据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本篇 R06-006-cross-error-wiring-clock）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 调试探针接线 | ESP32 classic：32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出核对） | 树莓派 5：物理 7：GPIO4（1-Wire/普通 IO） | ESP32 classic 与 树莓派 5 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 中断/GPIO 测试点 | ESP32 classic：测试点：GPIO 翻转输出时钟/定时中断供示波器测量 | 树莓派 5：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ESP32 classic 与 树莓派 5 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 时钟/复位/供电 | ESP32 classic：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | 树莓派 5：物理 11/13：GPIO17/GPIO27 | ESP32 classic 与 树莓派 5 的差异：ESP32 classic 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 逻辑分析仪/示波器 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 树莓派 5：物理 12：GPIO18（PWM0/时钟） | ESP32 classic 与 树莓派 5 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |
| 测量与验证点 | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | 树莓派 5：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | ESP32 classic 与 树莓派 5 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；对照两侧寄存器/接口/命令后再在 树莓派 5 侧跑最小验证（外部晶振与内部 RC 时钟切换）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32 classic 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX6 双核 240 MHz；520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） | 树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；架构/存储：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器；4/8/16 GB LPDDR4X | 把 ESP32 classic 的任务/队列/信号量/定时器调用改写为 树莓派 5 对应 API，核对栈单位、内核与内存模型（外部晶振与内部 RC 时钟切换） |
| 中断优先级 | ESP32 classic：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源 | 树莓派 5：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核驱动用 threaded IRQ | 列出中断源表并按 树莓派 5 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32 classic：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 树莓派 5：2.4 GHz（四核 A76）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 树莓派 5 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32 classic：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Modem-sleep / Light-sleep / Deep-sleep | 树莓派 5：Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；树莓派无深度睡眠（Linux SBC 常开） | 对照 树莓派 5 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32 classic：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 树莓派 5：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（/boot/firmware/cmdline.txt）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils | 把 ESP32 classic 静态配置迁移到 树莓派 5 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R06-006
// 主题: 外部晶振与内部 RC 时钟切换
#include "esp_timer.h"
#include "driver/gptimer.h"
static bool on_alarm(gptimer_handle_t t, const gptimer_alarm_event_data_t *e, void *ctx) {
    (void)t; (void)e; (void)ctx;
    return false;
}
void r06_clock_init(void) {
    gptimer_handle_t t = NULL;
    gptimer_config_t cfg = { .clk_src = GPTIMER_CLK_SRC_DEFAULT,
        .direction = GPTIMER_COUNT_UP, .resolution_hz = 1000000 };
    gptimer_new_timer(&cfg, &t);
    gptimer_alarm_config_t al = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    gptimer_event_callbacks_t cbs = { .on_alarm = on_alarm };
    gptimer_register_event_callbacks(t, &cbs, NULL);
    gptimer_set_alarm_action(t, &al);
    gptimer_start(t);
    (void)esp_clk_cpu_freq();
    (void)esp_clk_apb_freq();
}
```

### 树莓派 5 侧片段

```bash
# R06-006 · 树莓派 5 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 外部晶振与内部 RC 时钟切换 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-006 clock rpi done'
```

## 使用与核验建议

联调 ESP32 classic ↔ 树莓派 5（ESP32 classic ↔ 树莓派 5）的「外部晶振与内部 RC 时钟切换」前，先读清 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-006-cross-error-wiring-clock）。 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-cross-error-wiring-clock）。

## 易错点与边界条件

- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本篇 R06-006-cross-error-wiring-clock 观察项）。
- PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）（本篇 R06-006-cross-error-wiring-clock 观察项）。
- PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）（本表 R06-006-cross-error-wiring-clock 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册复核，实板异常先断电量测再上电（本表 R06-006-cross-error-wiring-clock）。
- 版本边界：R06-006-cross-error-wiring-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-006-cross-error-wiring-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-006-cross-error-wiring-clock 迁移前先核对「外部晶振与内部 RC 时钟切换」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32 classic 迁到 树莓派 5 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32 classic 与 树莓派 5 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的差异（R06-006-cross-error-wiring-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32 classic 的时钟树、中断优先级与看门狗配置改写为 树莓派 5 对应寄存器/接口，逐项回读并测节拍（R06-006-cross-error-wiring-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32 classic 的 esp_sleep_enable_timer_wakeup() 改写为 树莓派 5 的 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)，迁移任务/队列/信号量/定时器与配置宏（R06-006-cross-error-wiring-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 与 cpufreq 调频/节能策略导致延迟波动（ondemand/powersave），用 `idf.py -p /dev/ttyACM0 flash monitor` 与 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 留证并定位（R06-006-cross-error-wiring-clock）。
- 步骤 5（验证/回归）：在 树莓派 5 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-006-cross-error-wiring-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ESP32 classic ↔ 树莓派 5）：围绕「外部晶振与内部 RC 时钟切换」在 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 上搭建最小测试，记录 `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值（R06-006-cross-error-wiring-clock）。
- 任务 B：以 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 作交叉核对，对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 与 `GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-cross-error-wiring-clock）。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图（R06-006-cross-error-wiring-clock）。
- 验收记录：型号 ESP32 classic ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：时钟树与定时源（交叉五类）｜R06-006｜本篇 R06-006-cross-error-wiring-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | ESP32 classic ↔ 树莓派 5 | ESP32 classic ↔ 树莓派 5
# 主题: 外部晶振与内部 RC 时钟切换 | 域: 时钟树与定时源 | 焦点: 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 12：GPIO18（PWM0/时钟） | /sys/class/thermal/thermal_zone*/temp / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-006-P783 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 9 ms；超时示例 504 ms | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / /sys/devices/system/cpu/cpuidle/（idle 状态）；示例位域 0x2E，按 ESP32 Technical Reference Manual v5.3 读回 | R06-006-R204 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 858 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T610 |
| 保护/恢复与错误项 | 错误示例：PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E039 |
| 复核命令与证据 | `vcgencmd measure_temp` | ESP32 classic ↔ 树莓派 5；保留日志/波形/寄存器读回与版本 | R06-006-C371 |

- 本页核对顺序：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） → /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource → PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） → `vcgencmd measure_temp`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-cross-error-wiring-clock）。
- 本页唯一编号：R06-006-cross-error-wiring-clock-5322；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-006-cross-error-wiring-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-006-cross-error-wiring-clock-S1-3083 |
| 快照 2（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_settime() + epoll_wait() | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-006-cross-error-wiring-clock-S2-9304 |
| 快照 3（时钟树与定时源） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpiodetect --version` | R06-006-cross-error-wiring-clock-S3-7202 |
| 快照 4（时钟树与定时源） | 物理 11/13：GPIO17/GPIO27 | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpiodetect` | R06-006-cross-error-wiring-clock-S4-9800 |
| 快照 5（时钟树与定时源） | 物理 12：GPIO18（PWM0/时钟） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpioinfo` | R06-006-cross-error-wiring-clock-S5-0443 |
| 快照 6（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `gpioget -c gpiochip0 17` | R06-006-cross-error-wiring-clock-S6-1251 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | clock_gettime(CLOCK_MONOTONIC, &ts) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `gpiomon -c gpiochip0 17` | R06-006-cross-error-wiring-clock-S7-2845 |
| 快照 8（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `pinctrl get 12` | R06-006-cross-error-wiring-clock-S8-8601 |
| 快照 9（时钟树与定时源） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_settime() + epoll_wait() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `vcgencmd measure_temp` | R06-006-cross-error-wiring-clock-S9-4444 |
| 快照 10（时钟树与定时源） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `cat /boot/firmware/config.txt / tail -30` | R06-006-cross-error-wiring-clock-S10-1168 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=68MHz APB=12MHz TICK=139Hz PPM=-34 TRIM=0xA9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V154 |
| V2 | `SYSCLK=148MHz APB=51MHz TICK=766Hz PPM=13 TRIM=0x13` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V140 |
| V3 | `SYSCLK=387MHz APB=48MHz TICK=593Hz PPM=15 TRIM=0x35` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V969 |
| V4 | `SYSCLK=214MHz APB=55MHz TICK=415Hz PPM=0 TRIM=0xE1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V569 |
| V5 | `SYSCLK=341MHz APB=57MHz TICK=780Hz PPM=36 TRIM=0x11` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V725 |
| V6 | `SYSCLK=263MHz APB=62MHz TICK=176Hz PPM=39 TRIM=0xE9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V766 |
| V7 | `SYSCLK=328MHz APB=88MHz TICK=299Hz PPM=11 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V238 |
| V8 | `SYSCLK=124MHz APB=31MHz TICK=991Hz PPM=30 TRIM=0x1E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V724 |
| V9 | `SYSCLK=447MHz APB=93MHz TICK=110Hz PPM=-29 TRIM=0x44` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V276 |
| V10 | `SYSCLK=339MHz APB=22MHz TICK=951Hz PPM=-20 TRIM=0x17` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V162 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档

- 口径说明（R06-006-cross-error-wiring-clock）：适用 ESP32 classic ↔ 树莓派 5，主题「外部晶振与内部 RC 时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-cross-error-wiring-001.md)
- [上一轮同类速查表 R05](./r05-cross-error-wiring-006.md)
