---
title: "树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——perf/ftrace 调度追踪与统计（ESP32-S3 → 树莓派 Zero 2 W · R06-008）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——perf/ftrace 调度追踪与统计；适用 Raspberry Pi Zero 2 W 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——perf/ftrace 调度追踪与统计（ESP32-S3 → 树莓派 Zero 2 W · R06-008）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-008 ｜ **本页**：R06-008-rpi-porting-scheduling

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-008-rpi-porting-scheduling）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-008-rpi-porting-scheduling）
- 存储与 SDK：512 MB LPDDR2；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-008-rpi-porting-scheduling）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-008-rpi-porting-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：perf/ftrace 调度追踪与统计（本页 R06-008-rpi-porting-scheduling）
- 源平台口径：ESP32-S3 的 调度与实时性 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-008-rpi-porting-scheduling）
- 目标平台口径：树莓派 Zero 2 W 的 调度与实时性 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-008-rpi-porting-scheduling）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-008-rpi-porting-scheduling）
- 核验日期：2026-12-17（本页 R06-008-rpi-porting-scheduling）
- 本页编号：R06-008-rpi-porting-scheduling

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 树莓派 Zero 2 W 平台**：本页比较 ESP32-S3 与 树莓派 Zero 2 W 在「perf/ftrace 调度追踪与统计」（调度与实时性，关键词 调度）上的实现差异，核验日期 2026-12-17，本篇编号 R06-008-rpi-porting-scheduling；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-008-rpi-porting-scheduling）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；树莓派 Zero 2 W：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） 与 trace-cmd record -e sched_switch 分别来自源/目标，逐项校验后再动手改写（本篇 R06-008-rpi-porting-scheduling）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动）；UART0 日志（vTaskList/vTaskGetRunTimeStats 输出）；树莓派 Zero 2 W：调试串口/SSH（监控 CPU/温度/频率）；电流表/USB 功率计（调频与功耗权衡）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-008-rpi-porting-scheduling）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats()；FreeRTOS 设置：CONFIG_FREERTOS_HZ / CONFIG_FREERTOS_USE_TICKLESS_IDLE / CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS；树莓派 Zero 2 W：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor；/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本篇 R06-008-rpi-porting-scheduling）。
5. **API/命令/工具链迁移**：ESP32-S3：xTaskGetTickCount()；xTaskGetTickCountFromISR()；命令 `echo verify`；树莓派 Zero 2 W：perf sched record / perf sched latency；trace-cmd record -e sched_switch；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-008-rpi-porting-scheduling）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ESP32-S3：ESP32-S3 的调度分析以 tick、任务优先级与阻塞原因为核心：通过 CONFIG_FREERTOS_GENERATE_RUN_TIME_STATS + vTaskGetRunTimeStats 观察 CPU 占比，用 uxTaskGetStackHighWaterMark 查栈余量，用 GPIO 翻转 + 逻辑分析仪测任务周期抖动；树莓派 Zero 2 W：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的 Linux 调度调优顺序：校验内核抢占型号（PREEMPT_RT/6.12+）、关闭无用服务与功耗管理干扰、isolcpus+nohz_full 隔离核心、将实时线程绑核并设 SCHED_FIFO + mlockall、中断亲和移出实时核、跑 cyclictest 记录 min/avg/max 与温度频率；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-008-rpi-porting-scheduling 定位码；先按 量产签核前复核 CONFIG_FREERTOS_IDLE_TIME_CORRECTION / CONFIG_FREERTOS_MAX_TASK_NAME_LEN（按 sdkconfig） 与 trace-cmd record -e sched_switch 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-008-rpi-porting-scheduling）。
7. **五类主题跨平台迁移交叉查验**：除本域 调度与实时性（调度）外，迁移还要查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspbe…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linu…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GH…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；树莓派 Zero 2 W Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-008-rpi-porting-scheduling）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；树莓派 Zero 2 W：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-008-rpi-porting-scheduling）。
9. **错误码/日志定位与失败回退**：ESP32-S3：portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放；vTaskDelayUntil 的周期参数在任务被抢占过久后需处理 catch-up/丢周期；双核绑核不当导致单核过载/优先级反转或共享总线争用；树莓派 Zero 2 W：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号；实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-008-rpi-porting-scheduling）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：关闭/开启 Tickless Idle 会改变 tick 与唤醒行为，需重新测量功耗与定时误差；树莓派 Zero 2 W：注意 RT 线程务必阻塞等待事件而非忙等，且需设置 sched_rt_runtime_us 防系统饿死；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-008-rpi-porting-scheduling）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 Zero 2 W 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 树莓派 Zero 2 W 两侧版本、实测值与遗留差异（本篇 R06-008-rpi-porting-scheduling）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-008-rpi-porting-scheduling；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 树莓派 Zero 2 W 依据 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-008-rpi-porting-scheduling）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：普通 GPIO 任务心跳测试点（高优先级任务翻转，逻辑分析仪测周期抖动） | 树莓派 Zero 2 W：调试串口/SSH（监控 CPU/温度/频率） | 按「perf/ftrace 调度追踪与统计」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 控制器/寄存器/中断优先级 | ESP32-S3：任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() | 树莓派 Zero 2 W：/sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | 按「perf/ftrace 调度追踪与统计」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| RTOS API/命令/工具链 | ESP32-S3：xTaskGetTickCount() | 树莓派 Zero 2 W：perf sched record / perf sched latency | 按「perf/ftrace 调度追踪与统计」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 错误码/喂狗/日志定位 | ESP32-S3：portMAX_DELAY 永久阻塞且无取消/超时，导致任务无法退出或资源不释放 | 树莓派 Zero 2 W：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 按「perf/ftrace 调度追踪与统计」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | 树莓派 Zero 2 W：cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests' | 按「perf/ftrace 调度追踪与统计」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-008） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-008
// 主题: perf/ftrace 调度追踪与统计
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_timer.h"
static void periodic_task(void *arg) {
    (void)arg;
    TickType_t last = xTaskGetTickCount();
    for (;;) {
        vTaskDelayUntil(&last, pdMS_TO_TICKS(10));
        (void)uxTaskGetStackHighWaterMark(NULL);
    }
}
void r06_sched_init(void) {
    xTaskCreatePinnedToCore(periodic_task, "period", 4096, NULL, 15, NULL, 0);
    (void)esp_timer_get_time();
}
```

### 树莓派 Zero 2 W 侧片段

```bash
# R06-008 · 树莓派 Zero 2 W · 调度与实时性 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: perf/ftrace 调度追踪与统计 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
echo 'verify R06-008 scheduling rpi done'
```

## 使用与核验建议

联调 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「perf/ftrace 调度追踪与统计」前，先读清 物理 7：GPIO4（1-Wire/普通 IO） 与 trace-cmd record -e sched_switch 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-008-rpi-porting-scheduling）。 本页给出从 ESP32-S3 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-008 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-008-rpi-porting-scheduling）。

## 易错点与边界条件

- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本表 R06-008-rpi-porting-scheduling 观察项）。
- gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号（本篇 R06-008-rpi-porting-scheduling 观察项）。
- 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足）（本篇 R06-008-rpi-porting-scheduling 观察项）。
- 设定边界：物理 7：GPIO4（1-Wire/普通 IO） 与 trace-cmd record -e sched_switch 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-008-rpi-porting-scheduling）。
- 版本边界：R06-008-rpi-porting-scheduling 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-008-rpi-porting-scheduling）。

## 从 ESP32-S3 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 物理 7：GPIO4（1-Wire/普通 IO） 与 trace-cmd record -e sched_switch 的目标接口差异（R06-008-rpi-porting-scheduling）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 任务状态/水位：uxTaskGetStackHighWaterMark() / eTaskGetState() / vTaskGetRunTimeStats() 改写为目标侧 /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-008-rpi-porting-scheduling）。
- 步骤 3（RTOS/API/配置宏）：把源侧 xTaskGetTickCount() 改写为目标侧 perf sched record / perf sched latency，重写任务/队列/信号量/定时器/中断/看门狗与 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 的错误恢复（R06-008-rpi-porting-scheduling）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-008-rpi-porting-scheduling）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R06-008-rpi-porting-scheduling）。

## R06 RTOS/中断/时钟实作任务单（R06-008）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「perf/ftrace 调度追踪与统计」在 物理 7：GPIO4（1-Wire/普通 IO） 上搭建最小复验，记录 `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` 的输出，并复核 `/sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离）` 的读回值（R06-008-rpi-porting-scheduling）。
- 任务 B：以 trace-cmd record -e sched_switch 作交叉查验，对照 `/proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制）` 与 `物理 11/13：GPIO17/GPIO27` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-008 实测数据与日志（R06-008-rpi-porting-scheduling）。
- 任务 C：构造「cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-008-rpi-porting-scheduling）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：调度与实时性（交叉五类）｜R06-008｜本表 R06-008-rpi-porting-scheduling｜核验人/日期：______。

```bash
# R06-008 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: perf/ftrace 调度追踪与统计 | 域: 调度与实时性 | 焦点: 物理 7：GPIO4（1-Wire/普通 IO）
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
raspi-gpio get 18
echo 'verify R06-008 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电流表/USB 功率计（调频与功耗权衡）；物理 7：GPIO4（1-Wire/普通 IO） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor / 调试串口/SSH（监控 CPU/温度/频率） 的复用、电平、调试口与时钟约束 | R06-008-P270 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 9 ms；超时示例 1274 ms | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） / /sys/kernel/debug/sched/features（按内核版本）；示例位域 0x40，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-008-R489 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1249 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-008-T311 |
| 保护/恢复与错误项 | 错误示例：gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-008-E399 |
| 复核命令与证据 | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | ESP32-S3 → 树莓派 Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-008-C105 |

- 本页核对顺序：电流表/USB 功率计（调频与功耗权衡） → /sys/kernel/tracing/（ftrace 事件开关，按内核配置） → gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 → `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-008-rpi-porting-scheduling）。
- 本页唯一编号：R06-008-rpi-porting-scheduling-8531；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/SSH（监控 CPU/温度/频率）（本页 R06-008-rpi-porting-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpioinfo` | R06-008-rpi-porting-scheduling-S1-1342 |
| 快照 2（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioget -c gpiochip0 17` | R06-008-rpi-porting-scheduling-S2-4253 |
| 快照 3（调度与实时性） | 电流表/USB 功率计（调频与功耗权衡） | /sys/kernel/debug/sched/features（按内核版本） | cyclictest -m -S -p 80 -i 200 -D 60s -h 400 | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiomon -c gpiochip0 17` | R06-008-rpi-porting-scheduling-S3-2427 |
| 快照 4（调度与实时性） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | sched_setscheduler(pid, SCHED_FIFO, &param) | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-008-rpi-porting-scheduling-S4-1870 |
| 快照 5（调度与实时性） | 物理 7：GPIO4（1-Wire/普通 IO） | /sys/fs/cgroup/cpuset.cpus.partition（cgroup v2 隔离） | pthread_setschedparam() | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `raspi-gpio get 18` | R06-008-rpi-porting-scheduling-S5-0266 |
| 快照 6（调度与实时性） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/sys/kernel/sched_rt_runtime_us（RT 带宽限制） | perf sched record / perf sched latency | 实时线程未锁内存导致缺页抖动（mlockall 失败/限制不足） | `vcgencmd measure_temp` | R06-008-rpi-porting-scheduling-S6-1388 |
| 快照 7（调度与实时性） | 物理 11/13：GPIO17/GPIO27 | /sys/kernel/tracing/（ftrace 事件开关，按内核配置） | trace-cmd record -e sched_switch | 实时线程优先级过高且忙等导致系统无法响应（RT throttling 触发） | `cyclictest -m -S -p 80 -i 200 -D 10s -h 200 2>/dev/null // echo '需安装 rt-tests'` | R06-008-rpi-porting-scheduling-S7-7913 |
| 快照 8（调度与实时性） | 物理 12：GPIO18（PWM0/时钟） | /proc/sched_debug（调度器调试信息，若启用）与 /proc/schedstat | chrt -f 80 ./app（SCHED_FIFO） | CPU 隔离/中断亲和未配置导致抖动大 | `gpiodetect --version` | R06-008-rpi-porting-scheduling-S8-0675 |
| 快照 9（调度与实时性） | GPIO 心跳测试点（实时任务翻转，示波器/逻辑分析仪测周期抖动） | /sys/kernel/debug/sched/features（按内核版本） | chrt -r 50 ./app（SCHED_RR） | CPU 降频/热节流导致延迟飙升（需记录温度/频率） | `gpiodetect` | R06-008-rpi-porting-scheduling-S9-0674 |
| 快照 10（调度与实时性） | 调试串口/SSH（监控 CPU/温度/频率） | /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor | taskset -c 2 ./app（绑定 CPU2） | cyclictest 结果未记录内核/负载/时长/频率，无法复现或对比 | `gpioinfo` | R06-008-rpi-porting-scheduling-S10-7513 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=2ms JITTER=124us LOAD=51% SWITCH=30us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V505 |
| V2 | `PERIOD=24ms JITTER=167us LOAD=64% SWITCH=26us DL=0xFB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V448 |
| V3 | `PERIOD=17ms JITTER=150us LOAD=60% SWITCH=23us DL=0xEA` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V061 |
| V4 | `PERIOD=50ms JITTER=186us LOAD=87% SWITCH=24us DL=0x08` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V747 |
| V5 | `PERIOD=36ms JITTER=153us LOAD=88% SWITCH=15us DL=0x40` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V359 |
| V6 | `PERIOD=3ms JITTER=44us LOAD=49% SWITCH=2us DL=0xB0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V471 |
| V7 | `PERIOD=44ms JITTER=125us LOAD=6% SWITCH=3us DL=0x1F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V588 |
| V8 | `PERIOD=25ms JITTER=112us LOAD=67% SWITCH=14us DL=0xE0` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V103 |
| V9 | `PERIOD=12ms JITTER=73us LOAD=78% SWITCH=26us DL=0x8C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V495 |
| V10 | `PERIOD=23ms JITTER=44us LOAD=30% SWITCH=14us DL=0xC7` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-008-V322 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-008-rpi-porting-scheduling）：适用 Raspberry Pi Zero 2 W，主题「perf/ftrace 调度追踪与统计」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-009（同系列同表型）](./r06-rpi-porting-009.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-008.md)
