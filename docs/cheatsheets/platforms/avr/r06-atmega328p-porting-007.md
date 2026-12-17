---
title: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——中断优先级与向量顺序（ATmega2560 → ATmega328P · R06-007）"
description: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——中断优先级与向量顺序；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——中断优先级与向量顺序（ATmega2560 → ATmega328P · R06-007）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-007 ｜ **本页**：R06-007-atmega328p-porting-interrupt

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R06-007-atmega328p-porting-interrupt）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R06-007-atmega328p-porting-interrupt）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R06-007-atmega328p-porting-interrupt）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R06-007-atmega328p-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断优先级与向量顺序（本页 R06-007-atmega328p-porting-interrupt）
- 源平台口径：ATmega2560 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（本页 R06-007-atmega328p-porting-interrupt）
- 目标平台口径：ATmega328P 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Arduino Uno/Nano）；可配 8 MHz 内部 RC（本页 R06-007-atmega328p-porting-interrupt）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R06-007-atmega328p-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-007-atmega328p-porting-interrupt）
- 本页编号：R06-007-atmega328p-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega2560 平台迁到 ATmega328P 平台**：本页比较 ATmega2560 与 ATmega328P 在「中断优先级与向量顺序」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-007-atmega328p-porting-interrupt；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega2560 Datasheet DS40002200，目标文档 Microchip ATmega328P Datasheet DS40002061；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-007-atmega328p-porting-interrupt）。
2. **源/目标能力口径总览**：ATmega2560：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega2560 的 SRAM 预算：ATmega2560 8 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；ATmega328P：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定复核），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega328P 的 SRAM 预算：ATmega328P 仅 2 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 复核）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 分别来自源/目标，逐项查明后再动手改写（本篇 R06-007-atmega328p-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ATmega2560：D10–D13（PB4–PB7，SPI）；D14–D21（PJ1/PJ0/PH1/PH0/PD3/PD2/PD1/PD0，I2C D20=SDA/D21=SCL）；ATmega328P：D1/TX（PD1）；D2（PD2/INT0）；ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-007-atmega328p-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega2560：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；ATmega328P：EIMSK / EIFR（外部中断使能与标志清除）；PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATmega328P Datasheet DS40002061 和 SDK 头文件为准（本表 R06-007-atmega328p-porting-interrupt）。
5. **API/命令/工具链迁移**：ATmega2560：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志）；ISR(INT0_vect) &#123; ... &#125;；命令 `echo verify`；ATmega328P：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志）；ISR(INT0_vect) &#123; ... &#125;；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设置宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本表 R06-007-atmega328p-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡运用方法**：ATmega2560：进入 ISR 后 I 位清零，如需嵌套务必手动 sei() 并评估栈与重入；ATmega328P：进入 ISR 后 I 位清零，如需嵌套务必手动 sei() 并评估栈与重入；对照表 5 行给出引脚/寄存器/API/错误/测试维度，查验卡与示例向量带 R06-007-atmega328p-porting-interrupt 定位码；先按 联调前复核 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 建立差异清单，再按行测试，不通过则回到相应维度修正（本表 R06-007-atmega328p-porting-interrupt）。
7. **五类主题跨平台迁移交叉比对**：除本域 中断优先级与响应（中断优先级）外，迁移还要比对 RTOS 内核与并发（RTOS）：ATmega2560 运行 FreeRTOS AVR 移植时 8 KB SRAM 可支撑少量任务，但仍需预算 ISR 栈与 printf 缓冲…；ATmega328P ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega328P 仅 2 KB SRAM），或采用前后…；时钟树与定时源（时钟）：ATmega2560 时钟：16 MHz 外部晶振，可由内部 RC（8 MHz 等）或外部晶振经 fuse（CKSEL/SUT）选择，经 CK…；ATmega328P 时钟：16 MHz 外部晶振（Arduino Uno/Nano），可配 8 MHz 内部 RC，可由内部 RC（8 MH…；看门狗与复位安全（看门狗）：ATmega2560 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATmega328P 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega2560 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；ATmega328P 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-007-atmega328p-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ATmega2560：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；ATmega328P：按键 + LED 实验（普通引脚上拉/限流，避开 RX/TX 与 ISP 引脚）；5V 电源与 100nF 去耦（3.3V 模块需电平转换）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-007-atmega328p-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ATmega2560：avrdude: Device signature = 0x000000（ISP 接线/供电异常）；中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；中断反复进入（标志未清或触发沿为电平/抖动）；ATmega328P：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）；中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；中断反复进入（标志未清或触发沿为电平/抖动）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本表 R06-007-atmega328p-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega2560：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件复核；ATmega328P：外部中断与引脚变化中断的触发沿/标志在不同 AVR 系列寄存器名可能不同（经典 megaAVR 与 tinyAVR 1/2 系列不同），需按 -mmcu 头文件复核；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATmega328P Datasheet DS40002061 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-007-atmega328p-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设置宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATmega328P 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATmega2560 与 ATmega328P 两侧版本、实测值与遗留差异（本篇 R06-007-atmega328p-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-007-atmega328p-porting-interrupt；源侧 ATmega2560 依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验），目标侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-007-atmega328p-porting-interrupt）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：D10–D13（PB4–PB7，SPI） | ATmega328P：D1/TX（PD1） | 按「中断优先级与向量顺序」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 控制器/寄存器/中断优先级 | ATmega2560：EIMSK / EIFR（外部中断使能与标志清除） | ATmega328P：EIMSK / EIFR（外部中断使能与标志清除） | 按「中断优先级与向量顺序」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| RTOS API/命令/工具链 | ATmega2560：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | ATmega328P：EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 按「中断优先级与向量顺序」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 错误码/喂狗/日志定位 | ATmega2560：avrdude: Device signature = 0x000000（ISP 接线/供电问题） | ATmega328P：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | 按「中断优先级与向量顺序」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |
| 验证/回归/迁移清单 | ATmega2560：avr-objdump -d firmware.elf / grep -A10 __vector_1 | ATmega328P：avr-objdump -d firmware.elf / grep -A10 __vector_1 | 按「中断优先级与向量顺序」逐项改写并回归；先对照 ATmega2560 与 ATmega328P 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-007） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega2560 · Arduino Mega 2560 R3 · R06-007
// 主题: 中断优先级与向量顺序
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

### ATmega328P 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega328P · ATmega328P-PU（DIP-28） · R06-007
// 主题: 中断优先级与向量顺序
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

围绕 ATmega328P 的「中断优先级与向量顺序」，先在实板或仿真中测试 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK），再对照 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-007-atmega328p-porting-interrupt）。 本页给出从 ATmega2560 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-007 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-007-atmega328p-porting-interrupt）。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）（本篇 R06-007-atmega328p-porting-interrupt 观察项）。
- 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）（本篇 R06-007-atmega328p-porting-interrupt 观察项）。
- 中断反复进入（标志未清或触发沿为电平/抖动）（本表 R06-007-atmega328p-porting-interrupt 观察项）。
- 复现边界：R06-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-007-atmega328p-porting-interrupt）。
- 版本边界：R06-007-atmega328p-porting-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-007-atmega328p-porting-interrupt）。

## 从 ATmega2560 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATmega328P 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 的目标接口差异（R06-007-atmega328p-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 EIMSK / EIFR（外部中断使能与标志清除） 改写为目标侧 EIMSK / EIFR（外部中断使能与标志清除），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-007-atmega328p-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） 改写为目标侧 EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志），重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 的错误恢复（R06-007-atmega328p-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf / grep -A10 __vector_1` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-007-atmega328p-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATmega328P 版本、实测数据与遗留差异（R06-007-atmega328p-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-007）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「中断优先级与向量顺序」在 PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）` 的读回值（R06-007-atmega328p-porting-interrupt）。
- 任务 B：以 avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） 作交叉查验，对照 `TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）` 与 `D6（PD6/OC0A/PWM）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-007 实测数据与日志（R06-007-atmega328p-porting-interrupt）。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位异常）」边界场景，按本表定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R06-007-atmega328p-porting-interrupt）。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：中断优先级与响应（交叉五类）｜R06-007｜本表 R06-007-atmega328p-porting-interrupt｜核验人/日期：______。

```bash
# R06-007 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 中断优先级与向量顺序 | 域: 中断优先级与响应 | 焦点: PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK）
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R06-007 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | INT0/INT1 外部中断引脚（PD2/PD3，按封装）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | EIMSK / EIFR（外部中断使能与标志清除） / D1/TX（PD1） 的复用、电平、调试口与时钟约束 | R06-007-P567 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 4 ms；超时示例 1676 ms | SREG（I 位全局中断）/ sei() / cli() / EICRA / EICRB（INT 触发沿配置，按型号）；示例位域 0x20，按 Microchip ATmega2560 Datasheet DS40002200 读回 | R06-007-R586 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2049 ms；栈/队列深度示例 6 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-007-T751 |
| 保护/恢复与错误项 | 错误示例：在 ISR 内调用非可重入函数/阻塞延时导致异常；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-007-E291 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega2560 → ATmega328P；保留日志/波形/寄存器读回与版本 | R06-007-C838 |

- 本页核对顺序：INT0/INT1 外部中断引脚（PD2/PD3，按封装） → SREG（I 位全局中断）/ sei() / cli() → 在 ISR 内调用非可重入函数/阻塞延时导致异常 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-007-atmega328p-porting-interrupt）。
- 本页唯一编号：R06-007-atmega328p-porting-interrupt-1707；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 D1/TX（PD1）（本页 R06-007-atmega328p-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-007-atmega328p-porting-interrupt-S1-7282 |
| 快照 2（中断优先级与响应） | D0/RX（PD0，串口下载占时勿用） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-007-atmega328p-porting-interrupt-S2-4171 |
| 快照 3（中断优先级与响应） | D1/TX（PD1） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-007-atmega328p-porting-interrupt-S3-0883 |
| 快照 4（中断优先级与响应） | D2（PD2/INT0） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-007-atmega328p-porting-interrupt-S4-5064 |
| 快照 5（中断优先级与响应） | D3（PD3/INT1/OC2B/PWM） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | avrdude: stk500_getsync(): not in sync: resp=0x00（串口/波特率/复位问题） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R06-007-atmega328p-porting-interrupt-S5-2284 |
| 快照 6（中断优先级与响应） | D4（PD4） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | avrdude: Device signature = 0x000000（ISP 接线或芯片未供电） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-007-atmega328p-porting-interrupt-S6-3938 |
| 快照 7（中断优先级与响应） | D5（PD5/OC0B/PWM） | SREG（I 位全局中断）/ sei() / cli() | ISR(INT0_vect) &#123; ... &#125; | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R06-007-atmega328p-porting-interrupt-S7-0019 |
| 快照 8（中断优先级与响应） | D6（PD6/OC0A/PWM） | WDTCSR（看门狗中断/复位） | ISR(PCINT0_vect) &#123; ... &#125; | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R06-007-atmega328p-porting-interrupt-S8-3703 |
| 快照 9（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R06-007-atmega328p-porting-interrupt-S9-5496 |
| 快照 10（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EIMSK / EIFR（外部中断使能与标志清除） | EICRA /= (1 &lt;&lt; ISC01) | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-007-atmega328p-porting-interrupt-S10-8196 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=11 GROUP=NVIC_1 LAT=50us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V489 |
| V2 | `IRQ=EXTI6 PRIO=8 GROUP=NVIC_3 LAT=29us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V549 |
| V3 | `IRQ=EXTI13 PRIO=8 GROUP=NVIC_2 LAT=35us FLAGS=0x82` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V991 |
| V4 | `IRQ=EXTI11 PRIO=7 GROUP=NVIC_0 LAT=23us FLAGS=0xF0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V593 |
| V5 | `IRQ=EXTI10 PRIO=11 GROUP=NVIC_0 LAT=8us FLAGS=0x39` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V640 |
| V6 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_1 LAT=30us FLAGS=0x1B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V475 |
| V7 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_3 LAT=35us FLAGS=0x00` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V142 |
| V8 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_0 LAT=48us FLAGS=0x36` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V084 |
| V9 | `IRQ=EXTI11 PRIO=7 GROUP=NVIC_3 LAT=31us FLAGS=0x16` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V534 |
| V10 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_2 LAT=24us FLAGS=0x98` | 中断源/优先级/分组/延迟/标志记录模板 | R06-007-V466 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R06-007-atmega328p-porting-interrupt）：适用 ATmega328P-PU（DIP-28），主题「中断优先级与向量顺序」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-atmega328p-porting-001.md)
- [上一轮同类速查表 R05](./r05-atmega328p-porting-007.md)
