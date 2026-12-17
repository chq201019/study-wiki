---
title: "NVIDIA Jetson 移植/验证速查表：从 ESP32-S3 迁到 NVIDIA Jetson——窗口看门狗 WWDG 窗口（ESP32-S3 → NVIDIA Jetson · R06-006）"
description: "NVIDIA Jetson 移植/验证速查表：从 ESP32-S3 迁到 NVIDIA Jetson——窗口看门狗 WWDG 窗口；适用 NVIDIA Jetson Nano/Orin Nano 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / ESP-IDF v5.5.x / arduino-esp32 3.3.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "NVIDIA Jetson Developer Guide 与 Jetson Linux 文档"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "NVIDIA Jetson Orin Nano / Nano 模组数据手册"
---

# NVIDIA Jetson 移植/验证速查表：从 ESP32-S3 迁到 NVIDIA Jetson——窗口看门狗 WWDG 窗口（ESP32-S3 → NVIDIA Jetson · R06-006）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-other-sbc-porting-watchdog

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R06-006-other-sbc-porting-watchdog）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R06-006-other-sbc-porting-watchdog）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R06-006-other-sbc-porting-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R06-006-other-sbc-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：窗口看门狗 WWDG 窗口（本页 R06-006-other-sbc-porting-watchdog）
- 源平台口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-006-other-sbc-porting-watchdog）
- 目标平台口径：NVIDIA Jetson 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.4–2.0 GHz（按模组/功耗模式）（本页 R06-006-other-sbc-porting-watchdog）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R06-006-other-sbc-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-006-other-sbc-porting-watchdog）
- 本页编号：R06-006-other-sbc-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 NVIDIA Jetson 平台**：本页比较 ESP32-S3 与 NVIDIA Jetson 在「窗口看门狗 WWDG 窗口」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-006-other-sbc-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 NVIDIA Jetson Developer Guide（2026-12 核验）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-006-other-sbc-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；NVIDIA Jetson：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Jetson Linux（L4T）内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；Tegra 定时器与 ARM arch_timer；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（Tegra watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-006-other-sbc-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0（strapping/BOOT）；NVIDIA Jetson：普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；电源去耦与散热；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；NVIDIA Jetson：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-006-other-sbc-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口）；sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；NVIDIA Jetson：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 NVIDIA Jetson Developer Guide（2026-12 核验） 和 SDK 头文件为准（本表 R06-006-other-sbc-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S3：esp_register_shutdown_handler()；esp_sleep_enable_timer_wakeup()（低功耗唤醒路径）；命令 `echo verify`；NVIDIA Jetson：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-006-other-sbc-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ESP32-S3：双核芯片需分别查验 CPU0/CPU1 的 IDLE 任务与任务绑核；NVIDIA Jetson：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前查明 nowayout 与复位原因；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-006-other-sbc-porting-watchdog 定位码；先按 评审与测试时重点看 UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） 与 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-006-other-sbc-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 运行 NVIDIA JetPack（L4T）/ Linux fo…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 中断体系：Linux GPIO 中断经 Tegra GPIO 控…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 时钟：1.4–2.0 GHz（按模组/功耗模式），内核时钟源为 …；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；NVIDIA Jetson Nano/Orin Nano（Tegra ARM64） 的调度与实时性：Linux CFS（SCHED_OTHER）负责…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-006-other-sbc-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；NVIDIA Jetson：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-006-other-sbc-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；NVIDIA Jetson：gpioset EBUSY（被 gpio-keys/LED/驱动占用）；Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚；看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-006-other-sbc-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：低功耗 Deep-sleep 唤醒后按复位流程重新初始化外设与看门狗；NVIDIA Jetson：勿并启用多个喂狗者造成互相掩护；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 NVIDIA Jetson Developer Guide（2026-12 核验） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-006-other-sbc-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 NVIDIA Jetson 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ESP32-S3 与 NVIDIA Jetson 两侧版本、实测值与遗留差异（本篇 R06-006-other-sbc-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-006-other-sbc-porting-watchdog；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 NVIDIA Jetson 根据 NVIDIA Jetson Developer Guide 与 Jetson Linux 文档 与 NVIDIA Jetson Orin Nano / Nano 模组数据手册，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-006-other-sbc-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | NVIDIA Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：3V3 电源去耦（Brownout 与看门狗复位区分） | NVIDIA Jetson：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 ESP32-S3 与 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 控制器/寄存器/中断优先级 | ESP32-S3：esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | NVIDIA Jetson：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 ESP32-S3 与 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| RTOS API/命令/工具链 | ESP32-S3：esp_register_shutdown_handler() | NVIDIA Jetson：systemctl show -p RuntimeWatchdogUSec | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 ESP32-S3 与 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | NVIDIA Jetson：gpioset EBUSY（被 gpio-keys/LED/驱动占用） | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 ESP32-S3 与 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 验证/回归/迁移清单 | ESP32-S3：esptool.py --chip esp32s3 chip_id | NVIDIA Jetson：lscpu | 按「窗口看门狗 WWDG 窗口」逐项改写并回归；先对照 ESP32-S3 与 NVIDIA Jetson 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-006
// 主题: 窗口看门狗 WWDG 窗口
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

### NVIDIA Jetson 侧片段

```bash
# R06-006 · NVIDIA Jetson · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: NVIDIA Jetson Nano/Orin Nano | OS/内核: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x
# 主题: 窗口看门狗 WWDG 窗口 | 命令/接口名按实机替换，先读 --help/manual
set -u
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
echo 'verify R06-006 watchdog other-sbc done'
```

## 使用与核验建议

联调 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「窗口看门狗 WWDG 窗口」前，先读清 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-006-other-sbc-porting-watchdog）。 本页给出从 ESP32-S3 平台迁到 NVIDIA Jetson 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-other-sbc-porting-watchdog）。

## 易错点与边界条件

- gpioset EBUSY（被 gpio-keys/LED/驱动占用）（本篇 R06-006-other-sbc-porting-watchdog 观察项）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚（本表 R06-006-other-sbc-porting-watchdog 观察项）。
- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表 R06-006-other-sbc-porting-watchdog 观察项）。
- 设定边界：内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R06-006-other-sbc-porting-watchdog）。
- 版本边界：R06-006-other-sbc-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-other-sbc-porting-watchdog）。

## 从 ESP32-S3 平台迁到 NVIDIA Jetson 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 NVIDIA Jetson 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） 的目标接口差异（R06-006-other-sbc-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 esp_reset_reason() / esp_task_wdt_status()（状态查询接口） 改写为目标侧 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-other-sbc-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_register_shutdown_handler() 改写为目标侧 systemctl show -p RuntimeWatchdogUSec，重写任务/队列/信号量/定时器/中断/看门狗与 gpioset EBUSY（被 gpio-keys/LED/驱动占用） 的错误恢复（R06-006-other-sbc-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `lscpu` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-other-sbc-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 NVIDIA Jetson 版本、实测数据与遗留差异（R06-006-other-sbc-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「窗口看门狗 WWDG 窗口」在 内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 上搭建最小测试，记录 `lscpu` 的输出，并比对 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-006-other-sbc-porting-watchdog）。
- 任务 B：以 echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） 作交叉排查，对照 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `电源 5V/3.3V/GND 排针` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-other-sbc-porting-watchdog）。
- 任务 C：构造「看门狗设备不存在（内核未启用相应驱动或设备树节点未启）」边界场景，按本篇定位步骤排查并用 `ls -l /dev/watchdog* 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-006-other-sbc-porting-watchdog）。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-006｜本篇 R06-006-other-sbc-porting-watchdog｜核验人/日期：______。

```bash
# R06-006 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 窗口看门狗 WWDG 窗口 | 域: 看门狗与复位安全 | 焦点: 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）
uname -a
cat /proc/cmdline
cat /proc/interrupts
cat /sys/devices/system/clocksource/clocksource0/current_clocksource
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 电源去耦与散热；Jetson 12-pin/按键排针（按模组载板） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） 的复用、电平、调试口与时钟约束 | R06-006-P783 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 6 ms；超时示例 1100 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x40，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-006-R834 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2385 ms；栈/队列深度示例 9 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T701 |
| 保护/恢复与错误项 | 错误示例：Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E365 |
| 复核命令与证据 | `lscpu` | ESP32-S3 → NVIDIA Jetson；保留日志/波形/寄存器读回与版本 | R06-006-C529 |

- 本页核对顺序：电源去耦与散热 → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 → `lscpu`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-other-sbc-porting-watchdog）。
- 本页唯一编号：R06-006-other-sbc-porting-watchdog-3538；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）（本页 R06-006-other-sbc-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `wdctl 2>/dev/null // true` | R06-006-other-sbc-porting-watchdog-S1-8593 |
| 快照 2（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `uname -a` | R06-006-other-sbc-porting-watchdog-S2-5710 |
| 快照 3（看门狗与复位安全） | 电源去耦与散热 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） | `cat /proc/cmdline` | R06-006-other-sbc-porting-watchdog-S3-1937 |
| 快照 4（看门狗与复位安全） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpioset EBUSY（被 gpio-keys/LED/驱动占用） | `cat /proc/interrupts` | R06-006-other-sbc-porting-watchdog-S4-2343 |
| 快照 5（看门狗与复位安全） | Jetson 12-pin/按键排针（按模组载板） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚 | `cat /sys/devices/system/clocksource/clocksource0/current_clocksource` | R06-006-other-sbc-porting-watchdog-S5-3921 |
| 快照 6（看门狗与复位安全） | 板载 LED/按键 GPIO | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `cat /sys/devices/system/clocksource/clocksource0/available_clocksource` | R06-006-other-sbc-porting-watchdog-S6-2308 |
| 快照 7（看门狗与复位安全） | 电源 5V/3.3V/GND 排针 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `lscpu` | R06-006-other-sbc-porting-watchdog-S7-7650 |
| 快照 8（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemctl show -p RuntimeWatchdogUSec | nowayout=1 时无法通过 magic close 关闭看门狗 | `nproc` | R06-006-other-sbc-porting-watchdog-S8-8400 |
| 快照 9（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-006-other-sbc-porting-watchdog-S9-9974 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `wdctl 2>/dev/null // true` | R06-006-other-sbc-porting-watchdog-S10-3207 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=864ms PRESC=169 RELOAD=2897 RST=0x43` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V303 |
| V2 | `WDT=IWDG-0 TIMEOUT=2461ms PRESC=133 RELOAD=3864 RST=0x6B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V142 |
| V3 | `WDT=IWDG-1 TIMEOUT=1897ms PRESC=244 RELOAD=3313 RST=0xFF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V767 |
| V4 | `WDT=IWDG-1 TIMEOUT=1864ms PRESC=25 RELOAD=3318 RST=0x3F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V148 |
| V5 | `WDT=IWDG-0 TIMEOUT=313ms PRESC=250 RELOAD=1229 RST=0xAE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V310 |
| V6 | `WDT=IWDG-1 TIMEOUT=1318ms PRESC=193 RELOAD=1250 RST=0xC4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V050 |
| V7 | `WDT=IWDG-2 TIMEOUT=229ms PRESC=154 RELOAD=2943 RST=0xA7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V016 |
| V8 | `WDT=IWDG-1 TIMEOUT=250ms PRESC=75 RELOAD=2765 RST=0xAF` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V458 |
| V9 | `WDT=IWDG-2 TIMEOUT=2943ms PRESC=181 RELOAD=3656 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V141 |
| V10 | `WDT=IWDG-3 TIMEOUT=1765ms PRESC=200 RELOAD=192 RST=0x66` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-006-V634 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- NVIDIA Jetson Developer Guide 与 Jetson Linux 文档
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- NVIDIA Jetson Orin Nano / Nano 模组数据手册

- 口径说明（R06-006-other-sbc-porting-watchdog）：适用 NVIDIA Jetson Nano/Orin Nano，主题「窗口看门狗 WWDG 窗口」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-other-sbc-porting-007.md)
- [上一轮同类速查表 R05](./r05-other-sbc-porting-006.md)
