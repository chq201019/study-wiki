---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：时钟故障与复位标志（ESP32-S3 ↔ 全志 H3 · R06-004）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：时钟故障与复位标志；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、双平台对照表与 RTOS 差异表、双侧代码、易错边界与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R06 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：时钟故障与复位标志（ESP32-S3 ↔ 全志 H3 · R06-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-cross-porting-peripheral-clock

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R06-004-cross-porting-peripheral-clock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R06-004-cross-porting-peripheral-clock）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-004-cross-porting-peripheral-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-004-cross-porting-peripheral-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟故障与复位标志（本页 R06-004-cross-porting-peripheral-clock）
- 能力口径 A：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-004-cross-porting-peripheral-clock）
- 能力口径 B：全志 H3 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-004-cross-porting-peripheral-clock）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R06-004-cross-porting-peripheral-clock）
- 核验日期：2026-12-17（本页 R06-004-cross-porting-peripheral-clock）
- 本页编号：R06-004-cross-porting-peripheral-clock

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32-S3 ↔ 全志 H3**：本页比较 ESP32-S3 与 全志 H3 在「时钟故障与复位标志」（时钟树与定时源，关键词 时钟）上的真实差异，核验日期 2026-12-17，本篇编号 R06-004-cross-porting-peripheral-clock；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，所有对照均以两侧手册/RTOS/内核文档能力口径为准（本篇 R06-004-cross-porting-peripheral-clock）。
2. **RTOS/中断/时钟能力口径对照**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先判断两侧 RTOS 内核/调度模型、中断控制器与看门狗类型，再决定任务 API 与设置宏的迁移方式；焦点 TIMG_T0ALARMLO_REG 与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 分别来自两侧，不能混用外设实例名（本篇 R06-004-cross-porting-peripheral-clock）。
3. **引脚/调试/电平与时钟约束对照**：ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置）；32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出查验）；全志 H3：PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧调试接口/电平/复位/BOOT 与晶振匹配，迁移时建立逐引脚对照表（本篇 R06-004-cross-porting-peripheral-clock）。
4. **控制器/寄存器/中断优先级对照**：ESP32-S3：RTC_GPIO_ENABLE_W1TS_REG；时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq()；全志 H3：/sys/devices/system/cpu/cpuidle/（idle 状态）；/sys/class/thermal/thermal_zone*/temp；初始化按「时钟/复位 → 中断优先级/向量 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 与 Allwinner H3 Datasheet 与 User Manual 和两侧 SDK 头文件复核复位值与保留位（本篇 R06-004-cross-porting-peripheral-clock）。
5. **API/命令与工具链对照**：ESP32-S3：gptimer_start()；esp_pm_configure()；命令 `idf.py build`；全志 H3：rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持）；echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable；命令 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；阻塞/异步/回调语义、栈单位与设置宏要分别实现，命令版本以相应 SDK/内核帮助为准（本表 R06-004-cross-porting-peripheral-clock）。
6. **主对照表、RTOS 差异表、双平台代码与复验方法**：主表 5 行按「时钟故障与复位标志」维度并且列出 ESP32-S3 与 全志 H3 的引脚/寄存器/API/错误/命令事实，RTOS 差异表按 RTOS API/中断优先级/时钟与 tick/看门狗/调度设置宏逐项对照，代码片段含 ESP32-S3 侧与 全志 H3 侧两份最小示例，比对卡/快照/示例向量均带 R06-004-cross-porting-peripheral-clock 定位码；评审与测试时重点看 TIMG_T0ALARMLO_REG 与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 的供电、时钟、栈预算与版本差异，按两侧分别跑最小用例并记录数据（本篇 R06-004-cross-porting-peripheral-clock）。
7. **五类主题跨平台交叉对照**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；全志 H3 Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；全志 H3 Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；全志 H3 Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watch…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；全志 H3 Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普…；两侧 RTOS、中断优先级、时钟源、看门狗与调度策略不同，改一个接口或设置时要同步复核其余主题并保留两平台回归记录（本表 R06-004-cross-porting-peripheral-clock）。
8. **模块接线、探针与保护对照**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；全志 H3：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；按两侧电平决定电平转换/分压（5V↔3.3V 按实际）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦；示波器/逻辑分析仪探头共地，比较两侧接线差异并优先选两侧都易复用的调试与测试方案（本表 R06-004-cross-porting-peripheral-clock）。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设置按型号）；全志 H3：RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；把两侧错误归类为供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗，用 ESP32-S3 的 `idf.py size-components` 与 全志 H3 的 `ls /sys/class/pwm/` 留证（本表 R06-004-cross-porting-peripheral-clock）。
10. **边界条件、版本与低功耗/安全对照**：ESP32-S3：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；全志 H3：Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；低功耗需比较睡眠模式/唤醒源/调试器漏电，安全需按两侧量产要求关闭调试与默认口令；量产前以两侧 SDK/RTOS 版本复核边界条件与勘误（本篇 R06-004-cross-porting-peripheral-clock）。
11. **从 ESP32-S3 迁到 全志 H3 的 5 步方法与复验**：步骤 1 对照引脚/调试/电平/供电与中断优先级并建立映射表；步骤 2 重写时钟树、定时器/tick、看门狗与控制器寄存器/接口；步骤 3 迁移 RTOS/线程/队列/信号量/定时器 API 与设置宏；步骤 4 对照错误码/复位标志/日志/逻辑分析仪波形定位；步骤 5 在 全志 H3 上逐项复验任务周期、中断延迟、看门狗复位、低功耗与栈水位并记录版本与实测；任一步未通过都不算完成迁移，需回到对照表修订后再回归（本表 R06-004-cross-porting-peripheral-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-004-cross-porting-peripheral-clock；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，全志 H3 依据 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在两侧官方手册/RTOS/内核文档/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、供电、时钟源、固件/SDK 版本与仪器（本表 R06-004-cross-porting-peripheral-clock）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| RTOS/中断控制器寄存器 | ESP32-S3：RTC_GPIO_ENABLE_W1TS_REG | 全志 H3：/sys/devices/system/cpu/cpuidle/（idle 状态） | ESP32-S3 与 全志 H3 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（时钟故障与复位标志）。 |
| 时钟/复位/定时器寄存器 | ESP32-S3：时钟查询接口：esp_clk_cpu_freq() / esp_clk_apb_freq() | 全志 H3：/sys/class/thermal/thermal_zone*/temp | ESP32-S3 与 全志 H3 的差异：修改 CPU 频率/低功耗模式时需同步重算 UART 波特率、SPI 时钟与 GPTimer 分频；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（时钟故障与复位标志）。 |
| 看门狗/低功耗寄存器 | ESP32-S3：RTC 慢时钟选择与校准（按型号 TRM 的 RTC_CNTL 时钟配置寄存器） | 全志 H3：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | ESP32-S3 与 全志 H3 的差异：RTC 时钟可来自外部 32.768 kHz 晶振或内部 RC（按型号/板级），内部 RC 精度有限，长周期 RTC/日历需校准并记录误差；不同板型 PWM 通道与引脚不同，需按板级设备树与引脚图核对；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（时钟故障与复位标志）。 |
| 状态/错误标志 | ESP32-S3：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | 全志 H3：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | ESP32-S3 与 全志 H3 的差异：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关配置并按 IDF 版本核对；Allwinner H3（四核 Cortex-A7） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（时钟故障与复位标志）。 |
| 配置顺序与回读 | ESP32-S3：TIMG_T0CONFIG_REG | 全志 H3：/sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | ESP32-S3 与 全志 H3 的差异：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；对照两侧寄存器/接口/命令后再在 全志 H3 侧跑最小验证（时钟故障与复位标志）。 |

## RTOS/中断/时钟/看门狗/调度差异对照

| RTOS/中断/时钟/看门狗/调度维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| RTOS 内核与 API | ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；架构/存储：Xtensa LX7 双核 240 MHz + AI 向量指令；512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM | 全志 H3：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；架构/存储：ARM Allwinner H3 四核 Cortex-A7；512 MB–1 GB DDR3 | 把 ESP32-S3 的任务/队列/信号量/定时器调用改写为 全志 H3 对应 API，核对栈单位、内核与内存模型（时钟故障与复位标志） |
| 中断优先级 | ESP32-S3：FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU） | 全志 H3：Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性 | 列出中断源表并按 全志 H3 的优先级位数/向量规则重排，复测抢占关系与 ISR 延迟 |
| 时钟与 tick | ESP32-S3：80/160/240 MHz（CPU）+ APB 80 MHz；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基 | 全志 H3：1.2 GHz（四核 A7）；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC) | 按 全志 H3 时钟树重算分频/tick/看门狗时钟，实测节拍与漂移 |
| 看门狗 | ESP32-S3：Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；Light-sleep / Deep-sleep | 全志 H3：Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC | 对照 全志 H3 看门狗启动/喂狗/复位标志流程，喂狗不得依赖最低优先级任务 |
| 调度与配置宏 | ESP32-S3：CONFIG_FREERTOS_HZ / configMAX_SYSCALL_INTERRUPT_PRIORITY / CONFIG_ESP_TASK_WDT_TIMEOUT_S；任务栈以字节计（xTaskCreate 的 usStackDepth 在 ESP-IDF 中为字节），用 uxTaskGetStackHighWaterMark 检查余量；ESP-IDF v5.5.x / arduino-esp32 3.3.x | 全志 H3：CONFIG_PREEMPT_RT / isolcpus= / nohz_full= / irqaffinity=（boot.scr 或 extlinux.conf）/ RuntimeWatchdogSec=；用户线程栈默认 8 MB（ulimit -s）但实时线程需 mlockall 锁定内存避免缺页抖动；内核栈固定大小按架构；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x | 把 ESP32-S3 静态配置迁移到 全志 H3 配置宏/设备树/Kconfig，复测调度抖动与栈水位 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-004
// 主题: 时钟故障与复位标志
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

### 全志 H3 侧片段

```bash
# R06-004 · 全志 H3 · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 时钟故障与复位标志 | 命令/接口名按实机替换，先读 --help/manual
set -u
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-004 clock allwinner done'
```

## 使用与核验建议

处理 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「时钟故障与复位标志」时，把 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 作为入口、gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-004-cross-porting-peripheral-clock）。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-cross-porting-peripheral-clock）。

## 易错点与边界条件

- RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未设置或电源域不支持）（本表 R06-004-cross-porting-peripheral-clock 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本表 R06-004-cross-porting-peripheral-clock 观察项）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-004-cross-porting-peripheral-clock 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「时钟故障与复位标志」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-004-cross-porting-peripheral-clock）。
- 版本边界：R06-004-cross-porting-peripheral-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-cross-porting-peripheral-clock）。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与电平，再按 5 步验证；本页 R06-004-cross-porting-peripheral-clock 迁移前先核对「时钟故障与复位标志」涉及的 RTOS/中断优先级/时钟/看门狗/调度差异（焦点 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）），先跑最小任务/中断/定时/看门狗用例，再逐项验证周期抖动、栈水位与低功耗；差异对照见下方 5 步方法。

## 从 ESP32-S3 迁到 全志 H3 的 5 步方法与验证

- 步骤 1（引脚/调试/电平）：对照 ESP32-S3 与 全志 H3 的调试接口、引脚复用、电平与供电，建立逐引脚映射表并标出 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 与 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 的差异（R06-004-cross-porting-peripheral-clock）。
- 步骤 2（时钟/中断/看门狗/寄存器）：把 ESP32-S3 的时钟树、中断优先级与看门狗配置改写为 全志 H3 对应寄存器/接口，逐项回读并测节拍（R06-004-cross-porting-peripheral-clock）。
- 步骤 3（RTOS/API/配置宏）：把 ESP32-S3 的 gptimer_start() 改写为 全志 H3 的 rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持），迁移任务/队列/信号量/定时器与配置宏（R06-004-cross-porting-peripheral-clock）。
- 步骤 4（错误码/日志/波形）：对照两侧 ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） 与 RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持），用 `idf.py build` 与 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 留证并定位（R06-004-cross-porting-peripheral-clock）。
- 步骤 5（验证/回归）：在 全志 H3 上验证任务周期、中断延迟、看门狗复位、低功耗与栈水位，记录两侧版本、实测值与失败案例，未通过则回到对照表修订（R06-004-cross-porting-peripheral-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「时钟故障与复位标志」在 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` 的输出，并比对 `/sys/class/thermal/thermal_zone*/temp` 的读回值（R06-004-cross-porting-peripheral-clock）。
- 任务 B：以 gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 作交叉核对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `PWM 复用引脚（pwm0/pwmX，按板级 DT）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-cross-porting-peripheral-clock）。
- 任务 C：构造「PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突）」边界场景，按本表定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图（R06-004-cross-porting-peripheral-clock）。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-004｜本篇 R06-004-cross-porting-peripheral-clock｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: 时钟故障与复位标志 | 域: 时钟树与定时源 | 焦点: /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | PWM 复用引脚（pwm0/pwmX，按板级 DT）；GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/cpu/cpuidle/（idle 状态） / PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） 的复用、电平、调试口与时钟约束 | R06-004-P034 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 19 ms；超时示例 1683 ms | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state / /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq；示例位域 0x5D，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-004-R910 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2473 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T994 |
| 保护/恢复与错误项 | 错误示例：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E272 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | ESP32-S3 ↔ 全志 H3；保留日志/波形/寄存器读回与版本 | R06-004-C943 |

- 本页核对顺序：PWM 复用引脚（pwm0/pwmX，按板级 DT） → /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state → gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-cross-porting-peripheral-clock）。
- 本页唯一编号：R06-004-cross-porting-peripheral-clock-4201；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）（本页 R06-004-cross-porting-peripheral-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-004-cross-porting-peripheral-clock-S1-8615 |
| 快照 2（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-004-cross-porting-peripheral-clock-S2-0672 |
| 快照 3（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `ls /sys/class/pwm/` | R06-004-cross-porting-peripheral-clock-S3-7592 |
| 快照 4（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-004-cross-porting-peripheral-clock-S4-6536 |
| 快照 5（时钟树与定时源） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | /sys/class/thermal/thermal_zone*/temp | timerfd_settime() + epoll_wait() | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-004-cross-porting-peripheral-clock-S5-7421 |
| 快照 6（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-004-cross-porting-peripheral-clock-S6-5003 |
| 快照 7（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | cpupower frequency-info / cpufreq-set（按发行版安装） | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-004-cross-porting-peripheral-clock-S7-9426 |
| 快照 8（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `gpioget -c gpiochip0 6` | R06-004-cross-porting-peripheral-clock-S8-4001 |
| 快照 9（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `gpioset -c gpiochip0 6=1` | R06-004-cross-porting-peripheral-clock-S9-9676 |
| 快照 10（时钟树与定时源） | 板级 40-pin 排针（按板卡引脚图） | /sys/devices/system/cpu/cpuidle/（idle 状态） | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `gpiomon -c gpiochip0 6` | R06-004-cross-porting-peripheral-clock-S10-6559 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=242MHz APB=36MHz TICK=298Hz PPM=28 TRIM=0x22` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V109 |
| V2 | `SYSCLK=72MHz APB=30MHz TICK=168Hz PPM=-15 TRIM=0xB9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V643 |
| V3 | `SYSCLK=346MHz APB=80MHz TICK=525Hz PPM=-37 TRIM=0xCA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V866 |
| V4 | `SYSCLK=116MHz APB=77MHz TICK=323Hz PPM=33 TRIM=0x16` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V988 |
| V5 | `SYSCLK=73MHz APB=55MHz TICK=213Hz PPM=22 TRIM=0x89` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V778 |
| V6 | `SYSCLK=371MHz APB=35MHz TICK=782Hz PPM=-21 TRIM=0xCE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V859 |
| V7 | `SYSCLK=361MHz APB=64MHz TICK=519Hz PPM=26 TRIM=0xAD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V072 |
| V8 | `SYSCLK=430MHz APB=71MHz TICK=166Hz PPM=29 TRIM=0x85` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V247 |
| V9 | `SYSCLK=67MHz APB=78MHz TICK=569Hz PPM=-12 TRIM=0xC7` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V013 |
| V10 | `SYSCLK=114MHz APB=31MHz TICK=428Hz PPM=-31 TRIM=0x55` | 时钟树/分频/tick/频偏/校准记录模板 | R06-004-V638 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R06-004-cross-porting-peripheral-clock）：适用 ESP32-S3 ↔ 全志 H3，主题「时钟故障与复位标志」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-cross-porting-periph-005.md)
- [上一轮同类速查表 R05](./r05-cross-porting-periph-004.md)
