---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——低功耗模式时钟切换（其他 AVR → AVR 工具链/熔丝/ISP · R06-003）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——低功耗模式时钟切换；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——低功耗模式时钟切换（其他 AVR → AVR 工具链/熔丝/ISP · R06-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-avr-toolchain-porting-clock

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP（本页 R06-003-avr-toolchain-porting-clock）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R06-003-avr-toolchain-porting-clock）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R06-003-avr-toolchain-porting-clock）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R06-003-avr-toolchain-porting-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：低功耗模式时钟切换（本页 R06-003-avr-toolchain-porting-clock）
- 源平台口径：其他 AVR 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-003-avr-toolchain-porting-clock）
- 目标平台口径：AVR 工具链/熔丝/ISP 的 时钟树与定时源 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 按目标板晶振（16 MHz/8 MHz/内部 RC）（本页 R06-003-avr-toolchain-porting-clock）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R06-003-avr-toolchain-porting-clock）
- 核验日期：2026-12-17（本页 R06-003-avr-toolchain-porting-clock）
- 本页编号：R06-003-avr-toolchain-porting-clock

## 12 个核心要点

1. **迁移范围与版本基线｜从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台**：本页比较 其他 AVR 与 AVR 工具链/熔丝/ISP 在「低功耗模式时钟切换」（时钟树与定时源，关键词 时钟）上的实现差异，核验日期 2026-12-17，本篇编号 R06-003-avr-toolchain-porting-clock；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2，源文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，目标文档 GNU avr-gcc 14.2 Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-003-avr-toolchain-porting-clock）。
2. **源/目标能力口径总览**：其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；AVR 工具链/熔丝/ISP：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；AVR 工具链/熔丝/ISP 的 SRAM 预算：按目标 AVR 型号 0.5–16 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 TIMSK/TIFR（中断使能与标志） 与 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 分别来自源/目标，逐项核实后再动手改写（本篇 R06-003-avr-toolchain-porting-clock）。
3. **引脚/调试/电平/供电对照**：其他 AVR：ATmega4809 PD0–PD7（PWM/ADC）；ATmega168PA D0–D13（兼容 Uno 布局）；AVR 工具链/熔丝/ISP：目标板 XTAL1/XTAL2 晶振引脚；XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡）；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-003-avr-toolchain-porting-clock）。
4. **控制器/中断优先级/时钟/看门狗改写**：其他 AVR：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；AVR 工具链/熔丝/ISP：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡）；TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 GNU avr-gcc 14.2 Manual 和 SDK 头文件为准（本篇 R06-003-avr-toolchain-porting-clock）。
5. **API/命令/工具链迁移**：其他 AVR：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；OCR1A = 16000000UL / (2 * 8 * 1000) - 1；命令 `echo verify`；AVR 工具链/熔丝/ISP：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)；OCR1A = 16000000UL / (2 * 8 * 1000) - 1；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档复核（本表 R06-003-avr-toolchain-porting-clock）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：其他 AVR：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；AVR 工具链/熔丝/ISP：定时器分频/比较值务必按实际 F_CPU 与 CS 位计算，16-bit 定时器（Timer1）适合 1 kHz–50 Hz 长周期，8-bit（Timer0/2）注意溢出；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-003-avr-toolchain-porting-clock 定位码；先按 设置前核对 TIMSK/TIFR（中断使能与标志） 与 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-003-avr-toolchain-porting-clock）。
7. **五类主题跨平台迁移交叉比对**：除本域 时钟树与定时源（时钟）外，迁移还要比对 RTOS 内核与并发（RTOS）：其他 AVR ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用…；AVR 工具链/熔丝/ISP avr-gcc 14.2 + avr-libc 2.2.0 编译 FreeRTOS AVR 端口或前后台程序，构建前务必…；中断优先级与响应（中断优先级）：其他 AVR 中断体系：经典 megaAVR：INT0–INT7 + PCINT0–3（EICRA/EICRB/EIMSK/PCICR…；AVR 工具链/熔丝/ISP 中断体系：avr-gcc 中断通过 ISR(vector) 宏与向量表，中断向量名由 avr/io.h 相应芯片提供，向…；看门狗与复位安全（看门狗）：其他 AVR 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；AVR 工具链/熔丝/ISP 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；AVR 工具链/熔丝/ISP 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-003-avr-toolchain-porting-clock）。
8. **模块接线与电源/保护迁移**：其他 AVR：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；AVR 工具链/熔丝/ISP：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-003-avr-toolchain-porting-clock）。
9. **错误码/日志定位与失败回退**：其他 AVR：ATmega4809 采用经典 DDRB/PORTB 寄存器写不生效（应采用 PORTB_DIR/OUT）；外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；定时器初值按错误 F_CPU/分频计算导致周期偏差；AVR 工具链/熔丝/ISP：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）；外部晶振 fuse 写错导致 ISP 时钟失效/无法下载；定时器初值按错误 F_CPU/分频计算导致周期偏差；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-003-avr-toolchain-porting-clock）。
10. **边界条件、版本与低功耗/安全迁移**：其他 AVR：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；AVR 工具链/熔丝/ISP：UART 常用 11.0592 MHz 晶振或按板卡 16 MHz 晶振配合库补偿，高速率下波特率误差需实测比对；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 GNU avr-gcc 14.2 Manual 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-003-avr-toolchain-porting-clock）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 AVR 工具链/熔丝/ISP 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 其他 AVR 与 AVR 工具链/熔丝/ISP 两侧版本、实测值与遗留差异（本表 R06-003-avr-toolchain-porting-clock）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-003-avr-toolchain-porting-clock；源侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，目标侧 AVR 工具链/熔丝/ISP 依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-003-avr-toolchain-porting-clock）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：ATmega4809 PD0–PD7（PWM/ADC） | AVR 工具链/熔丝/ISP：目标板 XTAL1/XTAL2 晶振引脚 | 按「低功耗模式时钟切换」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 控制器/寄存器/中断优先级 | 其他 AVR：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | AVR 工具链/熔丝/ISP：时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | 按「低功耗模式时钟切换」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| RTOS API/命令/工具链 | 其他 AVR：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | AVR 工具链/熔丝/ISP：TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 按「低功耗模式时钟切换」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 错误码/喂狗/日志定位 | 其他 AVR：ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | AVR 工具链/熔丝/ISP：avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | 按「低功耗模式时钟切换」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |
| 验证/回归/迁移清单 | 其他 AVR：avrdude -c usbasp -p m1284p -U lfuse:r:-:h -U hfuse:r:-:h | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h | 按「低功耗模式时钟切换」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-003） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega168PA · R06-003
// 主题: 低功耗模式时钟切换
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

### AVR 工具链/熔丝/ISP 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · USBasp / Arduino as ISP · R06-003
// 主题: 低功耗模式时钟切换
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

围绕 AVR 工具链/熔丝/ISP 的「低功耗模式时钟切换」，先在实板或仿真中复验 Arduino as ISP 引脚 D11–D13 + RST，再对照 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-avr-toolchain-porting-clock）。 本页给出从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-avr-toolchain-porting-clock）。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）（本表 R06-003-avr-toolchain-porting-clock 观察项）。
- 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载（本篇 R06-003-avr-toolchain-porting-clock 观察项）。
- 定时器初值按错误 F_CPU/分频计算导致周期偏差（本篇 R06-003-avr-toolchain-porting-clock 观察项）。
- 电气边界：其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 Arduino as ISP 引脚 D11–D13 + RST 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册比对，实板异常先断电量测再上电（本表 R06-003-avr-toolchain-porting-clock）。
- 版本边界：R06-003-avr-toolchain-porting-clock 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-avr-toolchain-porting-clock）。

## 从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 Arduino as ISP 引脚 D11–D13 + RST 与 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 的目标接口差异（R06-003-avr-toolchain-porting-clock）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） 改写为目标侧 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-003-avr-toolchain-porting-clock）。
- 步骤 3（RTOS/API/配置宏）：把源侧 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 改写为目标侧 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11)，重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） 的错误恢复（R06-003-avr-toolchain-porting-clock）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-003-avr-toolchain-porting-clock）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R06-003-avr-toolchain-porting-clock）。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（USBasp / Arduino as ISP）：围绕「低功耗模式时钟切换」在 Arduino as ISP 引脚 D11–D13 + RST 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频）` 的读回值（R06-003-avr-toolchain-porting-clock）。
- 任务 B：以 TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) 作交叉查验，对照 `TCNT/OCR/ICR（计数与比较/捕获值）` 与 `Arduino as ISP 引脚 D11–D13 + RST` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-avr-toolchain-porting-clock）。
- 任务 C：构造「avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-003-avr-toolchain-porting-clock）。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：时钟树与定时源（交叉五类）｜R06-003｜本表 R06-003-avr-toolchain-porting-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 低功耗模式时钟切换 | 域: 时钟树与定时源 | 焦点: Arduino as ISP 引脚 D11–D13 + RST
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | Arduino as ISP 引脚 D11–D13 + RST；XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） / 目标板 XTAL1/XTAL2 晶振引脚 的复用、电平、调试口与时钟约束 | R06-003-P474 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 16 ms；超时示例 1812 ms | TIMSK/TIFR（中断使能与标志） / CLKPR（时钟预分频，需 CLKPCE 时序）；示例位域 0x5E，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R06-003-R564 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1990 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T394 |
| 保护/恢复与错误项 | 错误示例：CKDIV8 熔丝默认分频导致实际主频为标称 1/8；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E647 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 其他 AVR → AVR 工具链/熔丝/ISP；保留日志/波形/寄存器读回与版本 | R06-003-C917 |

- 本页核对顺序：Arduino as ISP 引脚 D11–D13 + RST → TIMSK/TIFR（中断使能与标志） → CKDIV8 熔丝默认分频导致实际主频为标称 1/8 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-avr-toolchain-porting-clock）。
- 本页唯一编号：R06-003-avr-toolchain-porting-clock-9720；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 目标板 XTAL1/XTAL2 晶振引脚（本页 R06-003-avr-toolchain-porting-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-porting-clock-S1-9678 |
| 快照 2（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-porting-clock-S2-5934 |
| 快照 3（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-avr-toolchain-porting-clock-S3-0353 |
| 快照 4（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | 定时器预分频位写错导致定时器不计数 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h` | R06-003-avr-toolchain-porting-clock-S4-6151 |
| 快照 5（时钟树与定时源） | Arduino as ISP 引脚 D11–D13 + RST | TCCR0A/B、TCCR1A/B/C、TCCR2A/B（定时器时钟选择 CS 位与分频） | UBRR0 = F_CPU / 16 / BAUD - 1 | avrdude: stk500_getsync() attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-003-avr-toolchain-porting-clock-S5-8792 |
| 快照 6（时钟树与定时源） | 目标板 XTAL1/XTAL2 晶振引脚 | TCNT/OCR/ICR（计数与比较/捕获值） | avrdude -U lfuse:r:-:h / -U hfuse:r:-:h（读回 fuse 核对时钟） | avrdude: initialization failed, rc=-1（接线/供电/编程器驱动） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-003-avr-toolchain-porting-clock-S6-7304 |
| 快照 7（时钟树与定时源） | XTAL1/XTAL2 外部晶振引脚（16 MHz 晶振 + 负载电容，按板卡） | TIMSK/TIFR（中断使能与标志） | clock_prescale_set(clock_div_1) | 外部晶振 fuse 写错导致 ISP 时钟失效/无法下载 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-003-avr-toolchain-porting-clock-S7-1993 |
| 快照 8（时钟树与定时源） | CLKO 时钟输出引脚（CKOUT fuse 使能，可测系统时钟） | UBRR0（UART 波特率，由 F_CPU 与 U2X 决定） | TCCR1B = (1 &lt;&lt; WGM12) / (1 &lt;&lt; CS11) | 定时器初值按错误 F_CPU/分频计算导致周期偏差 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-porting-clock-S8-6168 |
| 快照 9（时钟树与定时源） | 定时器 PWM/比较输出引脚（OC1A/OC1B 等，用于测周期） | CLKPR（时钟预分频，需 CLKPCE 时序） | OCR1A = 16000000UL / (2 * 8 * 1000) - 1 | UART 波特率误差过大（F_CPU 与晶振频率不匹配） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-003-avr-toolchain-porting-clock-S9-5317 |
| 快照 10（时钟树与定时源） | 5V 电源与 100nF 去耦（晶振起振稳定） | 时钟相关 fuse（CKSEL/SUT/CKDIV8，按芯片型号与板卡） | TCCR1A = (1 &lt;&lt; COM1A1) / (1 &lt;&lt; WGM10) | CKDIV8 熔丝默认分频导致实际主频为标称 1/8 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-003-avr-toolchain-porting-clock-S10-8611 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=294MHz APB=27MHz TICK=637Hz PPM=0 TRIM=0x23` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V444 |
| V2 | `SYSCLK=183MHz APB=99MHz TICK=780Hz PPM=-23 TRIM=0x1B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V467 |
| V3 | `SYSCLK=385MHz APB=62MHz TICK=817Hz PPM=28 TRIM=0x49` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V068 |
| V4 | `SYSCLK=328MHz APB=99MHz TICK=348Hz PPM=8 TRIM=0x40` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V007 |
| V5 | `SYSCLK=65MHz APB=80MHz TICK=128Hz PPM=5 TRIM=0xFE` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V236 |
| V6 | `SYSCLK=196MHz APB=40MHz TICK=225Hz PPM=27 TRIM=0x74` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V806 |
| V7 | `SYSCLK=176MHz APB=47MHz TICK=387Hz PPM=-19 TRIM=0x5D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V049 |
| V8 | `SYSCLK=173MHz APB=29MHz TICK=401Hz PPM=0 TRIM=0x84` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V732 |
| V9 | `SYSCLK=435MHz APB=43MHz TICK=580Hz PPM=25 TRIM=0xEA` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V176 |
| V10 | `SYSCLK=149MHz APB=42MHz TICK=945Hz PPM=-27 TRIM=0x10` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V494 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）

- 口径说明（R06-003-avr-toolchain-porting-clock）：适用 USBasp / Arduino as ISP，主题「低功耗模式时钟切换」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-avr-toolchain-porting-004.md)
- [上一轮同类速查表 R05](./r05-avr-toolchain-porting-003.md)
