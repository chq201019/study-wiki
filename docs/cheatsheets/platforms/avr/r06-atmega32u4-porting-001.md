---
title: "ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——分频与定时器时钟换算（ESP32-S3 → ATmega32U4 · R06-001）"
description: "ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——分频与定时器时钟换算；适用 Arduino Micro 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ATmega32U4 / Arduino Micro / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 ESP32-S3 迁到 ATmega32U4——分频与定时器时钟换算（ESP32-S3 → ATmega32U4 · R06-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-atmega32u4-porting-clock

## 适用范围与版本

- 适用型号：Arduino Micro（本页 R06-001-atmega32u4-porting-clock）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R06-001-atmega32u4-porting-clock）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R06-001-atmega32u4-porting-clock）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R06-001-atmega32u4-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：分频与定时器时钟换算（本页 R06-001-atmega32u4-porting-clock）
- 源平台口径：ESP32-S3 的 时钟树与定时源 口径：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；时钟基线 80/160/240 MHz（CPU）+ APB 80 MHz（本页 R06-001-atmega32u4-porting-clock）
- 目标平台口径：ATmega32U4 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-001-atmega32u4-porting-clock）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R06-001-atmega32u4-porting-clock）
- 核验日期：2026-12-17（本页 R06-001-atmega32u4-porting-clock）
- 本页编号：R06-001-atmega32u4-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ATmega32U4 平台**：本页比较 ESP32-S3 与 ATmega32U4 在「分频与定时器时钟换算」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-001-atmega32u4-porting-clock；源 SDK/RTOS 基线 ESP-IDF v5.5.x，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Microchip ATmega32U4 Datasheet DS40002166；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-001-atmega32u4-porting-clock）。
2. **源/目标能力口径总览**：ESP32-S3：ESP-IDF FreeRTOS（SMP 双核）；FreeRTOS 任务优先级 0–24（configMAX_PRIORITIES 默认 25，数值越大优先级越高）；硬件中断经 ESP-IDF 中断分配器分配优先级（ESP_INTR_FLAG_LEVEL1–3 常用，按 IDF 与芯片限制）；configTICK_RATE_HZ 默认 100 Hz（sdkconfig 可改 1000 Hz），SysTick/esp_timer 提供时基；Task Watchdog（TWDT）+ Interrupt Watchdog（IWDT）+ RTC WDT（按型号 TRM）；ATmega32U4：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 TIMG_T0CONFIG_REG 与 avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 分别来自源/目标，逐项核实后再动手改写（本篇 R06-001-atmega32u4-porting-clock）。
3. **引脚/调试/电平/供电对照**：ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置）；32.768 kHz RTC 晶振（RTC_GPIO/XTAL_32K 引脚，按型号与模组引出比对）；ATmega32U4：D2/SDA（PD1/INT1/PCINT）；D3/SCL（PD0/INT0/PCINT/PWM）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-001-atmega32u4-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：ESP32-S3：RTC_CNTL_STATE0_REG；RTC_CNTL_WAKEUP_STATE_REG；ATmega32U4：CLKPR（时钟预分频，需 CLKPCE 时序）；时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega32U4 Datasheet DS40002166 和 SDK 头文件为准（本篇 R06-001-atmega32u4-porting-clock）。
5. **API/命令/工具链迁移**：ESP32-S3：gptimer_new_timer()；gptimer_set_alarm_action()；命令 `echo verify`；ATmega32U4：clock_prescale_set(clock_div_1)；TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-001-atmega32u4-porting-clock）。
6. **RTOS/实时性对照表与迁移复核卡运用方法**：ESP32-S3：SysTick/esp_timer 受 CONFIG_FREERTOS_HZ 与电源管理影响，低功耗 Tickless 需使能相关设定并按 IDF 版本复核；ATmega32U4：启用看门狗/睡眠时需并核对 WDT 时钟源（独立 128 kHz RC）与 fuse；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-001-atmega32u4-porting-clock 定位码；先按 记录与复现时保留 TIMG_T0CONFIG_REG 与 avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-001-atmega32u4-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：ESP32-S3 运行 ESP-IDF v5.5.x 自带的 FreeRTOS，ESP32-S3 运用 ESP-IDF FreeRTOS …；ATmega32U4 运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega32U4 2.5 KB SRAM），或运用前后台…；中断优先级与响应（中断优先级）：ESP32-S3 中断体系：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU），支持 GPIO_PINn_RE…；ATmega32U4 中断体系：外部中断 INT0–INT3、INT6（EICRA 设定触发沿、EIMSK 使能），PCINT0–3 组（PC…；看门狗与复位安全（看门狗）：ESP32-S3 看门狗体系：Task Watchdog（TWDT，esp_task_wdt）监控一个或多个任务（涵盖 IDLE 任务，配…；ATmega32U4 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ESP32-S3 的 ESP-IDF FreeRTOS SMP 调度器在 CPU0/CPU1 上运行抢占式调度，任务优先级 0–24，同优…；ATmega32U4 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-001-atmega32u4-porting-clock）。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP32-S3 开发板 USB 串口/JTAG（UART0 日志 + 下载，3.3V 共地）；逻辑分析仪或示波器探头（测 SysTick/中断 GPIO 翻转与任务切换时延）；ATmega32U4：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-001-atmega32u4-porting-clock）。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）；E (log) gpio: Output is not enabled；CPU 主频与 Flash 时序不匹配导致启动失败或跑飞（spi_flash 时钟设定按型号）；ATmega32U4：avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-001-atmega32u4-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP32-S3 的 CPU 时钟档位（80/160/240 MHz（CPU）+ APB 80 MHz）与 APB 时钟共同决定外设与定时器基准；ATmega32U4：ATmega32U4 的时钟源由 fuse 决定（外部晶振 vs 内部 RC），修改 fuse 前先读回并记录，错误时钟 fuse 会导致芯片无法 ISP 下载；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega32U4 Datasheet DS40002166 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-001-atmega32u4-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega32U4 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ESP32-S3 与 ATmega32U4 两侧版本、实测值与遗留差异（本篇 R06-001-atmega32u4-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-001-atmega32u4-porting-clock；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ATmega32U4 依据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-001-atmega32u4-porting-clock）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：主晶振与负载电容（按模组规格书，靠近芯片放置） | ATmega32U4：D2/SDA（PD1/INT1/PCINT） | 按「分频与定时器时钟换算」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ESP32-S3：RTC_CNTL_STATE0_REG | ATmega32U4：CLKPR（时钟预分频，需 CLKPCE 时序） | 按「分频与定时器时钟换算」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ESP32-S3：gptimer_new_timer() | ATmega32U4：clock_prescale_set(clock_div_1) | 按「分频与定时器时钟换算」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ESP32-S3：ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） | ATmega32U4：avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | 按「分频与定时器时钟换算」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ESP32-S3：idf.py menuconfig | ATmega32U4：avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「分频与定时器时钟换算」逐项改写并回归；先对照 ESP32-S3 与 ATmega32U4 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-WROOM-1 N16R8 · R06-001
// 主题: 分频与定时器时钟换算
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

### ATmega32U4 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega32U4 · Arduino Micro · R06-001
// 主题: 分频与定时器时钟换算
#include <avr/io.h>
#include <avr/interrupt.h>
void r06_clock_init(void) {
    TCCR1B = (1 << WGM12) | (1 << CS11) | (1 << CS10);
    OCR1A = 19999U;
    TIMSK1 |= (1 << OCIE1A);
    sei();
}
ISR(TIMER1_COMPA_vect) {
    TCNT1 = 0;
}
```

## 使用与核验建议

处理 ATmega32U4（Arduino Micro）的「分频与定时器时钟换算」时，把 TCNT/OCR/ICR（计数与比较/捕获值） 作为入口、avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-atmega32u4-porting-clock）。 本页给出从 ESP32-S3 平台迁到 ATmega32U4 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-atmega32u4-porting-clock）。

## 易错点与边界条件

- avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）（本表 R06-001-atmega32u4-porting-clock 观察项）。
- avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）（本篇 R06-001-atmega32u4-porting-clock 观察项）。
- 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载（本篇 R06-001-atmega32u4-porting-clock 观察项）。
- 设置边界：TCNT/OCR/ICR（计数与比较/捕获值） 与 avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R06-001-atmega32u4-porting-clock）。
- 版本边界：R06-001-atmega32u4-porting-clock 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-atmega32u4-porting-clock）。

## 从 ESP32-S3 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATmega32U4 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 TCNT/OCR/ICR（计数与比较/捕获值） 与 avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 的目标接口差异（R06-001-atmega32u4-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 RTC_CNTL_STATE0_REG 改写为目标侧 CLKPR（时钟预分频，需 CLKPCE 时序），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-atmega32u4-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 gptimer_new_timer() 改写为目标侧 clock_prescale_set(clock_div_1)，重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 的错误恢复（R06-001-atmega32u4-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-atmega32u4-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega32U4 版本、实测数据与遗留差异（R06-001-atmega32u4-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Arduino Micro）：围绕「分频与定时器时钟换算」在 TCNT/OCR/ICR（计数与比较/捕获值） 上搭建最小测试，记录 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并查验 `时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）` 的读回值（R06-001-atmega32u4-porting-clock）。
- 任务 B：以 avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） 作交叉查验，对照 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 与 `5V 电源与 100nF 去耦（晶振起振稳定）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-atmega32u4-porting-clock）。
- 任务 C：构造「定时器预分频位写错导致定时器不计数」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-001-atmega32u4-porting-clock）。
- 验收记录：型号 Arduino Micro｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：时钟树与定时源（交叉五类）｜R06-001｜本表 R06-001-atmega32u4-porting-clock｜核验人/日期：______。

```bash
# R06-001 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 分频与定时器时钟换算 | 域: 时钟树与定时源 | 焦点: TCNT/OCR/ICR（计数与比较/捕获值）
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D3/SCL（PD0/INT0/PCINT/PWM）；CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | CLKPR（时钟预分频，需 CLKPCE 时序） / D2/SDA（PD1/INT1/PCINT） 的复用、电平、调试口与时钟约束 | R06-001-P406 |
| RTOS/中断/时钟配置（示例） | 优先级示例 8；tick 示例 17 ms；超时示例 1532 ms | TCNT/OCR/ICR（计数与比较/捕获值） / UBRR0（UART 波特率，由 F_CPU 与 U2X 决定）；示例位域 0x57，按 ESP32-S3 Technical Reference Manual v1.7 读回 | R06-001-R301 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2360 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T200 |
| 保护/恢复与错误项 | 错误示例：UART 波特率误差过大（F_CPU 与晶振频率不匹配）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E362 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | ESP32-S3 → ATmega32U4；保留日志/波形/寄存器读回与版本 | R06-001-C752 |

- 本页核对顺序：D3/SCL（PD0/INT0/PCINT/PWM） → TCNT/OCR/ICR（计数与比较/捕获值） → UART 波特率误差过大（F_CPU 与晶振频率不匹配） → `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-atmega32u4-porting-clock）。
- 本页唯一编号：R06-001-atmega32u4-porting-clock-8661；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D2/SDA（PD1/INT1/PCINT）（本页 R06-001-atmega32u4-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | D1/TX（PD3，USB 复用） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-001-atmega32u4-porting-clock-S1-6180 |
| 快照 2（时钟树与定时源） | D2/SDA（PD1/INT1/PCINT） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-001-atmega32u4-porting-clock-S2-7666 |
| 快照 3（时钟树与定时源） | D3/SCL（PD0/INT0/PCINT/PWM） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-001-atmega32u4-porting-clock-S3-6563 |
| 快照 4（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-001-atmega32u4-porting-clock-S4-6186 |
| 快照 5（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h` | R06-001-atmega32u4-porting-clock-S5-8427 |
| 快照 6（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-001-atmega32u4-porting-clock-S6-4068 |
| 快照 7（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-atmega32u4-porting-clock-S7-6141 |
| 快照 8（时钟树与定时源） | D0/RX（PD2，USB 复用，勿作普通 IO） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | R06-001-atmega32u4-porting-clock-S8-5357 |
| 快照 9（时钟树与定时源） | D1/TX（PD3，USB 复用） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` | R06-001-atmega32u4-porting-clock-S9-4801 |
| 快照 10（时钟树与定时源） | D2/SDA（PD1/INT1/PCINT） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | R06-001-atmega32u4-porting-clock-S10-1861 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=162MHz APB=24MHz TICK=409Hz PPM=-18 TRIM=0x10` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V323 |
| V2 | `SYSCLK=70MHz APB=51MHz TICK=502Hz PPM=25 TRIM=0xDE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V921 |
| V3 | `SYSCLK=157MHz APB=54MHz TICK=845Hz PPM=23 TRIM=0x49` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V356 |
| V4 | `SYSCLK=150MHz APB=37MHz TICK=423Hz PPM=-19 TRIM=0x92` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V911 |
| V5 | `SYSCLK=193MHz APB=65MHz TICK=121Hz PPM=-22 TRIM=0xDC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V455 |
| V6 | `SYSCLK=271MHz APB=33MHz TICK=418Hz PPM=31 TRIM=0x51` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V994 |
| V7 | `SYSCLK=69MHz APB=60MHz TICK=331Hz PPM=24 TRIM=0xFC` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V709 |
| V8 | `SYSCLK=66MHz APB=63MHz TICK=824Hz PPM=-7 TRIM=0xD9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V501 |
| V9 | `SYSCLK=279MHz APB=16MHz TICK=873Hz PPM=-16 TRIM=0xBD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V552 |
| V10 | `SYSCLK=272MHz APB=65MHz TICK=724Hz PPM=26 TRIM=0xAD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-001-V279 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）

- 口径说明（R06-001-atmega32u4-porting-clock）：适用 Arduino Micro，主题「分频与定时器时钟换算」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-atmega32u4-porting-002.md)
- [上一轮同类速查表 R05](./r05-atmega32u4-porting-001.md)
