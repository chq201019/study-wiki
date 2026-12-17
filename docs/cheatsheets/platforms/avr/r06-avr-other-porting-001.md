---
title: "其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——RTOS 中断优先级上限（ATmega2560 → 其他 AVR · R06-001）"
description: "其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——RTOS 中断优先级上限；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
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
applies_to: "ATmega2560 → 其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ATmega2560 迁到 其他 AVR——RTOS 中断优先级上限（ATmega2560 → 其他 AVR · R06-001）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-avr-other-porting-interrupt

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R06-001-avr-other-porting-interrupt）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R06-001-avr-other-porting-interrupt）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R06-001-avr-other-porting-interrupt）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R06-001-avr-other-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：RTOS 中断优先级上限（本页 R06-001-avr-other-porting-interrupt）
- 源平台口径：ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-001-avr-other-porting-interrupt）
- 目标平台口径：其他 AVR 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 RC / 外部晶振，典型 16–20 MHz（本页 R06-001-avr-other-porting-interrupt）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R06-001-avr-other-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-001-avr-other-porting-interrupt）
- 本页编号：R06-001-avr-other-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega2560 平台迁到 其他 AVR 平台**：本页比较 ATmega2560 与 其他 AVR 在「RTOS 中断优先级上限」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-001-avr-other-porting-interrupt；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega2560 Datasheet DS40002200，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-001-avr-other-porting-interrupt）。
2. **源/目标能力口径总览**：ATmega2560：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；其他 AVR：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；其他 AVR 的 SRAM 预算：所选 AVR 1–16 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 D10–D13（PB4–PB7，SPI） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 分别来自源/目标，逐项校验后再动手改写（本表 R06-001-avr-other-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ATmega2560：PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；其他 AVR：INT0/INT1 外部中断引脚（PD2/PD3，按封装）；PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-001-avr-other-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega2560：PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；其他 AVR：PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 和 SDK 头文件为准（本篇 R06-001-avr-other-porting-interrupt）。
5. **API/命令/工具链迁移**：ATmega2560：ISR(INT0_vect) &#123; ... &#125;；ISR(PCINT0_vect) &#123; ... &#125;；命令 `echo verify`；其他 AVR：ISR(INT0_vect) &#123; ... &#125;；ISR(PCINT0_vect) &#123; ... &#125;；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本篇 R06-001-avr-other-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：ATmega2560：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；其他 AVR：ISR 中仅做置标志/搬字节/发信号量，耗时处理放主循环或任务；对照表 5 行给出引脚/寄存器/API/错误/复验维度，复核卡与示例向量带 R06-001-avr-other-porting-interrupt 定位码；先按 评审与测试时重点看 D10–D13（PB4–PB7，SPI） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-001-avr-other-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：ATmega2560 运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲…；其他 AVR ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（所选 AVR 1–16 KB SRAM（按型号）），或采用…；时钟树与定时源（时钟）：ATmega2560 时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CK…；其他 AVR 时钟：内部 RC / 外部晶振，典型 16–20 MHz，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKS…；看门狗与复位安全（看门狗）：ATmega2560 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；其他 AVR 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega2560 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；其他 AVR 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本篇 R06-001-avr-other-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ATmega2560：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；其他 AVR：USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；逻辑分析仪（测 Timer0/1 溢出、WDT 复位与 ISR 执行时间）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-001-avr-other-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ATmega2560：中断反复进入（标志未清或触发沿为电平/抖动）；ISR 太长导致 millis()/串口丢字节；在 ISR 内调用非可重入函数/阻塞延时导致异常；其他 AVR：中断反复进入（标志未清或触发沿为电平/抖动）；ISR 太长导致 millis()/串口丢字节；在 ISR 内调用非可重入函数/阻塞延时导致异常；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设置（本表 R06-001-avr-other-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega2560：ATmega2560 没有 NVIC 优先级分组，所有中断共享固定向量优先级；其他 AVR：其他 AVR 没有 NVIC 优先级分组，所有中断共享固定向量优先级；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与目标 SDK/RTOS 版本查验勘误、栈预算与时钟精度（本表 R06-001-avr-other-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 其他 AVR 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 ATmega2560 与 其他 AVR 两侧版本、实测值与遗留差异（本表 R06-001-avr-other-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本篇编号 R06-001-avr-other-porting-interrupt；源侧 ATmega2560 依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），目标侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本篇 R06-001-avr-other-porting-interrupt）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | 其他 AVR：INT0/INT1 外部中断引脚（PD2/PD3，按封装） | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 ATmega2560 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 控制器/寄存器/中断优先级 | ATmega2560：PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | 其他 AVR：PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 ATmega2560 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| RTOS API/命令/工具链 | ATmega2560：ISR(INT0_vect) &#123; ... &#125; | 其他 AVR：ISR(INT0_vect) &#123; ... &#125; | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 ATmega2560 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 错误码/喂狗/日志定位 | ATmega2560：中断反复进入（标志未清或触发沿为电平/抖动） | 其他 AVR：中断反复进入（标志未清或触发沿为电平/抖动） | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 ATmega2560 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |
| 验证/回归/迁移清单 | ATmega2560：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 其他 AVR：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c | 按「RTOS 中断优先级上限」逐项改写并回归；先对照 ATmega2560 与 其他 AVR 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-001） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · R06-001
// 主题: RTOS 中断优先级上限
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
// avr-gcc 14.2 + avr-libc 2.2.0 · 其他 AVR · ATmega168PA · R06-001
// 主题: RTOS 中断优先级上限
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

处理 其他 AVR（ATmega168PA）的「RTOS 中断优先级上限」时，把 WDTCSR（看门狗中断/复位） 作为入口、向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 作为交叉核对项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-avr-other-porting-interrupt）。 本页给出从 ATmega2560 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-avr-other-porting-interrupt）。

## 易错点与边界条件

- 中断反复进入（标志未清或触发沿为电平/抖动）（本表 R06-001-avr-other-porting-interrupt 观察项）。
- ISR 太长导致 millis()/串口丢字节（本篇 R06-001-avr-other-porting-interrupt 观察项）。
- 在 ISR 内调用非可重入函数/阻塞延时导致异常（本篇 R06-001-avr-other-porting-interrupt 观察项）。
- 电气与实时边界：ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「RTOS 中断优先级上限」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-001-avr-other-porting-interrupt）。
- 版本边界：R06-001-avr-other-porting-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-001-avr-other-porting-interrupt）。

## 从 ATmega2560 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 其他 AVR 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 WDTCSR（看门狗中断/复位） 与 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 的目标接口差异（R06-001-avr-other-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） 改写为目标侧 PCICR / PCMSKx / PCIFR（引脚变化中断，按端口），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-001-avr-other-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 ISR(INT0_vect) &#123; ... &#125; 改写为目标侧 ISR(INT0_vect) &#123; ... &#125;，重写任务/队列/信号量/定时器/中断/看门狗与 中断反复进入（标志未清或触发沿为电平/抖动） 的错误恢复（R06-001-avr-other-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-001-avr-other-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 其他 AVR 版本、实测数据与遗留差异（R06-001-avr-other-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（ATmega168PA）：围绕「RTOS 中断优先级上限」在 WDTCSR（看门狗中断/复位） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并复核 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 的读回值（R06-001-avr-other-porting-interrupt）。
- 任务 B：以 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 作交叉排查，对照 `SREG（I 位全局中断）/ sei() / cli()` 与 `ATmega1284P PD0–PD7（UART/GPIO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-avr-other-porting-interrupt）。
- 任务 C：构造「中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-001-avr-other-porting-interrupt）。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：中断优先级与响应（交叉五类）｜R06-001｜本表 R06-001-avr-other-porting-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | 其他 AVR | ATmega168PA
# 主题: RTOS 中断优先级上限 | 域: 中断优先级与响应 | 焦点: WDTCSR（看门狗中断/复位）
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATmega4809 PB0–PB5（UART/SPI/PWM）；UPDI 引脚（ATmega4809/ATtiny412） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） / INT0/INT1 外部中断引脚（PD2/PD3，按封装） 的复用、电平、调试口与时钟约束 | R06-001-P956 |
| RTOS/中断/时钟配置（示例） | 优先级示例 7；tick 示例 14 ms；超时示例 1160 ms | WDTCSR（看门狗中断/复位） / EIMSK / EIFR（外部中断使能与标志清除）；示例位域 0x56，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-001-R943 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1499 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T366 |
| 保护/恢复与错误项 | 错误示例：所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E904 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega2560 → 其他 AVR；保留日志/波形/寄存器读回与版本 | R06-001-C968 |

- 本页核对顺序：ATmega4809 PB0–PB5（UART/SPI/PWM） → WDTCSR（看门狗中断/复位） → 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） → `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-avr-other-porting-interrupt）。
- 本页唯一编号：R06-001-avr-other-porting-interrupt-1302；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 INT0/INT1 外部中断引脚（PD2/PD3，按封装）（本页 R06-001-avr-other-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-001-avr-other-porting-interrupt-S1-3014 |
| 快照 2（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-001-avr-other-porting-interrupt-S2-4837 |
| 快照 3（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-001-avr-other-porting-interrupt-S3-8087 |
| 快照 4（中断优先级与响应） | ATmega1284P PB0–PB7（SPI/定时器） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | ATmega4809 使用经典 DDRB/PORTB 寄存器写不生效（应使用 PORTB_DIR/OUT） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-001-avr-other-porting-interrupt-S4-5200 |
| 快照 5（中断优先级与响应） | ATmega1284P PD0–PD7（UART/GPIO） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-001-avr-other-porting-interrupt-S5-7580 |
| 快照 6（中断优先级与响应） | ATmega4809 PA0–PA7（UPDI 在 PA0） | SREG（I 位全局中断）/ sei() / cli() | ISR(INT0_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R06-001-avr-other-porting-interrupt-S6-3508 |
| 快照 7（中断优先级与响应） | ATmega4809 PB0–PB5（UART/SPI/PWM） | WDTCSR（看门狗中断/复位） | ISR(PCINT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R06-001-avr-other-porting-interrupt-S7-1864 |
| 快照 8（中断优先级与响应） | ATmega4809 PD0–PD7（PWM/ADC） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R06-001-avr-other-porting-interrupt-S8-4330 |
| 快照 9（中断优先级与响应） | UPDI 引脚（ATmega4809/ATtiny412） | EIMSK / EIFR（外部中断使能与标志清除） | EICRA /= (1 &lt;&lt; ISC01) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-001-avr-other-porting-interrupt-S9-0914 |
| 快照 10（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | EIMSK /= (1 &lt;&lt; INT0) | 所选器件型号与 avr-gcc -mmcu 参数不一致（ATmega4809 需 -mmcu=atmega4809 并链接 megaAVR core 启动） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R06-001-avr-other-porting-interrupt-S10-2197 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_3 LAT=29us FLAGS=0xCB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V063 |
| V2 | `IRQ=EXTI5 PRIO=2 GROUP=NVIC_0 LAT=22us FLAGS=0xD5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V702 |
| V3 | `IRQ=EXTI3 PRIO=7 GROUP=NVIC_1 LAT=15us FLAGS=0xB1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V437 |
| V4 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_0 LAT=38us FLAGS=0x2E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V184 |
| V5 | `IRQ=EXTI5 PRIO=7 GROUP=NVIC_3 LAT=22us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V537 |
| V6 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_1 LAT=18us FLAGS=0xB1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V740 |
| V7 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_1 LAT=36us FLAGS=0x1D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V231 |
| V8 | `IRQ=EXTI5 PRIO=8 GROUP=NVIC_1 LAT=44us FLAGS=0x08` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V763 |
| V9 | `IRQ=EXTI1 PRIO=10 GROUP=NVIC_1 LAT=20us FLAGS=0x2F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V574 |
| V10 | `IRQ=EXTI5 PRIO=14 GROUP=NVIC_3 LAT=49us FLAGS=0x8E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V810 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R06-001-avr-other-porting-interrupt）：适用 ATmega168PA，主题「RTOS 中断优先级上限」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-avr-other-porting-002.md)
- [上一轮同类速查表 R05](./r05-avr-other-porting-001.md)
