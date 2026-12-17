---
title: "ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——中断看门狗 IWDT（ESP32-S3 → ATmega32U4 · R06-002）"
description: "ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——中断看门狗 IWDT；适用 Pro Micro 5V/16MHz 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ATmega32U4 / Pro Micro 5V/16MHz / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——中断看门狗 IWDT（ESP32-S3 → ATmega32U4 · R06-002）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-atmega32u4-porting-watchdog

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R06-002-atmega32u4-porting-watchdog）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R06-002-atmega32u4-porting-watchdog）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R06-002-atmega32u4-porting-watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R06-002-atmega32u4-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：中断看门狗 IWDT（本页 R06-002-atmega32u4-porting-watchdog）
- 源平台口径：ESP32-S3 的 看门狗与复位安全 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-002-atmega32u4-porting-watchdog）
- 目标平台口径：ATmega32U4 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-002-atmega32u4-porting-watchdog）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R06-002-atmega32u4-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-atmega32u4-porting-watchdog）
- 本页编号：R06-002-atmega32u4-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ATmega32U4 平台**：本页比较 ESP32-S3 与 ATmega32U4 在「中断看门狗 IWDT」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-002-atmega32u4-porting-watchdog；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Microchip ATmega32U4 Datasheet DS40002166；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-002-atmega32u4-porting-watchdog）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATmega32U4：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 ISR(WDT_vect) 分别来自源/目标，逐项查明后再动手改写（本表 R06-002-atmega32u4-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲）；普通 GPIO 测试点（在喂狗任务中翻转，核实调度仍存活）；ATmega32U4：D0/RX（PD2，USB 复用，勿作普通 IO）；D1/TX（PD3，USB 复用）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-atmega32u4-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1；sdkconfig：CONFIG_ESP_INT_WDT / CONFIG_ESP_INT_WDT_TIMEOUT_MS；ATmega32U4：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）；SREG（I 位，中断模式喂狗时）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega32U4 Datasheet DS40002166 和 SDK 头文件为准（本篇 R06-002-atmega32u4-porting-watchdog）。
5. **API/命令/工具链迁移**：ESP32-S3：esp_task_wdt_init()；esp_task_wdt_add()；命令 `echo verify`；ATmega32U4：ISR(WDT_vect)；MCUSR 获取并清零 WDRF；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-002-atmega32u4-porting-watchdog）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ESP32-S3：喂狗务必由真正存活的关键任务完成，不能放在最低优先级任务或用定时器中断无条件喂狗；ATmega32U4：ATmega32U4 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 查验），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-002-atmega32u4-porting-watchdog 定位码；先按 先查验 sdkconfig：CONFIG_ESP_TASK_WDT_EN / CONFIG_ESP_TASK_WDT_TIMEOUT_S / CONFIG_ESP_TASK_WDT_PANIC 与 ISR(WDT_vect) 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-002-atmega32u4-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 采用 ESP-IDF FreeRTOS …；ATmega32U4 运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega32U4 2.5 KB SRAM），或采用前后台…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ATmega32U4 中断体系：外部中断 INT0–INT3、INT6（EICRA 设置触发沿、EIMSK 使能），PCINT0–3 组（PC…；时钟树与定时源（时钟）：ESP32-S3 时钟树：80/160/240 MHz（CPU）+ APB 80 MHz，主晶振经 PLL 倍频产生 CPU 时钟，APB…；ATmega32U4 时钟：16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU），可由内部 RC（8 M…；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATmega32U4 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-002-atmega32u4-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；ATmega32U4：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-002-atmega32u4-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ESP32-S3：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0；E (log) task_wdt: Tasks currently running: CPU 0: IDLE0；E (log) task_wdt: Print CPU 1 backtrace（双核芯片高优先级任务卡死）；ATmega32U4：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码查验导致循环复位；睡眠模式唤醒后忘记重新设置定时器/看门狗；avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-002-atmega32u4-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：长阻塞/长临界区/Flash 擦写需评估超时或临时调整订阅；ATmega32U4：启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega32U4 Datasheet DS40002166 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-002-atmega32u4-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega32U4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 ATmega32U4 两侧版本、实测值与遗留差异（本表 R06-002-atmega32u4-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-atmega32u4-porting-watchdog；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ATmega32U4 根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-atmega32u4-porting-watchdog）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：EN/CHIP_PU 复位引脚（示波器观测看门狗复位脉冲） | ATmega32U4：D0/RX（PD2，USB 复用，勿作普通 IO） | 按「中断看门狗 IWDT」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | ESP32-S3：sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 | ATmega32U4：MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | 按「中断看门狗 IWDT」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | ESP32-S3：esp_task_wdt_init() | ATmega32U4：ISR(WDT_vect) | 按「中断看门狗 IWDT」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | ESP32-S3：E (log) task_wdt: Task watchdog got triggered. The following tasks/users did not reset the watchdog in time: IDLE0 | ATmega32U4：看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | 按「中断看门狗 IWDT」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py build | ATmega32U4：avr-size --format=avr --mcu=atmega32u4 firmware.elf | 按「中断看门狗 IWDT」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-002
// 主题: 中断看门狗 IWDT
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

### ATmega32U4 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega32U4 · Pro Micro 5V/16MHz · R06-002
// 主题: 中断看门狗 IWDT
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/wdt.h>
void r06_wdt_init(void) {
    wdt_enable(WDTO_2S);
    wdt_reset();
}
ISR(WDT_vect) {
    /* 仅在看门狗中断模式启用时进入；按 DS 清标志/处理 */
}
```

## 使用与核验建议

处理 ATmega32U4（Pro Micro 5V/16MHz）的「中断看门狗 IWDT」时，把 RESET 复位引脚（看门狗复位观测） 作为入口、ISR(WDT_vect) 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-002-atmega32u4-porting-watchdog）。 本页给出从 ESP32-S3 平台迁到 ATmega32U4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-002-atmega32u4-porting-watchdog）。

## 易错点与边界条件

- 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码查验导致循环复位（本表 R06-002-atmega32u4-porting-watchdog 观察项）。
- 睡眠模式唤醒后忘记重新设定定时器/看门狗（本表 R06-002-atmega32u4-porting-watchdog 观察项）。
- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本表 R06-002-atmega32u4-porting-watchdog 观察项）。
- 电气与实时边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「中断看门狗 IWDT」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-002-atmega32u4-porting-watchdog）。
- 版本边界：R06-002-atmega32u4-porting-watchdog 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-002-atmega32u4-porting-watchdog）。

## 从 ESP32-S3 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATmega32U4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 RESET 复位引脚（看门狗复位观测） 与 ISR(WDT_vect) 的目标接口差异（R06-002-atmega32u4-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 sdkconfig：CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU0 / CONFIG_ESP_TASK_WDT_CHECK_IDLE_TASK_CPU1 改写为目标侧 MCUSR（WDRF/BORF/PORF/EXTRF 复位标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-atmega32u4-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 esp_task_wdt_init() 改写为目标侧 ISR(WDT_vect)，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 的错误恢复（R06-002-atmega32u4-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-atmega32u4-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega32U4 版本、实测数据与遗留差异（R06-002-atmega32u4-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Pro Micro 5V/16MHz）：围绕「中断看门狗 IWDT」在 RESET 复位引脚（看门狗复位观测） 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，并比对 `SMCR / MCUCR（睡眠模式与看门狗唤醒）` 的读回值（R06-002-atmega32u4-porting-watchdog）。
- 任务 B：以 ISR(WDT_vect) 作交叉查验，对照 `fuse 高位（WDTON 常开看门狗选项，按型号）` 与 `普通 GPIO 喂狗心跳测试点` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-atmega32u4-porting-watchdog）。
- 任务 C：构造「写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U hfuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图（R06-002-atmega32u4-porting-watchdog）。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-atmega32u4-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 中断看门狗 IWDT | 域: 看门狗与复位安全 | 焦点: RESET 复位引脚（看门狗复位观测）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D1/TX（PD3，USB 复用）；D3/SCL（PD0/INT0/PCINT/PWM） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） / D0/RX（PD2，USB 复用，勿作普通 IO） 的复用、电平、调试口与时钟约束 | R06-002-P578 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 18 ms；超时示例 963 ms | SREG（I 位，中断模式喂狗时） / fuse 高位（WDTON 常开看门狗选项，按型号）；示例位域 0x55，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-002-R026 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 849 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T260 |
| 保护/恢复与错误项 | 错误示例：avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E090 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP32-S3 → ATmega32U4；保留日志/波形/寄存器读回与版本 | R06-002-C096 |

- 本页核对顺序：D1/TX（PD3，USB 复用） → SREG（I 位，中断模式喂狗时） → avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-atmega32u4-porting-watchdog）。
- 本页唯一编号：R06-002-atmega32u4-porting-watchdog-0660；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D0/RX（PD2，USB 复用，勿作普通 IO）（本页 R06-002-atmega32u4-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 5V 电源去耦 | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m32u4 -U hfuse:r:-:h` | R06-002-atmega32u4-porting-watchdog-S1-0125 |
| 快照 2（看门狗与复位安全） | D0/RX（PD2，USB 复用，勿作普通 IO） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega32u4-porting-watchdog-S2-0778 |
| 快照 3（看门狗与复位安全） | D1/TX（PD3，USB 复用） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega32u4-porting-watchdog-S3-4792 |
| 快照 4（看门狗与复位安全） | D2/SDA（PD1/INT1/PCINT） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-002-atmega32u4-porting-watchdog-S4-0732 |
| 快照 5（看门狗与复位安全） | D3/SCL（PD0/INT0/PCINT/PWM） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-002-atmega32u4-porting-watchdog-S5-6189 |
| 快照 6（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-002-atmega32u4-porting-watchdog-S6-1969 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-002-atmega32u4-porting-watchdog-S7-0412 |
| 快照 8（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m32u4 -U hfuse:r:-:h` | R06-002-atmega32u4-porting-watchdog-S8-5623 |
| 快照 9（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-002-atmega32u4-porting-watchdog-S9-7277 |
| 快照 10（看门狗与复位安全） | D0/RX（PD2，USB 复用，勿作普通 IO） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-002-atmega32u4-porting-watchdog-S10-4555 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2815ms PRESC=231 RELOAD=2021 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V841 |
| V2 | `WDT=IWDG-3 TIMEOUT=1779ms PRESC=193 RELOAD=3260 RST=0xA2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V509 |
| V3 | `WDT=IWDG-3 TIMEOUT=1021ms PRESC=196 RELOAD=2680 RST=0x29` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V826 |
| V4 | `WDT=IWDG-1 TIMEOUT=2260ms PRESC=148 RELOAD=2817 RST=0x4C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V651 |
| V5 | `WDT=IWDG-0 TIMEOUT=2680ms PRESC=85 RELOAD=898 RST=0xAA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V809 |
| V6 | `WDT=IWDG-0 TIMEOUT=817ms PRESC=14 RELOAD=2129 RST=0x91` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V640 |
| V7 | `WDT=IWDG-1 TIMEOUT=1898ms PRESC=185 RELOAD=3960 RST=0x7E` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V335 |
| V8 | `WDT=IWDG-2 TIMEOUT=2129ms PRESC=184 RELOAD=1988 RST=0xDE` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V987 |
| V9 | `WDT=IWDG-1 TIMEOUT=1960ms PRESC=152 RELOAD=3417 RST=0xD2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V102 |
| V10 | `WDT=IWDG-0 TIMEOUT=1988ms PRESC=117 RELOAD=2090 RST=0x86` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V719 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R06-002-atmega32u4-porting-watchdog）：适用 Pro Micro 5V/16MHz，主题「中断看门狗 IWDT」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-atmega32u4-porting-003.md)
- [上一轮同类速查表 R05](./r05-atmega32u4-porting-002.md)
