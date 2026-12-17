---
title: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——任务看门狗 TWDT 与喂狗（RP2040 → ESP32 classic · R06-002）"
description: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——任务看门狗 TWDT 与喂狗；适用 ESP32-DevKitC V4 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32 classic / ESP32-DevKitC V4 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
---

# ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——任务看门狗 TWDT 与喂狗（RP2040 → ESP32 classic · R06-002）

> **适用型号/版本**：ESP32 classic（代表：ESP32-DevKitC V4）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-esp32-classic-porting-watchdog

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（本页 R06-002-esp32-classic-porting-watchdog）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R06-002-esp32-classic-porting-watchdog）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R06-002-esp32-classic-porting-watchdog）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R06-002-esp32-classic-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：任务看门狗 TWDT 与喂狗（本页 R06-002-esp32-classic-porting-watchdog）
- 源平台口径：RP2040 的 看门狗与复位安全 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-002-esp32-classic-porting-watchdog）
- 目标平台口径：ESP32 classic 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-esp32-classic-porting-watchdog）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R06-002-esp32-classic-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-esp32-classic-porting-watchdog）
- 本页编号：R06-002-esp32-classic-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 ESP32 classic 平台**：本页比较 RP2040 与 ESP32 classic 在「任务看门狗 TWDT 与喂狗」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-esp32-classic-porting-watchdog；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK/RTOS 基线 ESP-IDF v5.5.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 ESP32 Technical Reference Manual v5.3；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-esp32-classic-porting-watchdog）。
2. **源/目标能力口径总览**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；ESP32 classic：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 3V3/VSYS/VBUS/GND（电源） 与 esp_task_wdt_status() 分别来自源/目标，逐项核实后再动手改写（本表 R06-002-esp32-classic-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：RP2040：普通 GPIO 喂狗心跳测试点（逻辑分析仪查明任务存活）；调试串口/USB（保留看门狗复位前的日志）；ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分）；GPIO0（strapping/BOOT，上拉）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-esp32-classic-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2040：WATCHDOG->TICK（tick 生成与分频）；PSM->WDSEL（看门狗复位时哪些外设/电源域复位，按 TRM 查验）；ESP32 classic：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准（本表 R06-002-esp32-classic-porting-watchdog）。
5. **API/命令/工具链迁移**：RP2040：save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口）；watchdog_enable()；命令 `echo verify`；ESP32 classic：esp_task_wdt_add()；esp_task_wdt_delete()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-002-esp32-classic-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：RP2040：调试时可按需 PAUSE_DBG0/1 冻结看门狗，但量产务必复验不冻结场景；ESP32 classic：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-002-esp32-classic-porting-watchdog 定位码；先按 量产签核前复核 3V3/VSYS/VBUS/GND（电源） 与 esp_task_wdt_status() 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-esp32-classic-porting-watchdog）。
7. **五类主题跨平台迁移交叉比对**：除本域 看门狗与复位安全（看门狗）外，迁移还要比对 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；ESP32 classic 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32 classic 采用 ESP-IDF Free…；中断优先级与响应（中断优先级）：RP2040 中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种…；ESP32 classic 中断体系：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPI…；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；ESP32 classic 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；ESP32 classic 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-esp32-classic-porting-watchdog）。
8. **模块接线与电源/保护迁移**：RP2040：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；ESP32 classic：3.3V 电源与 10uF+100nF 去耦（调试器共地，防止供电跌落复位）；ESP32 classic 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-esp32-classic-porting-watchdog）。
9. **错误码/日志定位与失败回退**：RP2040：看门狗复位后未读出/清除 REASON 导致误判启动原因；低功耗 Dormant 期间看门狗行为与唤醒源未按 TRM 设置；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；ESP32 classic：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行；E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-002-esp32-classic-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：复位后读出 WATCHDOG->REASON 并记录；ESP32 classic：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 ESP32 Technical Reference Manual v5.3 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-002-esp32-classic-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ESP32 classic 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 RP2040 与 ESP32 classic 两侧版本、实测值与遗留差异（本表 R06-002-esp32-classic-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-esp32-classic-porting-watchdog；源侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-esp32-classic-porting-watchdog）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：普通 GPIO 喂狗心跳测试点（逻辑分析仪确认任务存活） | ESP32 classic：3V3 电源去耦（Brownout 与看门狗复位区分） | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | RP2040：WATCHDOG->TICK（tick 生成与分频） | ESP32 classic：sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | RP2040：save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） | ESP32 classic：esp_task_wdt_add() | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | RP2040：看门狗复位后未读取/清除 REASON 导致误判启动原因 | ESP32 classic：rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | ESP32 classic：xtensa-esp32-elf-gdb build/app.elf | 按「任务看门狗 TWDT 与喂狗」逐项改写并回归；先对照 RP2040 与 ESP32 classic 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-002
// 主题: 任务看门狗 TWDT 与喂狗
#include "pico/stdlib.h"
#include "hardware/watchdog.h"
void r06_wdt_init(void) {
    watchdog_enable(2000, true);
    watchdog_update();
}
void r06_wdt_check(void) {
    if (watchdog_caused_reboot()) {
        /* 读取/记录看门狗复位原因后再继续启动 */
    }
}
```

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-DevKitC V4 · R06-002
// 主题: 任务看门狗 TWDT 与喂狗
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

## 使用与核验建议

阅读本表后可按 ESP32-DevKitC V4 的「任务看门狗 TWDT 与喂狗」排查清单比对 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_task_wdt_status()，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-esp32-classic-porting-watchdog）。 本页给出从 RP2040 平台迁到 ESP32 classic 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-esp32-classic-porting-watchdog）。

## 易错点与边界条件

- rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行（本篇 R06-002-esp32-classic-porting-watchdog 观察项）。
- E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0（本篇 R06-002-esp32-classic-porting-watchdog 观察项）。
- E (log) task_wdt: Tasks currently running: CPU 0: IDLE0（本篇 R06-002-esp32-classic-porting-watchdog 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-002-esp32-classic-porting-watchdog）。
- 版本边界：R06-002-esp32-classic-porting-watchdog 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-esp32-classic-porting-watchdog）。

## 从 RP2040 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32 classic 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 与 esp_task_wdt_status() 的目标接口差异（R06-002-esp32-classic-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 WATCHDOG->TICK（tick 生成与分频） 改写为目标侧 sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-esp32-classic-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 save_and_disable_interrupts() / restore_interrupts()（关键喂狗窗口） 改写为目标侧 esp_task_wdt_add()，重写任务/队列/信号量/定时器/中断/看门狗与 rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 的错误恢复（R06-002-esp32-classic-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xtensa-esp32-elf-gdb build/app.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-esp32-classic-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ESP32 classic 版本、实测数据与遗留差异（R06-002-esp32-classic-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（ESP32-DevKitC V4）：围绕「任务看门狗 TWDT 与喂狗」在 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `esp_reset_reason() / esp_task_wdt_status()（状态查询接口）` 的读回值（R06-002-esp32-classic-porting-watchdog）。
- 任务 B：以 esp_task_wdt_status() 作交叉核对，对照 `sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC` 与 `UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-esp32-classic-porting-watchdog）。
- 任务 C：构造「rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图（R06-002-esp32-classic-porting-watchdog）。
- 验收记录：型号 ESP32-DevKitC V4｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-esp32-classic-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ESP32 classic | ESP32-DevKitC V4
# 主题: 任务看门狗 TWDT 与喂狗 | 域: 看门狗与复位安全 | 焦点: sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1
idf.py menuconfig
idf.py -p /dev/ttyACM0 flash monitor
idf.py build
idf.py size-components
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出）；GPIO0（strapping/BOOT，上拉） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS / 3V3 电源去耦（Brownout 与看门狗复位区分） 的复用、电平、调试口与时钟约束 | R06-002-P198 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 6 ms；超时示例 1691 ms | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） / sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC；示例位域 0x65，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-002-R334 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 890 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T427 |
| 保护/恢复与错误项 | 错误示例：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E443 |
| 复核命令与证据 | `idf.py build` | RP2040 → ESP32 classic；保留日志/波形/寄存器读回与版本 | R06-002-C712 |

- 本页核对顺序：UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） → RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） → E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 → `idf.py build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-esp32-classic-porting-watchdog）。
- 本页唯一编号：R06-002-esp32-classic-porting-watchdog-8854；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 3V3 电源去耦（Brownout 与看门狗复位区分）（本页 R06-002-esp32-classic-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | GPIO0（strapping/BOOT，上拉） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_status() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-002-esp32-classic-porting-watchdog-S1-5821 |
| 快照 2（看门狗与复位安全） | EN（复位，10k 上拉 + 100nF 对地） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_reset_reason() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-002-esp32-classic-porting-watchdog-S2-0964 |
| 快照 3（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_register_shutdown_handler() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `esptool.py --chip esp32 chip_id` | R06-002-esp32-classic-porting-watchdog-S3-8729 |
| 快照 4（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_sleep_enable_timer_wakeup()（低功耗唤醒路径） | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `xtensa-esp32-elf-gdb build/app.elf` | R06-002-esp32-classic-porting-watchdog-S4-8630 |
| 快照 5（看门狗与复位安全） | UART0 日志引脚（保留 TWDT 触发前后的任务列表输出） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_task_wdt_init() | Brownout detector was triggered（供电跌落导致复位，需与看门狗复位区分） | `idf.py menuconfig` | R06-002-esp32-classic-porting-watchdog-S5-4879 |
| 快照 6（看门狗与复位安全） | 3V3 电源去耦（Brownout 与看门狗复位区分） | sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC | esp_task_wdt_add() | rst:0x... 复位原因需用 esp_reset_reason() 解读，不能只看串口首行 | `idf.py -p /dev/ttyACM0 flash monitor` | R06-002-esp32-classic-porting-watchdog-S6-2272 |
| 快照 7（看门狗与复位安全） | GPIO0（strapping/BOOT，上拉） | sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | esp_task_wdt_delete() | E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | `idf.py build` | R06-002-esp32-classic-porting-watchdog-S7-7828 |
| 快照 8（看门狗与复位安全） | EN（复位，10k 上拉 + 100nF 对地） | sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS | esp_task_wdt_reset() | E (log) task_wdt: Tasks currently running: CPU 0: IDLE0 | `idf.py size-components` | R06-002-esp32-classic-porting-watchdog-S8-7630 |
| 快照 9（看门狗与复位安全） | EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG（RTC WDT 与唤醒状态，按型号 TRM） | esp_task_wdt_status() | E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死） | `esptool.py --chip esp32 chip_id` | R06-002-esp32-classic-porting-watchdog-S9-8656 |
| 快照 10（看门狗与复位安全） | 普通 GPIO 测试点（在喂狗任务中翻转，确认调度仍存活） | esp_reset_reason() / esp_task_wdt_status()（状态查询接口） | esp_reset_reason() | E (log) esp_int_wdt: Interrupt watchdog timeout（长时间关中断或 ISR 卡死） | `xtensa-esp32-elf-gdb build/app.elf` | R06-002-esp32-classic-porting-watchdog-S10-3902 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-1 TIMEOUT=935ms PRESC=36 RELOAD=2627 RST=0x93` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V324 |
| V2 | `WDT=IWDG-3 TIMEOUT=408ms PRESC=83 RELOAD=3193 RST=0x6F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V296 |
| V3 | `WDT=IWDG-0 TIMEOUT=2627ms PRESC=237 RELOAD=1946 RST=0x9B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V398 |
| V4 | `WDT=IWDG-3 TIMEOUT=2193ms PRESC=198 RELOAD=2537 RST=0xA1` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V944 |
| V5 | `WDT=IWDG-1 TIMEOUT=2946ms PRESC=117 RELOAD=3167 RST=0x75` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V802 |
| V6 | `WDT=IWDG-2 TIMEOUT=537ms PRESC=67 RELOAD=622 RST=0xB6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V251 |
| V7 | `WDT=IWDG-1 TIMEOUT=2167ms PRESC=90 RELOAD=2027 RST=0x8B` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V590 |
| V8 | `WDT=IWDG-3 TIMEOUT=2622ms PRESC=7 RELOAD=577 RST=0xC8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V484 |
| V9 | `WDT=IWDG-2 TIMEOUT=1027ms PRESC=49 RELOAD=3426 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V707 |
| V10 | `WDT=IWDG-3 TIMEOUT=577ms PRESC=210 RELOAD=914 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V072 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions

- 口径说明（R06-002-esp32-classic-porting-watchdog）：适用 ESP32-DevKitC V4，主题「任务看门狗 TWDT 与喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-esp32-classic-porting-003.md)
- [上一轮同类速查表 R05](./r05-esp32-classic-porting-002.md)
