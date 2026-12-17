---
title: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——全局中断屏蔽与临界区保护（ATmega32U4 → ATtiny · R06-004）"
description: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——全局中断屏蔽与临界区保护；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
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
series: "attiny"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——全局中断屏蔽与临界区保护（ATmega32U4 → ATtiny · R06-004）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-attiny-porting-interrupt

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R06-004-attiny-porting-interrupt）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R06-004-attiny-porting-interrupt）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R06-004-attiny-porting-interrupt）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R06-004-attiny-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：全局中断屏蔽与临界区保护（本页 R06-004-attiny-porting-interrupt）
- 源平台口径：ATmega32U4 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU）（本页 R06-004-attiny-porting-interrupt）
- 目标平台口径：ATtiny 的 中断优先级与响应 口径：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心配置核对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 核对）+ WDT_vect 或复位；时钟基线 内部 1/8/16/20 MHz RC 或外部晶振；tinyAVR 2 系列最高 20 MHz（本页 R06-004-attiny-porting-interrupt）
- 表型/平台组：移植/验证（avr / attiny）（本页 R06-004-attiny-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-004-attiny-porting-interrupt）
- 本页编号：R06-004-attiny-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ATmega32U4 平台迁到 ATtiny 平台**：本页比较 ATmega32U4 与 ATtiny 在「全局中断屏蔽与临界区保护」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本篇编号 R06-004-attiny-porting-interrupt；源 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK/RTOS 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega32U4 Datasheet DS40002166，目标文档 Microchip ATtiny25/45/85 Datasheet DS40001770；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本篇 R06-004-attiny-porting-interrupt）。
2. **源/目标能力口径总览**：ATmega32U4：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATmega32U4 的 SRAM 预算：ATmega32U4 2.5 KB SRAM；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；ATtiny：FreeRTOS AVR 移植（社区/官方 GCC AVR 端口）或前后台状态机（RAM 极小的型号优先评估）；AVR 无 NVIC 优先级寄存器；中断优先级由向量表地址固定（向量地址越低优先级越高），进入 ISR 自动清 I 位，默认不嵌套，可在 ISR 内重新置 I 位实现嵌套；FreeRTOS AVR tick 由 Timer0/看门狗等定时源产生（按移植与所选核心设定比对），configTICK_RATE_HZ 需按 8-bit 定时器与 CPU 开销选择；ATtiny 的 SRAM 预算：ATtiny 512 B–1 KB SRAM（按型号）；WDT（WDTCSR，WDCE/WDE 时序解锁，超时档位 16 ms–2 s 按 DS 表与 VCC 比对）+ WDT_vect 或复位；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 SREG（I 位全局中断）/ sei() / cli() 与 ISR(PCINT0_vect) &#123; ... &#125; 分别来自源/目标，逐项校验后再动手改写（本篇 R06-004-attiny-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：ATmega32U4：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；ICSP/ISP 与 UART 下载口（保留）；ATtiny：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；ICSP/ISP 与 UART 下载口（保留）；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-attiny-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：ATmega32U4：TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；SREG（I 位全局中断）/ sei() / cli()；ATtiny：TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志）；SREG（I 位全局中断）/ sei() / cli()；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Microchip ATtiny25/45/85 Datasheet DS40001770 和 SDK 头文件为准（本篇 R06-004-attiny-porting-interrupt）。
5. **API/命令/工具链迁移**：ATmega32U4：EICRA /= (1 &lt;&lt; ISC01)；EIMSK /= (1 &lt;&lt; INT0)；命令 `echo verify`；ATtiny：EICRA /= (1 &lt;&lt; ISC01)；EIMSK /= (1 &lt;&lt; INT0)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-004-attiny-porting-interrupt）。
6. **RTOS/实时性对照表与迁移查验卡采用方法**：ATmega32U4：ATmega32U4 没有 NVIC 优先级分组，所有中断共享固定向量优先级；ATtiny：ATtiny 没有 NVIC 优先级分组，所有中断共享固定向量优先级；对照表 5 行给出引脚/寄存器/API/错误/复验维度，查验卡与示例向量带 R06-004-attiny-porting-interrupt 定位码；先按 先查验 SREG（I 位全局中断）/ sei() / cli() 与 ISR(PCINT0_vect) &#123; ... &#125; 建立差异清单，再按行复验，不通过则回到相应维度修正（本表 R06-004-attiny-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：ATmega32U4 运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATmega32U4 2.5 KB SRAM），或采用前后台…；ATtiny ）运行 FreeRTOS AVR 移植需按 RAM 严格裁剪（ATtiny 512 B–1 KB SRAM（按型号）），…；时钟树与定时源（时钟）：ATmega32U4 时钟：16 MHz 外部晶振（Pro Micro 3.3V 版为 8 MHz 需改 F_CPU），可由内部 RC（8 M…；ATtiny 时钟：内部 1/8/16/20 MHz RC 或外部晶振，tinyAVR 2 系列最高 20 MHz，可由内部 RC（8…；看门狗与复位安全（看门狗）：ATmega32U4 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；ATtiny 看门狗：WDT（独立 128 kHz RC 振荡器，WDTCSR 寄存器，超时档位 16 ms–2 s 按 DS 表与 …；调度与实时性（调度）：ATmega32U4 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；ATtiny 的调度形态：资源受限时优先前后台（主循环状态机 + 定时器节拍标志 + ISR 置事件），若采用 FreeRTOS AV…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-attiny-porting-interrupt）。
8. **模块接线与电源/保护迁移**：ATmega32U4：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；ATtiny：USBasp / Arduino as ISP / Atmel-ICE（ISP/UPDI 烧录，5V 电平按板卡）；USB-TTL 串口（5V↔3.3V 电平按目标板，TX/RX 交叉共地）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-attiny-porting-interrupt）。
9. **错误码/日志定位与失败回退**：ATmega32U4：avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败）；avrdude: invalid device signature 0x1e9587（芯片型号选错或 fuse 错）；中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）；avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）；中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本表 R06-004-attiny-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：ATmega32U4：进入 ISR 后 I 位清零，如需嵌套务必手动 sei() 并评估栈与重入；ATtiny：进入 ISR 后 I 位清零，如需嵌套务必手动 sei() 并评估栈与重入；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Microchip ATtiny25/45/85 Datasheet DS40001770 与目标 SDK/RTOS 版本比对勘误、栈预算与时钟精度（本篇 R06-004-attiny-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 ATtiny 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 ATmega32U4 与 ATtiny 两侧版本、实测值与遗留差异（本篇 R06-004-attiny-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-attiny-porting-interrupt；源侧 ATmega32U4 根据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT） 与 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验），目标侧 ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-attiny-porting-interrupt）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | ATtiny：逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | 按「全局中断屏蔽与临界区保护」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | ATmega32U4：TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ATtiny：TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | 按「全局中断屏蔽与临界区保护」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | ATmega32U4：EICRA /= (1 &lt;&lt; ISC01) | ATtiny：EICRA /= (1 &lt;&lt; ISC01) | 按「全局中断屏蔽与临界区保护」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | ATmega32U4：avrdude: butterfly_recv(): programmer is not responding（USB bootloader 未进入/1200bps touch 失败） | ATtiny：avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | 按「全局中断屏蔽与临界区保护」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | ATmega32U4：avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ATtiny：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | 按「全局中断屏蔽与临界区保护」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATmega32U4 · Arduino Leonardo · R06-004
// 主题: 全局中断屏蔽与临界区保护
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

### ATtiny 侧片段

```c
// avr-gcc 14.2 + avr-libc 2.2.0 · ATtiny · ATtiny3216 / ATtiny412（tinyAVR 2-series） · R06-004
// 主题: 全局中断屏蔽与临界区保护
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

本篇面向 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「全局中断屏蔽与临界区保护」场景，先锁定焦点接口 SREG（I 位全局中断）/ sei() / cli() 与 ISR(PCINT0_vect) &#123; ... &#125;，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本篇 R06-004-attiny-porting-interrupt）。 本页给出从 ATmega32U4 平台迁到 ATtiny 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-attiny-porting-interrupt）。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）（本篇 R06-004-attiny-porting-interrupt 观察项）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 典型）（本篇 R06-004-attiny-porting-interrupt 观察项）。
- 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错）（本表 R06-004-attiny-porting-interrupt 观察项）。
- 复现边界：R06-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-004-attiny-porting-interrupt）。
- 版本边界：R06-004-attiny-porting-interrupt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-attiny-porting-interrupt）。

## 从 ATmega32U4 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 ATtiny 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 SREG（I 位全局中断）/ sei() / cli() 与 ISR(PCINT0_vect) &#123; ... &#125; 的目标接口差异（R06-004-attiny-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） 改写为目标侧 TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-attiny-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 EICRA /= (1 &lt;&lt; ISC01) 改写为目标侧 EICRA /= (1 &lt;&lt; ISC01)，重写任务/队列/信号量/定时器/中断/看门狗与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 的错误恢复（R06-004-attiny-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-attiny-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 ATtiny 版本、实测数据与遗留差异（R06-004-attiny-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「全局中断屏蔽与临界区保护」在 SREG（I 位全局中断）/ sei() / cli() 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `SREG（I 位全局中断）/ sei() / cli()` 的读回值（R06-004-attiny-porting-interrupt）。
- 任务 B：以 ISR(PCINT0_vect) &#123; ... &#125; 作交叉排查，对照 `WDTCSR（看门狗中断/复位）` 与 `ATtiny85 PB3（XTAL1/普通 IO）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-attiny-porting-interrupt）。
- 任务 C：构造「向量名与 -mmcu 不匹配导致编译失败或跑到错误入口」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图（R06-004-attiny-porting-interrupt）。
- 验收记录：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：中断优先级与响应（交叉五类）｜R06-004｜本篇 R06-004-attiny-porting-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 全局中断屏蔽与临界区保护 | 域: 中断优先级与响应 | 焦点: SREG（I 位全局中断）/ sei() / cli()
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf / grep -A10 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | ATtiny85 PB4（XTAL2/普通 IO）；ATtiny84 PB0–PB3（INT0/PCINT） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） / 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） 的复用、电平、调试口与时钟约束 | R06-004-P137 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 9 ms；超时示例 2300 ms | EICRA / EICRB（INT 触发沿配置，按型号） / PCICR / PCMSKx / PCIFR（引脚变化中断，按端口）；示例位域 0x4B，按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R06-004-R420 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 539 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T077 |
| 保护/恢复与错误项 | 错误示例：ISR 太长导致 millis()/串口丢字节；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E238 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega32U4 → ATtiny；保留日志/波形/寄存器读回与版本 | R06-004-C648 |

- 本页核对顺序：ATtiny85 PB4（XTAL2/普通 IO） → EICRA / EICRB（INT 触发沿配置，按型号） → ISR 太长导致 millis()/串口丢字节 → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-attiny-porting-interrupt）。
- 本页唯一编号：R06-004-attiny-porting-interrupt-5159；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）（本页 R06-004-attiny-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | INT0/INT1 外部中断引脚（PD2/PD3，按封装） | EICRA / EICRB（INT 触发沿配置，按型号） | sei() / cli() | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-attiny-porting-interrupt-S1-2856 |
| 快照 2（中断优先级与响应） | PCINT 引脚变化中断（任意 GPIO 分组，按型号 PCICR/PCMSK） | EIMSK / EIFR（外部中断使能与标志清除） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-attiny-porting-interrupt-S2-7156 |
| 快照 3（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | ISR(INT0_vect) &#123; ... &#125; | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-attiny-porting-interrupt-S3-0683 |
| 快照 4（中断优先级与响应） | ICSP/ISP 与 UART 下载口（保留） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | ISR(PCINT0_vect) &#123; ... &#125; | 在 ISR 内调用非可重入函数/阻塞延时导致异常 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R06-004-attiny-porting-interrupt-S4-0469 |
| 快照 5（中断优先级与响应） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | SREG（I 位全局中断）/ sei() / cli() | ISR(TIMER1_COMPA_vect) &#123; ... &#125; | 向量名与 -mmcu 不匹配导致编译失败或跑到错误入口 | `avr-objdump -d firmware.elf / grep -A10 __vector_1` | R06-004-attiny-porting-interrupt-S5-4674 |
| 快照 6（中断优先级与响应） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | WDTCSR（看门狗中断/复位） | EICRA /= (1 &lt;&lt; ISC01) | avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R06-004-attiny-porting-interrupt-S6-8581 |
| 快照 7（中断优先级与响应） | ATtiny85 PB2（SCK/SCL/INT0） | EICRA / EICRB（INT 触发沿配置，按型号） | EIMSK /= (1 &lt;&lt; INT0) | avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 常见） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R06-004-attiny-porting-interrupt-S7-6088 |
| 快照 8（中断优先级与响应） | ATtiny85 PB3（XTAL1/普通 IO） | EIMSK / EIFR（外部中断使能与标志清除） | PCICR /= (1 &lt;&lt; PCIE0) | 中断不进（EIMSK/PCICR/EA 未使能或触发沿写错） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R06-004-attiny-porting-interrupt-S8-3570 |
| 快照 9（中断优先级与响应） | ATtiny85 PB4（XTAL2/普通 IO） | PCICR / PCMSKx / PCIFR（引脚变化中断，按端口） | sei() / cli() | 中断反复进入（标志未清或触发沿为电平/抖动） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R06-004-attiny-porting-interrupt-S9-6809 |
| 快照 10（中断优先级与响应） | ATtiny85 PB5（RESET/普通 IO，fuse 可改） | TIMSK0/1/2 与 TIFR0/1/2（定时器中断使能与标志） | EIFR /= (1 &lt;&lt; INTF0)（写 1 清标志） | ISR 太长导致 millis()/串口丢字节 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R06-004-attiny-porting-interrupt-S10-9071 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI4 PRIO=10 GROUP=NVIC_0 LAT=28us FLAGS=0x18` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V752 |
| V2 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_1 LAT=36us FLAGS=0x35` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V720 |
| V3 | `IRQ=EXTI12 PRIO=14 GROUP=NVIC_3 LAT=28us FLAGS=0xF0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V087 |
| V4 | `IRQ=EXTI5 PRIO=8 GROUP=NVIC_3 LAT=47us FLAGS=0xEF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V853 |
| V5 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_2 LAT=29us FLAGS=0x05` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V232 |
| V6 | `IRQ=EXTI15 PRIO=7 GROUP=NVIC_0 LAT=37us FLAGS=0xCE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V969 |
| V7 | `IRQ=EXTI14 PRIO=9 GROUP=NVIC_0 LAT=13us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V288 |
| V8 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_2 LAT=27us FLAGS=0x91` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V967 |
| V9 | `IRQ=EXTI4 PRIO=3 GROUP=NVIC_2 LAT=49us FLAGS=0xF9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V674 |
| V10 | `IRQ=EXTI14 PRIO=5 GROUP=NVIC_0 LAT=12us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V350 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R06-004-attiny-porting-interrupt）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「全局中断屏蔽与临界区保护」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-attiny-porting-005.md)
- [上一轮同类速查表 R05](./r05-attiny-porting-004.md)
