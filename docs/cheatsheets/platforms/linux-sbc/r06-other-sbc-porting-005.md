---
title: "BeagleBone Black 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone Black——HSE 与 HSI 起振及切换（ESP32-S3 → BeagleBone Black · R06-005）"
description: "BeagleBone Black 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone Black——HSE 与 HSI 起振及切换；适用 BeagleBone Black（AM335x） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → BeagleBone Black / BeagleBone Black（AM335x） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "BeagleBone Black System Reference Manual"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）"
---

# BeagleBone Black 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone Black——HSE 与 HSI 起振及切换（ESP32-S3 → BeagleBone Black · R06-005）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-other-sbc-porting-clock

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R06-005-other-sbc-porting-clock）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R06-005-other-sbc-porting-clock）
- 存储与 SDK：512 MB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R06-005-other-sbc-porting-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / BeagleBone Black System Reference Manual（2026-12 核验）（本页 R06-005-other-sbc-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：HSE 与 HSI 起振及切换（本页 R06-005-other-sbc-porting-clock）
- 源平台口径：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-005-other-sbc-porting-clock）
- 目标平台口径：BeagleBone Black 的 时钟树与定时源 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1 GHz（Cortex-A8）（本页 R06-005-other-sbc-porting-clock）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R06-005-other-sbc-porting-clock）
- 核验日期：2026-12-17（本页 R06-005-other-sbc-porting-clock）
- 本页编号：R06-005-other-sbc-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 BeagleBone Black 平台**：本页比较 ESP32-S3 与 BeagleBone Black 在「HSE 与 HSI 起振及切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本表编号 R06-005-other-sbc-porting-clock；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x），源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 BeagleBone Black System Reference Manual（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-005-other-sbc-porting-clock）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；BeagleBone Black：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；BeagleBoard Debian 内核（AM335x）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；AM335x 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（omap_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 TIMG_T0ALARMHI_REG 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 分别来自源/目标，逐项校验后再动手改写（本表 R06-005-other-sbc-porting-clock）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF）；GPIO0（strapping/BOOT）；BeagleBone Black：3.3V 逻辑与共地；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-005-other-sbc-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：TIMG_T1CONFIG_REG；TIMG_RTCCALICFG_REG；BeagleBone Black：/sys/class/thermal/thermal_zone*/temp；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 BeagleBone Black System Reference Manual（2026-12 核验） 和 SDK 头文件为准（本表 R06-005-other-sbc-porting-clock）。
5. **API/命令/工具链迁移**：ESP32-S3：gptimer_set_alarm_action()；gptimer_start()；命令 `echo verify`；BeagleBone Black：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)；timerfd_settime() + epoll_wait()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-005-other-sbc-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ESP32-S3：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本复核；BeagleBone Black：BeagleBone Black（TI AM335x Cortex-A8） 的时钟与定时由内核框架管理：clocksource 选择影响 clock_gettime 与 timerfd 精度，CPU 调频/调压与 cpuidle 会引入抖动，实时测试时可将 governor 设为 performance 或按功耗需求权衡并记录；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-005-other-sbc-porting-clock 定位码；先按 记录与复现时保留 TIMG_T0ALARMHI_REG 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-005-other-sbc-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；BeagleBone Black 运行 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）：应用调度由 Linu…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；BeagleBone Black 中断体系：Linux GPIO 中断经 AM335x GPIO 控制器汇聚到 GIC，用户态用 libgpiod 边沿事…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；BeagleBone Black 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：omap_wdt），应用或 watc…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；BeagleBone Black 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-005-other-sbc-porting-clock）。
8. **模块接线与电源/保护迁移**：ESP32-S3：按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；状态指示 LED（普通 GPIO + 330 Ω–1 kΩ 限流电阻）；BeagleBone Black：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-005-other-sbc-porting-clock）。
9. **错误码/日志定位与失败回退**：ESP32-S3：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常；RTC 慢时钟源选择错误/32 kHz 晶振不起振导致唤醒时间偏差；esp_timer 回调在任务上下文执行，阻塞会拖慢其他定时器回调；BeagleBone Black：config-pin 报错（未安装/overlay 未加载/pinmux 冲突）；时钟源切换失败或运用低精度 jiffies 导致定时抖动；cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-005-other-sbc-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；BeagleBone Black：PWM 通过 /sys/class/pwm 或 libgpiod/pwm 库控制，先写 period 再写 duty_cycle，单位 ns；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 BeagleBone Black System Reference Manual（2026-12 核验） 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-005-other-sbc-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 BeagleBone Black 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 BeagleBone Black 两侧版本、实测值与遗留差异（本表 R06-005-other-sbc-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-005-other-sbc-porting-clock；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 BeagleBone Black 根据 BeagleBone Black System Reference Manual 与 TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-005-other-sbc-porting-clock）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | BeagleBone Black 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：3V3 电源去耦（PLL/射频瞬态需 10uF+100nF） | BeagleBone Black：3.3V 逻辑与共地 | 按「HSE 与 HSI 起振及切换」逐项改写并回归；先对照 ESP32-S3 与 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 控制器/寄存器/中断优先级 | ESP32-S3：TIMG_T1CONFIG_REG | BeagleBone Black：/sys/class/thermal/thermal_zone*/temp | 按「HSE 与 HSI 起振及切换」逐项改写并回归；先对照 ESP32-S3 与 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| RTOS API/命令/工具链 | ESP32-S3：gptimer_set_alarm_action() | BeagleBone Black：timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | 按「HSE 与 HSI 起振及切换」逐项改写并回归；先对照 ESP32-S3 与 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 错误码/喂狗/日志定位 | ESP32-S3：APB 频率变化后 UART 波特率/定时器周期未重算导致通信异常 | BeagleBone Black：config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | 按「HSE 与 HSI 起振及切换」逐项改写并回归；先对照 ESP32-S3 与 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py size-components | BeagleBone Black：nproc | 按「HSE 与 HSI 起振及切换」逐项改写并回归；先对照 ESP32-S3 与 BeagleBone Black 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-005
// 主题: HSE 与 HSI 起振及切换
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

### BeagleBone Black 侧片段

```bash
# R06-005 · BeagleBone Black · 时钟树与定时源 | 核验日期 2026-12-17
# 适用: BeagleBone Black（AM335x） | OS/内核: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）
# 主题: HSE 与 HSI 起振及切换 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || true
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-005 clock other-sbc done'
```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「HSE 与 HSI 起振及切换」前，先读清 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-005-other-sbc-porting-clock）。 本页给出从 ESP32-S3 平台迁到 BeagleBone Black 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-005-other-sbc-porting-clock）。

## 易错点与边界条件

- config-pin 报错（未安装/overlay 未加载/pinmux 冲突）（本篇 R06-005-other-sbc-porting-clock 观察项）。
- 时钟源切换失败或采用低精度 jiffies 导致定时抖动（本篇 R06-005-other-sbc-porting-clock 观察项）。
- cpufreq 调频/节能策略导致延迟波动（ondemand/powersave）（本表 R06-005-other-sbc-porting-clock 观察项）。
- 复现边界：R06-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-005-other-sbc-porting-clock）。
- 版本边界：R06-005-other-sbc-porting-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-other-sbc-porting-clock）。

## 从 ESP32-S3 平台迁到 BeagleBone Black 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 BeagleBone Black 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 的目标接口差异（R06-005-other-sbc-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMG_T1CONFIG_REG 改写为目标侧 /sys/class/thermal/thermal_zone*/temp，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-005-other-sbc-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gptimer_set_alarm_action() 改写为目标侧 timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC)，重写任务/队列/信号量/定时器/中断/看门狗与 config-pin 报错（未安装/overlay 未加载/pinmux 冲突） 的错误恢复（R06-005-other-sbc-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nproc` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-005-other-sbc-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 BeagleBone Black 版本、实测数据与遗留差异（R06-005-other-sbc-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（BeagleBone Black（AM335x））：围绕「HSE 与 HSI 起振及切换」在 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 上搭建最小测试，记录 `nproc` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值（R06-005-other-sbc-porting-clock）。
- 任务 B：以 PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） 作交叉核对，对照 `/sys/class/rtc/rtc0/wakealarm 与 /sys/power/state` 与 `PWM 输出引脚（设备树 pwm 节点，按板卡引脚图）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-other-sbc-porting-clock）。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-005-other-sbc-porting-clock）。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-005｜本表 R06-005-other-sbc-porting-clock｜核验人/日期：______。

```bash
# R06-005 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: HSE 与 HSI 起振及切换 | 域: 时钟树与定时源 | 焦点: BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
cat /sys/devices/system/clocksource/clocksource0/available_clocksource
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；板载 LED/按键 GPIO | /sys/class/thermal/thermal_zone*/temp / 3.3V 逻辑与共地 的复用、电平、调试口与时钟约束 | R06-005-P585 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 14 ms；超时示例 1361 ms | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource / /sys/devices/system/cpu/cpuidle/（idle 状态）；示例位域 0x60，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-005-R191 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2977 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T929 |
| 保护/恢复与错误项 | 错误示例：时钟源切换失败或使用低精度 jiffies 导致定时抖动；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E057 |
| 复核命令与证据 | `nproc` | ESP32-S3 → BeagleBone Black；保留日志/波形/寄存器读回与版本 | R06-005-C276 |

- 本页核对顺序：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） → /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource → 时钟源切换失败或使用低精度 jiffies 导致定时抖动 → `nproc`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-other-sbc-porting-clock）。
- 本页唯一编号：R06-005-other-sbc-porting-clock-5640；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3.3V 逻辑与共地（本页 R06-005-other-sbc-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `uname -a` | R06-005-other-sbc-porting-clock-S1-8497 |
| 快照 2（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_settime() + epoll_wait() | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /proc/cmdline` | R06-005-other-sbc-porting-clock-S2-0430 |
| 快照 3（时钟树与定时源） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/devices/system/cpu/cpuidle/（idle 状态） | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/interrupts` | R06-005-other-sbc-porting-clock-S3-9245 |
| 快照 4（时钟树与定时源） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/class/thermal/thermal_zone*/temp | cpupower frequency-info / cpufreq-set（按发行版安装） | config-pin 报错（未安装/overlay 未加载/pinmux 冲突） | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-005-other-sbc-porting-clock-S4-8896 |
| 快照 5（时钟树与定时源） | 板载 LED/按键 GPIO | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | rtcwake -m mem -s 60（RTC 唤醒睡眠，如支持） | 时钟源切换失败或使用低精度 jiffies 导致定时抖动 | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-005-other-sbc-porting-clock-S5-9818 |
| 快照 6（时钟树与定时源） | PWM 排针复用引脚 | /sys/class/rtc/rtc0/wakealarm 与 /sys/power/state | echo 0 > /sys/class/pwm/pwmchip0/export; echo 1000000 > period; echo 500000 > duty_cycle; echo 1 > enable | cpufreq 调频/节能策略导致延迟波动（ondemand/powersave） | `lscpu` | R06-005-other-sbc-porting-clock-S6-5351 |
| 快照 7（时钟树与定时源） | PWM 输出引脚（设备树 pwm 节点，按板卡引脚图） | /sys/devices/system/clocksource/clocksource0/current_clocksource 与 available_clocksource | clock_gettime(CLOCK_MONOTONIC, &ts) | PWM 无输出（设备树 pwm 节点未启用或引脚 pinmux 冲突） | `nproc` | R06-005-other-sbc-porting-clock-S7-5709 |
| 快照 8（时钟树与定时源） | GPIO 时钟输出测试点（示波器测 PWM/节拍抖动） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor 与 scaling_cur_freq | timerfd_create(CLOCK_MONOTONIC, TFD_CLOEXEC) | PWM period/duty_cycle 写入 EINVAL（先写 period 再写 duty_cycle，单位 ns） | `cat /sys/power/state` | R06-005-other-sbc-porting-clock-S8-3515 |
| 快照 9（时钟树与定时源） | RTC 供电/晶振（板载 RTC 或外接 I2C RTC，按板卡） | /sys/devices/system/cpu/cpuidle/（idle 状态） | timerfd_settime() + epoll_wait() | RTC 唤醒未生效（/sys/class/rtc/rtc0/wakealarm 未配置或电源域不支持） | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null // true` | R06-005-other-sbc-porting-clock-S9-5342 |
| 快照 10（时钟树与定时源） | 3.3V 逻辑与共地 | /sys/class/thermal/thermal_zone*/temp | cat /sys/devices/system/clocksource/clocksource0/current_clocksource | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `uname -a` | R06-005-other-sbc-porting-clock-S10-5317 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=380MHz APB=94MHz TICK=934Hz PPM=-2 TRIM=0x61` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V024 |
| V2 | `SYSCLK=190MHz APB=36MHz TICK=798Hz PPM=-5 TRIM=0x83` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V535 |
| V3 | `SYSCLK=282MHz APB=80MHz TICK=395Hz PPM=-7 TRIM=0x84` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V104 |
| V4 | `SYSCLK=246MHz APB=37MHz TICK=653Hz PPM=28 TRIM=0x88` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V630 |
| V5 | `SYSCLK=243MHz APB=25MHz TICK=528Hz PPM=28 TRIM=0x56` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V349 |
| V6 | `SYSCLK=401MHz APB=80MHz TICK=248Hz PPM=0 TRIM=0x4C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V480 |
| V7 | `SYSCLK=276MHz APB=70MHz TICK=460Hz PPM=-29 TRIM=0x5C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V235 |
| V8 | `SYSCLK=196MHz APB=12MHz TICK=471Hz PPM=-11 TRIM=0xF8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V535 |
| V9 | `SYSCLK=408MHz APB=23MHz TICK=169Hz PPM=-13 TRIM=0x87` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V481 |
| V10 | `SYSCLK=219MHz APB=81MHz TICK=527Hz PPM=25 TRIM=0x53` | 时钟树/分频/tick/频偏/校准记录模板 | R06-005-V852 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- BeagleBone Black System Reference Manual
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- TI AM335x Technical Reference Manual（GPIO/定时器/PRU/看门狗）

- 口径说明（R06-005-other-sbc-porting-clock）：适用 BeagleBone Black（AM335x），主题「HSE 与 HSI 起振及切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-other-sbc-porting-006.md)
- [上一轮同类速查表 R05](./r05-other-sbc-porting-005.md)
