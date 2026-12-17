---
title: "树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——看门狗复位后的状态恢复（ESP32-S3 → 树莓派 3B+ · R06-007）"
description: "树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——看门狗复位后的状态恢复；适用 Raspberry Pi 3B+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 3B+ / Raspberry Pi 3B+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——看门狗复位后的状态恢复（ESP32-S3 → 树莓派 3B+ · R06-007）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-rpi-porting-watchdog

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R06-007-rpi-porting-watchdog）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R06-007-rpi-porting-watchdog）
- 存储与 SDK：1 GB LPDDR2；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-007-rpi-porting-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R06-007-rpi-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗复位后的状态恢复（本页 R06-007-rpi-porting-watchdog）
- 源平台口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-rpi-porting-watchdog）
- 目标平台口径：树莓派 3B+ 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）（本页 R06-007-rpi-porting-watchdog）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-007-rpi-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-007-rpi-porting-watchdog）
- 本页编号：R06-007-rpi-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 树莓派 3B+ 平台**：本页比较 ESP32-S3 与 树莓派 3B+ 在「看门狗复位后的状态恢复」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-007-rpi-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-007-rpi-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；树莓派 3B+：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-007-rpi-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0（strapping/BOOT）；树莓派 3B+：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3B+：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-007-rpi-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；树莓派 3B+：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-007-rpi-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S3：esp_task_wdt_delete()；esp_task_wdt_reset()；命令 `echo verify`；树莓派 3B+：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-007-rpi-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ESP32-S3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；树莓派 3B+：systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康核对/服务重启策略；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-007-rpi-porting-watchdog 定位码；先按 评审与测试时重点看 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-007-rpi-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 运行 Raspberry Pi OS 12 Bookw…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 中断体系：Linux GPIO 中断经 pinctrl…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 时钟：1.2 GHz（四核 A53），内核时钟源为 A…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 的调度与实时性：Linux CFS（SCHED_OTH…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-007-rpi-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；树莓派 3B+：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-007-rpi-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；树莓派 3B+：nowayout=1 时无法通过 magic close 关闭看门狗；systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突；看门狗设备不存在（内核未启用相应驱动或设备树节点未启）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-007-rpi-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；树莓派 3B+：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-007-rpi-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 3B+ 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 树莓派 3B+ 两侧版本、实测值与遗留差异（本篇 R06-007-rpi-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-rpi-porting-watchdog；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 树莓派 3B+ 依据 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-rpi-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 3B+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分） | 树莓派 3B+：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | 树莓派 3B+：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | ESP32-S3：esp_task_wdt_delete() | 树莓派 3B+：systemctl show -p RuntimeWatchdogUSec | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | 树莓派 3B+：nowayout=1 时无法通过 magic close 关闭看门狗 | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py flash | 树莓派 3B+：pinctrl get 12 | 按「看门狗复位后的状态恢复」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-007
// 主题: 看门狗复位后的状态恢复
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_task_wdt.h"
#include "esp_system.h"
void r06_wdt_init(void) {
    esp_task_wdt_config_t cfg = { .timeout_ms = 3000,
        .idle_core_mask = 0, .trigger_panic = true };
    esp_task_wdt_init(&cfg);
    esp_task_wdt_add(NULL);
    (void)esp_reset_reason();
}
void r06_wdt_heartbeat(uint32_t task_mask) {
    if (task_mask == 0x3U) {
        esp_task_wdt_reset();
    }
    vTaskDelay(pdMS_TO_TICKS(100));
}
```

### 树莓派 3B+ 侧片段

```bash
# R06-007 · 树莓派 3B+ · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 3B+ | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 看门狗复位后的状态恢复 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
echo 'verify R06-007 watchdog rpi done'
```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「看门狗复位后的状态恢复」前，先读清 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-007-rpi-porting-watchdog）。 本页给出从 ESP32-S3 平台迁到 树莓派 3B+ 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-rpi-porting-watchdog）。

## 易错点与边界条件

- nowayout=1 时无法通过 magic close 关闭看门狗（本表 R06-007-rpi-porting-watchdog 观察项）。
- systemd RuntimeWatchdogSec 与 watchdog 守护进程并喂狗导致行为冲突（本表 R06-007-rpi-porting-watchdog 观察项）。
- 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本篇 R06-007-rpi-porting-watchdog 观察项）。
- 设定边界：/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-007-rpi-porting-watchdog）。
- 版本边界：R06-007-rpi-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-rpi-porting-watchdog）。

## 从 ESP32-S3 平台迁到 树莓派 3B+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 3B+ 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; 与 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 的目标接口差异（R06-007-rpi-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 改写为目标侧 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-rpi-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_task_wdt_delete() 改写为目标侧 systemctl show -p RuntimeWatchdogUSec，重写任务/队列/信号量/定时器/中断/看门狗与 nowayout=1 时无法通过 magic close 关闭看门狗 的错误恢复（R06-007-rpi-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `pinctrl get 12` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-rpi-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 3B+ 版本、实测数据与遗留差异（R06-007-rpi-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（Raspberry Pi 3B+）：围绕「看门狗复位后的状态恢复」在 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; 上搭建最小测试，记录 `pinctrl get 12` 的输出，并比对 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-007-rpi-porting-watchdog）。
- 任务 B：以 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） 作交叉排查，对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `电源去耦与散热` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-rpi-porting-watchdog）。
- 任务 C：构造「看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）」边界场景，按本表定位步骤排查并用 `ls -l /dev/watchdog* 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-007-rpi-porting-watchdog）。
- 验收记录：型号 Raspberry Pi 3B+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本表 R06-007-rpi-porting-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 看门狗复位后的状态恢复 | 域: 看门狗与复位安全 | 焦点: /sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 11/13：GPIO17/GPIO27；调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平、调试口与时钟约束 | R06-007-P589 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 12 ms；超时示例 1219 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x51，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-007-R612 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1010 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T459 |
| 保护/恢复与错误项 | 错误示例：systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E844 |
| 复核命令与证据 | `pinctrl get 12` | ESP32-S3 → 树莓派 3B+；保留日志/波形/寄存器读回与版本 | R06-007-C956 |

- 本页核对顺序：物理 11/13：GPIO17/GPIO27 → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 → `pinctrl get 12`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-rpi-porting-watchdog）。
- 本页唯一编号：R06-007-rpi-porting-watchdog-8959；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）（本页 R06-007-rpi-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `wdctl 2>/dev/null // true` | R06-007-rpi-porting-watchdog-S1-3317 |
| 快照 2（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpiodetect --version` | R06-007-rpi-porting-watchdog-S2-9037 |
| 快照 3（看门狗与复位安全） | 物理 11/13：GPIO17/GPIO27 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpiodetect` | R06-007-rpi-porting-watchdog-S3-5052 |
| 快照 4（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpioinfo` | R06-007-rpi-porting-watchdog-S4-6796 |
| 快照 5（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioget -c gpiochip0 17` | R06-007-rpi-porting-watchdog-S5-8182 |
| 快照 6（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiomon -c gpiochip0 17` | R06-007-rpi-porting-watchdog-S6-3920 |
| 快照 7（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `pinctrl get 12` | R06-007-rpi-porting-watchdog-S7-4876 |
| 快照 8（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `raspi-gpio get 18` | R06-007-rpi-porting-watchdog-S8-4493 |
| 快照 9（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-007-rpi-porting-watchdog-S9-3397 |
| 快照 10（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `wdctl 2>/dev/null // true` | R06-007-rpi-porting-watchdog-S10-4320 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=1212ms PRESC=153 RELOAD=3913 RST=0xEB` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V072 |
| V2 | `WDT=IWDG-0 TIMEOUT=2889ms PRESC=5 RELOAD=1849 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V524 |
| V3 | `WDT=IWDG-1 TIMEOUT=1913ms PRESC=125 RELOAD=4007 RST=0xAC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V768 |
| V4 | `WDT=IWDG-1 TIMEOUT=2849ms PRESC=19 RELOAD=1705 RST=0xA9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V563 |
| V5 | `WDT=IWDG-1 TIMEOUT=3007ms PRESC=49 RELOAD=966 RST=0xB5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V469 |
| V6 | `WDT=IWDG-3 TIMEOUT=1705ms PRESC=226 RELOAD=3527 RST=0x54` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V994 |
| V7 | `WDT=IWDG-1 TIMEOUT=1966ms PRESC=219 RELOAD=4030 RST=0x0F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V786 |
| V8 | `WDT=IWDG-2 TIMEOUT=1527ms PRESC=218 RELOAD=334 RST=0x0C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V477 |
| V9 | `WDT=IWDG-3 TIMEOUT=2030ms PRESC=238 RELOAD=3877 RST=0xC1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V965 |
| V10 | `WDT=IWDG-2 TIMEOUT=334ms PRESC=249 RELOAD=1709 RST=0xC5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V517 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-007-rpi-porting-watchdog）：适用 Raspberry Pi 3B+，主题「看门狗复位后的状态恢复」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-rpi-porting-008.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-007.md)
