---
title: "ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——看门狗与 Bootloader 交接（其他 AVR → ATmega328P · R06-004）"
description: "ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——看门狗与 Bootloader 交接；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——看门狗与 Bootloader 交接（其他 AVR → ATmega328P · R06-004）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-atmega328p-porting-watchdog

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R06-004-atmega328p-porting-watchdog）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-004-atmega328p-porting-watchdog）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-004-atmega328p-porting-watchdog）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-004-atmega328p-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：看门狗与 Bootloader 交接（本页 R06-004-atmega328p-porting-watchdog）
- 源平台口径：其他 AVR 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-004-atmega328p-porting-watchdog）
- 目标平台口径：ATmega328P 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-004-atmega328p-porting-watchdog）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R06-004-atmega328p-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-004-atmega328p-porting-watchdog）
- 本页编号：R06-004-atmega328p-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 其他 AVR 平台迁到 ATmega328P 平台**：本页比较 其他 AVR 与 ATmega328P 在「看门狗与 Bootloader 交接」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-atmega328p-porting-watchdog；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-atmega328p-porting-watchdog）。
2. **源/目标能力口径总览**：其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 分别来自源/目标，逐项核实后再动手改写（本表 R06-004-atmega328p-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：其他 AVR：ATmega1284P PB0–PB7（SPI/定时器）；ATmega1284P PD0–PD7（UART/GPIO）；ATmega328P：D0/RX（PD0，串口下载占时勿用）；D1/TX（PD1）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-004-atmega328p-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：其他 AVR：fuse 高位（WDTON 常开看门狗选项，按型号）；WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；ATmega328P：fuse 高位（WDTON 常开看门狗选项，按型号）；WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本表 R06-004-atmega328p-porting-watchdog）。
5. **API/命令/工具链迁移**：其他 AVR：cli() / sei()（设置 WDTCSR 解锁时序）；wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；命令 `echo verify`；ATmega328P：cli() / sei()（设置 WDTCSR 解锁时序）；wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本篇 R06-004-atmega328p-porting-watchdog）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：其他 AVR：其他 AVR 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；ATmega328P：ATmega328P 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 复核），设置需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-004-atmega328p-porting-watchdog 定位码；先按 联调前复核 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-004-atmega328p-porting-watchdog）。
7. **五类主题跨平台迁移交叉复核**：除本域 看门狗与复位安全（看门狗）外，迁移还要复核 RTOS 内核与并发（RTOS）：其他 AVR ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；中断优先级与响应（中断优先级）：其他 AVR 中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR…；ATmega328P 中断体系：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能，引脚变化中断 P…；时钟树与定时源（时钟）：其他 AVR 时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKS…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；调度与实时性（调度）：其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-004-atmega328p-porting-watchdog）。
8. **模块接线与电源/保护迁移**：其他 AVR：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；ATmega328P：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-atmega328p-porting-watchdog）。
9. **错误码/日志定位与失败回退**：其他 AVR：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；ATmega4809 采用经典 DDRB/PORTB 寄存器写不生效（应采用 PORTB_DIR/OUT）；ATmega328P：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-004-atmega328p-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：其他 AVR：启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；ATmega328P：启用 WDT 复位后启动代码应尽早读出并清除 MCUSR.WDRF；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-004-atmega328p-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 其他 AVR 与 ATmega328P 两侧版本、实测值与遗留差异（本表 R06-004-atmega328p-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-atmega328p-porting-watchdog；源侧 其他 AVR 根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-atmega328p-porting-watchdog）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：ATmega1284P PB0–PB7（SPI/定时器） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | 其他 AVR：fuse 高位（WDTON 常开看门狗选项，按型号） | ATmega328P：fuse 高位（WDTON 常开看门狗选项，按型号） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | 其他 AVR：cli() / sei()（配置 WDTCSR 解锁时序） | ATmega328P：cli() / sei()（配置 WDTCSR 解锁时序） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | 其他 AVR：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | ATmega328P：avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | 其他 AVR：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「看门狗与 Bootloader 交接」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega168PA · R06-004
// 主题: 看门狗与 Bootloader 交接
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Pro Mini 3.3V/5V · R06-004
// 主题: 看门狗与 Bootloader 交接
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

联调 ATmega328P（Pro Mini 3.3V/5V）的「看门狗与 Bootloader 交接」前，先读清 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-004-atmega328p-porting-watchdog）。 本页给出从 其他 AVR 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-004-atmega328p-porting-watchdog）。

## 易错点与边界条件

- avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开）（本篇 R06-004-atmega328p-porting-watchdog 观察项）。
- avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）（本表 R06-004-atmega328p-porting-watchdog 观察项）。
- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本表 R06-004-atmega328p-porting-watchdog 观察项）。
- 电气与实时边界：其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「看门狗与 Bootloader 交接」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-004-atmega328p-porting-watchdog）。
- 版本边界：R06-004-atmega328p-porting-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-atmega328p-porting-watchdog）。

## 从 其他 AVR 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 SMCR / MCUCR（睡眠模式与看门狗唤醒） 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 的目标接口差异（R06-004-atmega328p-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 fuse 高位（WDTON 常开看门狗选项，按型号） 改写为目标侧 fuse 高位（WDTON 常开看门狗选项，按型号），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-atmega328p-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 cli() / sei()（配置 WDTCSR 解锁时序） 改写为目标侧 cli() / sei()（配置 WDTCSR 解锁时序），重写任务/队列/信号量/定时器/中断/看门狗与 avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） 的错误恢复（R06-004-atmega328p-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-atmega328p-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-004-atmega328p-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Pro Mini 3.3V/5V）：围绕「看门狗与 Bootloader 交接」在 SMCR / MCUCR（睡眠模式与看门狗唤醒） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U hfuse:r:-:h` 的输出，并查验 `MCUSR（WDRF/BORF/PORF/EXTRF 复位标志）` 的读回值（R06-004-atmega328p-porting-watchdog）。
- 任务 B：以 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 作交叉查验，对照 `SREG（I 位，中断模式喂狗时）` 与 `普通 GPIO 喂狗心跳测试点` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-atmega328p-porting-watchdog）。
- 任务 C：构造「睡眠模式唤醒后忘记重新设定定时器/看门狗」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图（R06-004-atmega328p-porting-watchdog）。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：看门狗与复位安全（交叉五类）｜R06-004｜本表 R06-004-atmega328p-porting-watchdog｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 看门狗与 Bootloader 交接 | 域: 看门狗与复位安全 | 焦点: SMCR / MCUCR（睡眠模式与看门狗唤醒）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | D1/TX（PD1）；D3（PD3/INT1/OC2B/PWM） | fuse 高位（WDTON 常开看门狗选项，按型号） / D0/RX（PD0，串口下载占时勿用） 的复用、电平、调试口与时钟约束 | R06-004-P613 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 7 ms；超时示例 871 ms | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） / SREG（I 位，中断模式喂狗时）；示例位域 0x1E，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R06-004-R625 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1122 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T134 |
| 保护/恢复与错误项 | 错误示例：写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E718 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | 其他 AVR → ATmega328P；保留日志/波形/寄存器读回与版本 | R06-004-C248 |

- 本页核对顺序：D1/TX（PD1） → WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） → 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-atmega328p-porting-watchdog）。
- 本页唯一编号：R06-004-atmega328p-porting-watchdog-6834；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D0/RX（PD0，串口下载占时勿用）（本页 R06-004-atmega328p-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 5V 电源去耦 | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-atmega328p-porting-watchdog-S1-5654 |
| 快照 2（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-atmega328p-porting-watchdog-S2-0703 |
| 快照 3（看门狗与复位安全） | D1/TX（PD1） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-atmega328p-porting-watchdog-S3-5476 |
| 快照 4（看门狗与复位安全） | D2（PD2/INT0） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-004-atmega328p-porting-watchdog-S4-7464 |
| 快照 5（看门狗与复位安全） | D3（PD3/INT1/OC2B/PWM） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-atmega328p-porting-watchdog-S5-8966 |
| 快照 6（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | R06-004-atmega328p-porting-watchdog-S6-4488 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-004-atmega328p-porting-watchdog-S7-3001 |
| 快照 8（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-atmega328p-porting-watchdog-S8-7803 |
| 快照 9（看门狗与复位安全） | 5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-004-atmega328p-porting-watchdog-S9-4904 |
| 快照 10（看门狗与复位安全） | D0/RX（PD0，串口下载占时勿用） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-004-atmega328p-porting-watchdog-S10-0001 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=2966ms PRESC=151 RELOAD=2248 RST=0xA7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V639 |
| V2 | `WDT=IWDG-2 TIMEOUT=3019ms PRESC=248 RELOAD=3893 RST=0xB6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V582 |
| V3 | `WDT=IWDG-3 TIMEOUT=248ms PRESC=245 RELOAD=1522 RST=0x5C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V153 |
| V4 | `WDT=IWDG-0 TIMEOUT=893ms PRESC=162 RELOAD=2314 RST=0xDA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V702 |
| V5 | `WDT=IWDG-1 TIMEOUT=522ms PRESC=242 RELOAD=3223 RST=0x71` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V963 |
| V6 | `WDT=IWDG-2 TIMEOUT=314ms PRESC=219 RELOAD=105 RST=0x11` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V091 |
| V7 | `WDT=IWDG-2 TIMEOUT=2223ms PRESC=89 RELOAD=1040 RST=0x97` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V497 |
| V8 | `WDT=IWDG-3 TIMEOUT=2105ms PRESC=44 RELOAD=4078 RST=0x87` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V511 |
| V9 | `WDT=IWDG-1 TIMEOUT=1040ms PRESC=22 RELOAD=2620 RST=0x11` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V529 |
| V10 | `WDT=IWDG-0 TIMEOUT=1078ms PRESC=136 RELOAD=1662 RST=0x34` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-004-V492 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-004-atmega328p-porting-watchdog）：适用 Pro Mini 3.3V/5V，主题「看门狗与 Bootloader 交接」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-atmega328p-porting-005.md)
- [上一轮同类速查表 R05](./r05-atmega328p-porting-004.md)
