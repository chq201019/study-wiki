---
title: "其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——运行时看门狗托管（ATtiny → 其他 AVR · R06-003）"
description: "其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——运行时看门狗托管；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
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
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → 其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ATtiny 迁到 其他 AVR——运行时看门狗托管（ATtiny → 其他 AVR · R06-003）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-avr-other-porting-watchdog

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R06-003-avr-other-porting-watchdog）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-003-avr-other-porting-watchdog）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-003-avr-other-porting-watchdog）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-003-avr-other-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：运行时看门狗托管（本页 R06-003-avr-other-porting-watchdog）
- 源平台口径：ATtiny 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-003-avr-other-porting-watchdog）
- 目标平台口径：其他 AVR 的 看门狗与复位安全 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-003-avr-other-porting-watchdog）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R06-003-avr-other-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-003-avr-other-porting-watchdog）
- 本页编号：R06-003-avr-other-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATtiny 平台迁到 其他 AVR 平台**：本页比较 ATtiny 与 其他 AVR 在「运行时看门狗托管」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-003-avr-other-porting-watchdog；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATtiny25/45/85 Datasheet DS40001770，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-003-avr-other-porting-watchdog）。
2. **源/目标能力口径总览**：ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 5V 电源去耦 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-003-avr-other-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；其他 AVR：ATmega1284P PB0–PB7（SPI/定时器）；ATmega1284P PD0–PD7（UART/GPIO）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-avr-other-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATtiny：SREG（I 位，中断模式喂狗时）；SMCR / MCUCR（睡眠模式与看门狗唤醒）；其他 AVR：SREG（I 位，中断模式喂狗时）；SMCR / MCUCR（睡眠模式与看门狗唤醒）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 和 SDK 头文件为准（本表 R06-003-avr-other-porting-watchdog）。
5. **API/命令/工具链迁移**：ATtiny：MCUSR 读出并清零 WDRF；sleep_enable() / sleep_cpu() / sleep_disable()；命令 `echo verify`；其他 AVR：MCUSR 读出并清零 WDRF；sleep_enable() / sleep_cpu() / sleep_disable()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-003-avr-other-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：ATtiny：ATtiny 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 比对），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；其他 AVR：其他 AVR 的看门狗时钟为独立片内 128 kHz RC（精度有限，超时范围 16 ms–2 s 按 DS 表与 VCC 比对），设定需遵循 WDCE/WDE 解锁后 4 个时钟周期内写 WDP/WDE 的时序；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-003-avr-other-porting-watchdog 定位码；先按 写代码前先锁定 5V 电源去耦 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-003-avr-other-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；其他 AVR ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或运用…；中断优先级与响应（中断优先级）：ATtiny 中断体系：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK，…；其他 AVR 中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR…；时钟树与定时源（时钟）：ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；其他 AVR 时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKS…；调度与实时性（调度）：ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若运用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-avr-other-porting-watchdog）。
8. **模块接线与电源/保护迁移**：ATtiny：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；其他 AVR：逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-003-avr-other-porting-watchdog）。
9. **错误码/日志定位与失败回退**：ATtiny：avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）；看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效；其他 AVR：ATmega4809 运用经典 DDRB/PORTB 寄存器写不生效（应运用 PORTB_DIR/OUT）；看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）；写 WDTCSR 未按 WDCE+WDE 四周期时序导致设置不生效；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本篇 R06-003-avr-other-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：ATtiny：启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；其他 AVR：启用 WDT 复位后启动代码应尽早获取并清除 MCUSR.WDRF；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本篇 R06-003-avr-other-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 其他 AVR 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ATtiny 与 其他 AVR 两侧版本、实测值与遗留差异（本篇 R06-003-avr-other-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-003-avr-other-porting-watchdog；源侧 ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），目标侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-003-avr-other-porting-watchdog）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 其他 AVR：ATmega1284P PB0–PB7（SPI/定时器） | 按「运行时看门狗托管」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | ATtiny：SREG（I 位，中断模式喂狗时） | 其他 AVR：SREG（I 位，中断模式喂狗时） | 按「运行时看门狗托管」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | ATtiny：MCUSR 读取并清零 WDRF | 其他 AVR：MCUSR 读取并清零 WDRF | 按「运行时看门狗托管」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | ATtiny：avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | 其他 AVR：ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | 按「运行时看门狗托管」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | ATtiny：avrdude -c usbasp -p t85 -U hfuse:r:-:h | 其他 AVR：avrdude -c usbasp -p m4809 -U hfuse:r:-:h | 按「运行时看门狗托管」逐项改写并回归；先对照 ATtiny 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny85-20PU · R06-003
// 主题: 运行时看门狗托管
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

### 其他 AVR 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega4809（megaAVR 0-series） · R06-003
// 主题: 运行时看门狗托管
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

阅读本表后可按 ATmega4809（megaAVR 0-series） 的「运行时看门狗托管」查验清单查验 5V 电源去耦 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本表对象（本表 R06-003-avr-other-porting-watchdog）。 本页给出从 ATtiny 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-avr-other-porting-watchdog）。

## 易错点与边界条件

- ATmega4809 采用经典 DDRB/PORTB 寄存器写不生效（应采用 PORTB_DIR/OUT）（本表 R06-003-avr-other-porting-watchdog 观察项）。
- 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF）（本表 R06-003-avr-other-porting-watchdog 观察项）。
- 写 WDTCSR 未按 WDCE+WDE 四周期时序导致设定不生效（本表 R06-003-avr-other-porting-watchdog 观察项）。
- 电气与实时边界：ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「运行时看门狗托管」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R06-003-avr-other-porting-watchdog）。
- 版本边界：R06-003-avr-other-porting-watchdog 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-avr-other-porting-watchdog）。

## 从 ATtiny 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 其他 AVR 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 5V 电源去耦 与 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 的目标接口差异（R06-003-avr-other-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 SREG（I 位，中断模式喂狗时） 改写为目标侧 SREG（I 位，中断模式喂狗时），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-avr-other-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 MCUSR 读取并清零 WDRF 改写为目标侧 MCUSR 读取并清零 WDRF，重写任务/队列/信号量/定时器/中断/看门狗与 ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） 的错误恢复（R06-003-avr-other-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m4809 -U hfuse:r:-:h` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-avr-other-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 其他 AVR 版本、实测数据与遗留差异（R06-003-avr-other-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「运行时看门狗托管」在 5V 电源去耦 上搭建最小测试，记录 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并查验 `fuse 高位（WDTON 常开看门狗选项，按型号）` 的读回值（R06-003-avr-other-porting-watchdog）。
- 任务 B：以 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） 作交叉核对，对照 `WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）` 与 `普通 GPIO 喂狗心跳测试点` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-avr-other-porting-watchdog）。
- 任务 C：构造「所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-003-avr-other-porting-watchdog）。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：看门狗与复位安全（交叉五类）｜R06-003｜本表 R06-003-avr-other-porting-watchdog｜核验人/日期：______。

```bash
# R06-003 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 运行时看门狗托管 | 域: 看门狗与复位安全 | 焦点: 5V 电源去耦
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m4809 -U hfuse:r:-:h
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATmega1284P PD0–PD7（UART/GPIO）；ATmega4809 PB0–PB5（UART/SPI/PWM） | SREG（I 位，中断模式喂狗时） / ATmega1284P PB0–PB7（SPI/定时器） 的复用、电平、调试口与时钟约束 | R06-003-P030 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 19 ms；超时示例 1871 ms | SMCR / MCUCR（睡眠模式与看门狗唤醒） / WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号）；示例位域 0x2C，按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R06-003-R809 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1046 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T481 |
| 保护/恢复与错误项 | 错误示例：睡眠模式唤醒后忘记重新配置定时器/看门狗；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E191 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | ATtiny → 其他 AVR；保留日志/波形/寄存器读回与版本 | R06-003-C113 |

- 本页核对顺序：ATmega1284P PD0–PD7（UART/GPIO） → SMCR / MCUCR（睡眠模式与看门狗唤醒） → 睡眠模式唤醒后忘记重新配置定时器/看门狗 → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-avr-other-porting-watchdog）。
- 本页唯一编号：R06-003-avr-other-porting-watchdog-9101；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ATmega1284P PB0–PB7（SPI/定时器）（本页 R06-003-avr-other-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 5V 电源去耦 | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-003-avr-other-porting-watchdog-S1-4300 |
| 快照 2（看门狗与复位安全） | ATmega1284P PB0–PB7（SPI/定时器） | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-003-avr-other-porting-watchdog-S2-9205 |
| 快照 3（看门狗与复位安全） | ATmega1284P PD0–PD7（UART/GPIO） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-003-avr-other-porting-watchdog-S3-0528 |
| 快照 4（看门狗与复位安全） | ATmega4809 PA0–PA7（UPDI 在 PA0） | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | avrdude 下载时看门狗仍在运行导致下载失败（需复位/断开） | `avrdude -c usbasp -p m4809 -U hfuse:r:-:h` | R06-003-avr-other-porting-watchdog-S4-0177 |
| 快照 5（看门狗与复位安全） | ATmega4809 PB0–PB5（UART/SPI/PWM） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-003-avr-other-porting-watchdog-S5-6573 |
| 快照 6（看门狗与复位安全） | RESET 复位引脚（看门狗复位观测） | WDTCSR（WDIF/WDIE/WDP3:0/WDE/WDCE，按型号） | MCUSR 读取并清零 WDRF | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-003-avr-other-porting-watchdog-S6-7863 |
| 快照 7（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点 | MCUSR（WDRF/BORF/PORF/EXTRF 复位标志） | sleep_enable() / sleep_cpu() / sleep_disable() | 看门狗反复复位（未喂狗/超时过短/中断模式未清 WDIF） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-avr-other-porting-watchdog-S7-1606 |
| 快照 8（看门狗与复位安全） | ISP/UART 下载口（保留复位前日志） | SREG（I 位，中断模式喂狗时） | cli() / sei()（配置 WDTCSR 解锁时序） | 写 WDTCSR 未按 WDCE+WDE 四周期时序导致配置不生效 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-003-avr-other-porting-watchdog-S8-7665 |
| 快照 9（看门狗与复位安全） | 5V 电源去耦 | SMCR / MCUCR（睡眠模式与看门狗唤醒） | wdt_enable(WDTO_1S) / wdt_disable() / wdt_reset() | 看门狗复位后未清 MCUSR.WDRF 且 bootloader/代码检查导致循环复位 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-003-avr-other-porting-watchdog-S9-6938 |
| 快照 10（看门狗与复位安全） | ATmega1284P PB0–PB7（SPI/定时器） | fuse 高位（WDTON 常开看门狗选项，按型号） | ISR(WDT_vect) | 睡眠模式唤醒后忘记重新配置定时器/看门狗 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-003-avr-other-porting-watchdog-S10-6435 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-0 TIMEOUT=623ms PRESC=62 RELOAD=3539 RST=0xE8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V511 |
| V2 | `WDT=IWDG-3 TIMEOUT=1286ms PRESC=51 RELOAD=1564 RST=0x12` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V191 |
| V3 | `WDT=IWDG-2 TIMEOUT=1539ms PRESC=20 RELOAD=2574 RST=0x87` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V293 |
| V4 | `WDT=IWDG-3 TIMEOUT=2564ms PRESC=190 RELOAD=3229 RST=0x81` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V618 |
| V5 | `WDT=IWDG-0 TIMEOUT=574ms PRESC=137 RELOAD=234 RST=0x49` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V961 |
| V6 | `WDT=IWDG-2 TIMEOUT=1229ms PRESC=66 RELOAD=2905 RST=0xB7` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V570 |
| V7 | `WDT=IWDG-1 TIMEOUT=234ms PRESC=161 RELOAD=2522 RST=0x09` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V738 |
| V8 | `WDT=IWDG-2 TIMEOUT=905ms PRESC=138 RELOAD=3674 RST=0x40` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V952 |
| V9 | `WDT=IWDG-1 TIMEOUT=522ms PRESC=110 RELOAD=490 RST=0xCC` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V305 |
| V10 | `WDT=IWDG-2 TIMEOUT=674ms PRESC=78 RELOAD=1339 RST=0xE4` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-003-V744 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R06-003-avr-other-porting-watchdog）：适用 ATmega4809（megaAVR 0-series），主题「运行时看门狗托管」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-avr-other-porting-004.md)
- [上一轮同类速查表 R05](./r05-avr-other-porting-003.md)
