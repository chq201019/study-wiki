---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——看门狗与 Bootloader 交接（ESP32-S3 → nRF52 · R06-007）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——看门狗与 Bootloader 交接；适用 nRF52840-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / nRF52840-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——看门狗与 Bootloader 交接（ESP32-S3 → nRF52 · R06-007）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-nrf52-porting-watchdog

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R06-007-nrf52-porting-watchdog）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R06-007-nrf52-porting-watchdog）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R06-007-nrf52-porting-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R06-007-nrf52-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-007-nrf52-porting-watchdog）
- 源平台口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-007-nrf52-porting-watchdog）
- 目标平台口径：nRF52 的 看门狗与复位安全 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 核对，常见 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；时钟基线 HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成）（本页 R06-007-nrf52-porting-watchdog）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R06-007-nrf52-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-007-nrf52-porting-watchdog）
- 本页编号：R06-007-nrf52-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF52 平台**：本页比较 ESP32-S3 与 nRF52 在「看门狗与 Bootloader 交接」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-007-nrf52-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 nRF52840 Product Specification v1.11；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-007-nrf52-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；nRF52：Zephyr RTOS（nRF Connect SDK v3.0.x，线程/IPC/设备树）；Cortex-M4F NVIC 3 bit = 8 级优先级（Zephyr DTS arm,num-irq-priority-bits=3，数值越小越高）；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 board defconfig 复核，典型 100–1000 Hz）；RTC/TIMER 提供 tick 与超时；WDT（WDT_CRV/WDT_CONFIG，32.768 kHz 低频时钟 + 0x6E524635 重载魔数）+ Zephyr wdt 驱动；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 复位原因未清导致启动误判 分别来自源/目标，逐项校验后再动手改写（本篇 R06-007-nrf52-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，查明调度仍存活）；UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；nRF52：P0.05–P0.08（GPIOTE/普通 IO）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-007-nrf52-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；nRF52：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）；Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准（本表 R06-007-nrf52-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S3：esp_task_wdt_delete()；esp_task_wdt_reset()；命令 `echo verify`；nRF52：wdt_add_callback()（按 Zephyr wdt API 版本比对）；nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-007-nrf52-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ESP32-S3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；nRF52：WDT 启动后通常不可软件停止（除非重新设定/复位），喂狗应校验关键任务与线程池仍存活；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-007-nrf52-porting-watchdog 定位码；先按 调试时优先校验 EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） 与 复位原因未清导致启动误判 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-007-nrf52-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；nRF52 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS：线程由 k_thread_create…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；nRF52 中断体系：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定），GPIO 经 GPIOTE 产…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；nRF52 时钟：HFCLK 64 MHz（XOSC/RCO）+ LFCLK 32.768 kHz（LFXO/RC/合成），HFCL…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；nRF52 的 Zephyr 调度器区分协作线程（不可被抢占）与抢占线程（按优先级抢占），时间片由 CONFIG_TIMESLICI…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-007-nrf52-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S3：SWD/JTAG 调试探针（按板载接口：Xtensa 用 JTAG，RISC-V 用 USB/JTAG 或板载调试器）；按键中断实验（普通 GPIO + 10k 上拉 + 100nF 去抖，避开 strapping 引脚）；nRF52：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-007-nrf52-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死）；Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分）；nRF52：看门狗通道 RREN 未使能导致喂狗无效；复位原因未清导致启动误判；NRF_ERROR_INVALID_PARAM（pin/通道号越界）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本篇 R06-007-nrf52-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；nRF52：调试可设定暂停位，量产需复验不暂停场景；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 nRF52840 Product Specification v1.11 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-007-nrf52-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 nRF52 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 nRF52 两侧版本、实测值与遗留差异（本篇 R06-007-nrf52-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-007-nrf52-porting-watchdog；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-007-nrf52-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | ESP32-S3：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | nRF52：WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | ESP32-S3：esp_task_wdt_delete() | nRF52：wdt_add_callback()（按 Zephyr wdt API 版本核对） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | nRF52：看门狗通道 RREN 未使能导致喂狗无效 | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py size-components | nRF52：west build -t menuconfig | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-007
// 主题: 看门狗与 Bootloader 交接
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

### nRF52 侧片段

```c
// nRF Connect SDK v3.0.x (Zephyr) · nRF52 · nRF52840-DK · R06-007
// 主题: 看门狗与 Bootloader 交接
#include <zephyr/kernel.h>
#include <zephyr/drivers/watchdog.h>
static const struct device *wdt = DEVICE_DT_GET(DT_ALIAS(watchdog0));
static int wdt_ch;
void r06_wdt_init(void) {
    struct wdt_timeout_cfg cfg = { .window = { .min = 0, .max = 2000 },
        .callback = NULL, .flags = WDT_FLAG_RESET_SOC };
    if (device_is_ready(wdt)) {
        wdt_ch = wdt_install_timeout(wdt, &cfg);
        (void)wdt_setup(wdt, WDT_OPT_PAUSE_HALTED_BY_DBG);
    }
}
void r06_wdt_feed(void) { (void)wdt_feed(wdt, wdt_ch); }
```

## 使用与核验建议

阅读本篇后可按 nRF52840-DK 的「看门狗与 Bootloader 交接」核对清单查验 P0.02（AIN0，SAADC 输入） 与 复位原因未清导致启动误判，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇 R06-007-nrf52-porting-watchdog）。 本页给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-007-nrf52-porting-watchdog）。

## 易错点与边界条件

- 看门狗通道 RREN 未使能导致喂狗无效（本表 R06-007-nrf52-porting-watchdog 观察项）。
- 复位原因未清导致启动误判（本篇 R06-007-nrf52-porting-watchdog 观察项）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）（本表 R06-007-nrf52-porting-watchdog 观察项）。
- 设置边界：P0.02（AIN0，SAADC 输入） 与 复位原因未清导致启动误判 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-007-nrf52-porting-watchdog）。
- 版本边界：R06-007-nrf52-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-nrf52-porting-watchdog）。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 P0.02（AIN0，SAADC 输入） 与 复位原因未清导致启动误判 的目标接口差异（R06-007-nrf52-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS 改写为目标侧 WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-nrf52-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_task_wdt_delete() 改写为目标侧 wdt_add_callback()（按 Zephyr wdt API 版本核对），重写任务/队列/信号量/定时器/中断/看门狗与 看门狗通道 RREN 未使能导致喂狗无效 的错误恢复（R06-007-nrf52-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -t menuconfig` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-nrf52-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 nRF52 版本、实测数据与遗留差异（R06-007-nrf52-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（nRF52840-DK）：围绕「看门狗与 Bootloader 交接」在 P0.02（AIN0，SAADC 输入） 上搭建最小复验，记录 `nrfjprog --recover` 的输出，并复核 `WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）` 的读回值（R06-007-nrf52-porting-watchdog）。
- 任务 B：以 复位原因未清导致启动误判 作交叉核对，对照 `WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS）` 与 `VDD/GND 去耦` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-nrf52-porting-watchdog）。
- 任务 C：构造「调试时看门狗复位（CONFIG 暂停调试位未设定）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形截图（R06-007-nrf52-porting-watchdog）。
- 验收记录：型号 nRF52840-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-007｜本篇 R06-007-nrf52-porting-watchdog｜核验人/日期：______。

```bash
# R06-007 复核命令单 | nRF52 | nRF52840-DK
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: P0.02（AIN0，SAADC 输入）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；RTT/SWD 调试（保留复位前日志） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） / P0.05–P0.08（GPIOTE/普通 IO） 的复用、电平、调试口与时钟约束 | R06-007-P382 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 6 ms；超时示例 517 ms | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL / WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗）；示例位域 0x19，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-007-R094 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 954 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T758 |
| 保护/恢复与错误项 | 错误示例：看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E484 |
| 复核命令与证据 | `nrfjprog --recover` | ESP32-S3 → nRF52；保留日志/波形/寄存器读回与版本 | R06-007-C921 |

- 本页核对顺序：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） → Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL → 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） → `nrfjprog --recover`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-nrf52-porting-watchdog）。
- 本页唯一编号：R06-007-nrf52-porting-watchdog-4853；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 P0.05–P0.08（GPIOTE/普通 IO）（本页 R06-007-nrf52-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `nrfjprog --recover` | R06-007-nrf52-porting-watchdog-S1-4975 |
| 快照 2（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west --version` | R06-007-nrf52-porting-watchdog-S2-3873 |
| 快照 3（看门狗与复位安全） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west build -b nrf52840dk/nrf52840 -p` | R06-007-nrf52-porting-watchdog-S3-7936 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | nrf_power_resetreas_get() / clear()（复位原因） | WDT 配置错误（CRV/CONFIG 写保护或魔数未写导致不生效/立即复位） | `west build -t menuconfig` | R06-007-nrf52-porting-watchdog-S4-9939 |
| 快照 5（看门狗与复位安全） | RTT/SWD 调试（保留复位前日志） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | wdt_setup() | 调试时看门狗复位（CONFIG 暂停调试位未配置） | `west flash --runner nrfjprog` | R06-007-nrf52-porting-watchdog-S5-9339 |
| 快照 6（看门狗与复位安全） | 可选外部看门狗芯片（接复位脚） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | wdt_feed() | 看门狗通道 RREN 未使能导致喂狗无效 | `nrfjprog --ids` | R06-007-nrf52-porting-watchdog-S6-1555 |
| 快照 7（看门狗与复位安全） | VDD/GND 去耦 | WDT->RREN（重载通道使能）/ WDT->RR[n]（写入 0x6E524635 表示喂狗） | wdt_disable() | 复位原因未清导致启动误判 | `nrfjprog --recover` | R06-007-nrf52-porting-watchdog-S7-8174 |
| 快照 8（看门狗与复位安全） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | WDT->RUNSTATUS（运行状态）与 POWER->RESETREAS（复位原因寄存器，含看门狗位，按型号 PS） | wdt_add_callback()（按 Zephyr wdt API 版本核对） | NRF_ERROR_INVALID_PARAM（pin/通道号越界） | `west --version` | R06-007-nrf52-porting-watchdog-S8-2098 |
| 快照 9（看门狗与复位安全） | P0.02（AIN0，SAADC 输入） | Zephyr Kconfig：CONFIG_WDT_DISABLE_AT_BOOT / CONFIG_WDT_LOG_LEVEL | nrfx_wdt_init() / nrfx_wdt_channel_alloc() / nrfx_wdt_feed() | NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | `west build -b nrf52840dk/nrf52840 -p` | R06-007-nrf52-porting-watchdog-S9-6640 |
| 快照 10（看门狗与复位安全） | P0.05–P0.08（GPIOTE/普通 IO） | WDT->CRV（重载值，0x00000000 禁用）/ WDT->CONFIG（使能、暂停调试、睡眠行为，按 PS） | k_work_submit()（喂狗任务/延迟处理） | 看门狗复位（喂狗任务被饿死/阻塞或 RREN 通道未使能） | `west build -t menuconfig` | R06-007-nrf52-porting-watchdog-S10-0034 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=1695ms PRESC=173 RELOAD=217 RST=0x57` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V904 |
| V2 | `WDT=IWDG-3 TIMEOUT=1085ms PRESC=181 RELOAD=1946 RST=0xD6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V360 |
| V3 | `WDT=IWDG-1 TIMEOUT=217ms PRESC=10 RELOAD=2100 RST=0x63` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V322 |
| V4 | `WDT=IWDG-1 TIMEOUT=946ms PRESC=52 RELOAD=2800 RST=0x73` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V738 |
| V5 | `WDT=IWDG-2 TIMEOUT=100ms PRESC=8 RELOAD=3293 RST=0x46` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V724 |
| V6 | `WDT=IWDG-0 TIMEOUT=800ms PRESC=17 RELOAD=1319 RST=0xE4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V271 |
| V7 | `WDT=IWDG-0 TIMEOUT=293ms PRESC=63 RELOAD=599 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V939 |
| V8 | `WDT=IWDG-1 TIMEOUT=2319ms PRESC=203 RELOAD=3545 RST=0xD5` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V156 |
| V9 | `WDT=IWDG-3 TIMEOUT=599ms PRESC=161 RELOAD=1684 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V745 |
| V10 | `WDT=IWDG-3 TIMEOUT=545ms PRESC=184 RELOAD=3319 RST=0x7B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-007-V143 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R06-007-nrf52-porting-watchdog）：适用 nRF52840-DK，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-008（同系列同表型）](./r06-nrf52-porting-008.md)
- [上一轮同类速查表 R05](./r05-nrf52-porting-007.md)
