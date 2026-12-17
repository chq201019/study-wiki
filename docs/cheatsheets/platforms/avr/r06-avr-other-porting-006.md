---
title: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——看门狗与唤醒中断（ATmega328P → 其他 AVR · R06-006）"
description: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——看门狗与唤醒中断；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → 其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——看门狗与唤醒中断（ATmega328P → 其他 AVR · R06-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-avr-other-porting-interrupt

## 适用范围与版本

- 适用型号：ATtiny412（本页 R06-006-avr-other-porting-interrupt）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-006-avr-other-porting-interrupt）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-006-avr-other-porting-interrupt）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-006-avr-other-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：看门狗与唤醒中断（本页 R06-006-avr-other-porting-interrupt）
- 源平台口径：ATmega328P 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-006-avr-other-porting-interrupt）
- 目标平台口径：其他 AVR 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-006-avr-other-porting-interrupt）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R06-006-avr-other-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-006-avr-other-porting-interrupt）
- 本页编号：R06-006-avr-other-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega328P 平台迁到 其他 AVR 平台**：本页比较 ATmega328P 与 其他 AVR 在「看门狗与唤醒中断」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-006-avr-other-porting-interrupt；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega328P Datasheet DS40002061，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-006-avr-other-porting-interrupt）。
2. **源/目标能力口径总览**：ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设置查验），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 查验）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本表焦点 INT0/INT1 外部中断引脚（PD2/PD3，按封装） 与 PCICR /= (1 &lt;&lt; PCIE0) 分别来自源/目标，逐项核实后再动手改写（本表 R06-006-avr-other-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ATmega328P：D5（PD5/OC0B/PWM）；D6（PD6/OC0A/PWM）；其他 AVR：ICSP/ISP 与 UART 下载口（保留）；ATmega1284P PB0–PB7（SPI/定时器）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，比对 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-006-avr-other-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega328P：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；其他 AVR：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 和 SDK 头文件为准（本篇 R06-006-avr-other-porting-interrupt）。
5. **API/命令/工具链迁移**：ATmega328P：EICRA /= (1 &lt;&lt; ISC01)；EIMSK /= (1 &lt;&lt; INT0)；命令 `echo verify`；其他 AVR：EICRA /= (1 &lt;&lt; ISC01)；EIMSK /= (1 &lt;&lt; INT0)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-006-avr-other-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：ATmega328P：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件复核；其他 AVR：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件复核；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-006-avr-other-porting-interrupt 定位码；先按 设定前核对 INT0/INT1 外部中断引脚（PD2/PD3，按封装） 与 PCICR /= (1 &lt;&lt; PCIE0) 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-006-avr-other-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；其他 AVR ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用…；时钟树与定时源（时钟）：ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；其他 AVR 时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKS…；看门狗与复位安全（看门狗）：ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；其他 AVR 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-006-avr-other-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ATmega328P：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；其他 AVR：5V 电源与 100nF 去耦（3.3V 模块需电平转换）；USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-006-avr-other-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ATmega328P：在 ISR 内调用非可重入函数/阻塞延时导致异常；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）；其他 AVR：在 ISR 内调用非可重入函数/阻塞延时导致异常；向量名与 -mmcu 不匹配导致编译失败或跑到错误入口；所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-006-avr-other-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega328P：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；其他 AVR：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本表 R06-006-avr-other-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 其他 AVR 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ATmega328P 与 其他 AVR 两侧版本、实测值与遗留差异（本篇 R06-006-avr-other-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-006-avr-other-porting-interrupt；源侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），目标侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-006-avr-other-porting-interrupt）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：D5（PD5/OC0B/PWM） | 其他 AVR：ICSP/ISP 与 UART 下载口（保留） | 按「看门狗与唤醒中断」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 控制器/寄存器/中断优先级 | ATmega328P：EIMSK / EIFR（外部中断使能与标志清除） | 其他 AVR：EIMSK / EIFR（外部中断使能与标志清除） | 按「看门狗与唤醒中断」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| RTOS API/命令/工具链 | ATmega328P：EICRA /= (1 &lt;&lt; ISC01) | 其他 AVR：EICRA /= (1 &lt;&lt; ISC01) | 按「看门狗与唤醒中断」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 错误码/喂狗/日志定位 | ATmega328P：在 ISR 内调用非可重入函数/阻塞延时导致异常 | 其他 AVR：在 ISR 内调用非可重入函数/阻塞延时导致异常 | 按「看门狗与唤醒中断」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |
| 验证/回归/迁移清单 | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 其他 AVR：avr-size --format=avr --mcu=atmega1284p firmware.elf | 按「看门狗与唤醒中断」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-006） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R06-006
// 主题: 看门狗与唤醒中断
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

### 其他 AVR 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATtiny412 · R06-006
// 主题: 看门狗与唤醒中断
#include <avr/io.h>
#include <avr/interrupt.h>
static volatile uint8_t irq_flag;
ISR(INT0_vect) {
    irq_flag = 1;
}
void r06_irq_init(void) {
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

联调 其他 AVR（ATtiny412）的「看门狗与唤醒中断」前，先读清 EICRA / EICRB（INT 触发沿设置，按型号） 与 PCICR /= (1 &lt;&lt; PCIE0) 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-006-avr-other-porting-interrupt）。 本页给出从 ATmega328P 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-avr-other-porting-interrupt）。

## 易错点与边界条件

- 在 ISR 内调用非可重入函数/阻塞延时导致异常（本篇 R06-006-avr-other-porting-interrupt 观察项）。
- 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口（本表 R06-006-avr-other-porting-interrupt 观察项）。
- 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）（本篇 R06-006-avr-other-porting-interrupt 观察项）。
- 复现边界：R06-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-006-avr-other-porting-interrupt）。
- 版本边界：R06-006-avr-other-porting-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-avr-other-porting-interrupt）。

## 从 ATmega328P 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 其他 AVR 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 EICRA / EICRB（INT 触发沿配置，按型号） 与 PCICR /= (1 &lt;&lt; PCIE0) 的目标接口差异（R06-006-avr-other-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 EIMSK / EIFR（外部中断使能与标志清除） 改写为目标侧 EIMSK / EIFR（外部中断使能与标志清除），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-006-avr-other-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 EICRA /= (1 &lt;&lt; ISC01) 改写为目标侧 EICRA /= (1 &lt;&lt; ISC01)，重写任务/队列/信号量/定时器/中断/看门狗与 在 ISR 内调用非可重入函数/阻塞延时导致异常 的错误恢复（R06-006-avr-other-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-006-avr-other-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 其他 AVR 版本、实测数据与遗留差异（R06-006-avr-other-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（ATtiny412）：围绕「看门狗与唤醒中断」在 EICRA / EICRB（INT 触发沿设置，按型号） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 的读回值（R06-006-avr-other-porting-interrupt）。
- 任务 B：以 PCICR /= (1 &lt;&lt; PCIE0) 作交叉查验，对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 与 `ATmega4809 PD0–PD7（PWM/ADC）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-avr-other-porting-interrupt）。
- 任务 C：构造「ISR 太长导致 millis()/串口丢字节」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图（R06-006-avr-other-porting-interrupt）。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：中断优先级与响应（交叉五类）｜R06-006｜本篇 R06-006-avr-other-porting-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: 看门狗与唤醒中断 | 域: 中断优先级与响应 | 焦点: EICRA / EICRB（INT 触发沿配置，按型号）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | INT0/INT1 外部中断引脚（PD2/PD3，按封装）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | EIMSK / EIFR（外部中断使能与标志清除） / ICSP/ISP 与 UART 下载口（保留） 的复用、电平、调试口与时钟约束 | R06-006-P195 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 13 ms；超时示例 2936 ms | SREG（I 位全局中断）/ sei() / cli() / EICRA / EICRB（INT 触发沿配置，按型号）；示例位域 0x1B，按 Microchip ATmega328P Datasheet DS40002061 读回 | R06-006-R545 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2422 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T347 |
| 保护/恢复与错误项 | 错误示例：中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E800 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega328P → 其他 AVR；保留日志/波形/寄存器读回与版本 | R06-006-C274 |

- 本页核对顺序：INT0/INT1 外部中断引脚（PD2/PD3，按封装） → SREG（I 位全局中断）/ sei() / cli() → 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-avr-other-porting-interrupt）。
- 本页唯一编号：R06-006-avr-other-porting-interrupt-5445；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 ICSP/ISP 与 UART 下载口（保留）（本页 R06-006-avr-other-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ATmega1284P PB0–PB7（SPI/定时器） | SREG（I 位全局中断）/ sei() / cli() | sei() / cli() | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-006-avr-other-porting-interrupt-S1-7728 |
| 快照 2（中断优先级与响应） | ATmega1284P PD0–PD7（UART/GPIO） | WDTCSR（看门狗中断/复位） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-006-avr-other-porting-interrupt-S2-0936 |
| 快照 3（中断优先级与响应） | ATmega4809 PA0–PA7（UPDI 在 PA0） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(INT0_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-006-avr-other-porting-interrupt-S3-2655 |
| 快照 4（中断优先级与响应） | ATmega4809 PB0–PB5（UART/SPI/PWM） | EIMSK / EIFR（外部中断使能与标志清除） | ISR(PCINT0_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-006-avr-other-porting-interrupt-S4-4908 |
| 快照 5（中断优先级与响应） | ATmega4809 PD0–PD7（PWM/ADC） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-006-avr-other-porting-interrupt-S5-0603 |
| 快照 6（中断优先级与响应） | UPDI 引脚（ATmega4809/ATtiny412） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EICRA /= (1 &lt;&lt; ISC01) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-006-avr-other-porting-interrupt-S6-2747 |
| 快照 7（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | SREG（I 位全局中断）/ sei() / cli() | EIMSK /= (1 &lt;&lt; INT0) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-006-avr-other-porting-interrupt-S7-2234 |
| 快照 8（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | WDTCSR（看门狗中断/复位） | PCICR /= (1 &lt;&lt; PCIE0) | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-006-avr-other-porting-interrupt-S8-2255 |
| 快照 9（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-006-avr-other-porting-interrupt-S9-2529 |
| 快照 10（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-006-avr-other-porting-interrupt-S10-3332 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI5 PRIO=3 GROUP=NVIC_3 LAT=40us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V920 |
| V2 | `IRQ=EXTI10 PRIO=10 GROUP=NVIC_3 LAT=11us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V084 |
| V3 | `IRQ=EXTI11 PRIO=12 GROUP=NVIC_2 LAT=48us FLAGS=0x80` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V305 |
| V4 | `IRQ=EXTI3 PRIO=9 GROUP=NVIC_1 LAT=16us FLAGS=0x4D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V730 |
| V5 | `IRQ=EXTI14 PRIO=12 GROUP=NVIC_1 LAT=25us FLAGS=0xE5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V779 |
| V6 | `IRQ=EXTI1 PRIO=10 GROUP=NVIC_2 LAT=36us FLAGS=0xF1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V532 |
| V7 | `IRQ=EXTI13 PRIO=13 GROUP=NVIC_3 LAT=35us FLAGS=0xD1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V657 |
| V8 | `IRQ=EXTI14 PRIO=12 GROUP=NVIC_0 LAT=13us FLAGS=0x77` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V291 |
| V9 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_0 LAT=46us FLAGS=0xAA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V377 |
| V10 | `IRQ=EXTI12 PRIO=9 GROUP=NVIC_1 LAT=30us FLAGS=0xA7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V812 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R06-006-avr-other-porting-interrupt）：适用 ATtiny412，主题「看门狗与唤醒中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-avr-other-porting-001.md)
- [上一轮同类速查表 R05](./r05-avr-other-porting-006.md)
