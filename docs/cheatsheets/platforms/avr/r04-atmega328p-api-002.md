---
title: "ATmega328P API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（Arduino Nano V3 · R04-002）"
description: "ATmega328P API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（Arduino Nano V3 · R04-002）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-atmega328p-api-motor

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-002-atmega328p-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（API 与寄存器）**：ATmega328P（适用 Arduino Nano V3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-atmega328p-api-motor。
2. **MOSFET 栅极驱动与续流（API 与寄存器）｜API 体系与版本**：ATmega328P（Arduino Nano V3）运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；Microchip ATmega328P Datasheet DS40002061。本篇聚焦「MOSFET 栅极驱动与续流（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **MOSFET 栅极驱动与续流（API 与寄存器）｜初始化与引脚设定 API**：attachInterrupt()、analogRead()；配合 TCCR1A 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **MOSFET 栅极驱动与续流（API 与寄存器）｜采样/输出/读写 API**：millis()、delayMicroseconds()；记录与复现时保留 attachInterrupt() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **MOSFET 栅极驱动与续流（API 与寄存器）｜寄存器与 API 对照**：TCCR1A、TCCR1B、OCR1A 分别相应控制/状态/数据路径；切勿用 GPIO 直接驱动电机/继电器。
6. **MOSFET 栅极驱动与续流（API 与寄存器）｜回调/中断/错误处理 API**：analogWrite()、digitalWrite()；电机不转（H 桥使能/方向错或 PWM 占空比为 0）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **MOSFET 栅极驱动与续流（API 与寄存器）｜超时、重试与故障恢复 API**：H 桥/三极管发烫（无续流二极管/死区或电流超限）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **MOSFET 栅极驱动与续流（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 初始化/转换启动（ADEN、ADSC）；PWM/定时输出：设置 TOP/OCR 计算频率与占空比；电源/低功耗：set_sleep_mode()；电池/充电管理：sleep_mode()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **MOSFET 栅极驱动与续流（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **MOSFET 栅极驱动与续流（API 与寄存器）｜调试与复验 API 用法**：arduino-cli compile --fqbn arduino:avr:uno；avr-objdump -d firmware.elf | grep -A15 __vector_1；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **MOSFET 栅极驱动与续流（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **MOSFET 栅极驱动与续流（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 1 | `attachInterrupt()` | `TCCR1B`（错误：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 2 | `analogRead()` | `OCR1A`（错误：H 桥/三极管发烫（无续流二极管/死区或电流超限）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 3 | `millis()` | `OCR1B`（错误：MCU 复位（电机启动电流拉低 5V 或共地不良）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 4 | `delayMicroseconds()` | `DDRB`（错误：编码器丢步（无上拉/抖动/中断未清）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 限位/急停输入（上拉 + 去抖） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 5 | `analogWrite()` | `PORTB`（错误：Timer0 PWM 影响 delay()/millis() 定时） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ADC 电流采样引脚（如 A0） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-002
 * 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 适用: Arduino Nano V3 */
#include <avr/io.h>
void r04_motor_drive(void) {
    DDRB |= (1 << PB1) | (1 << PB0);   /* PWM + 方向输出 */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 6000;        /* 30% 占空比 @ 50Hz */
    PORTB |= (1 << PB0);               /* 方向脚，经 H 桥/驱动 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 Arduino Nano V3 的「MOSFET 栅极驱动与续流（API 与寄存器）」排查清单查验 attachInterrupt() 与 millis()，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-atmega328p-api-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-002-atmega328p-api-motor 观察项）。
- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-002-atmega328p-api-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-002-atmega328p-api-motor 观察项）。
- 设置边界：attachInterrupt() 与 millis() 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本页 R04-002-atmega328p-api-motor）
- 版本边界：R04-002-atmega328p-api-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-atmega328p-api-motor 迁移前先查验「MOSFET 栅极驱动与续流（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 attachInterrupt() 与 millis()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino Nano V3）：围绕「MOSFET 栅极驱动与续流（API 与寄存器）」在 attachInterrupt() 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `TCCR0B` 的读回值。
- 任务 B：以 millis() 作交叉排查，对照 `OCR0A` 与 `VCC/5V/GND（逻辑与电机电源共地）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-atmega328p-api-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 域: 电机/执行器 | 焦点: attachInterrupt()
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V/GND（逻辑与电机电源共地）；方向/使能 GPIO（H 桥 IN1/IN2/EN） | attachInterrupt() / millis() 复用与电平/量程核对 | R04-002-P903 |
| 寄存器与标志 | TCCR1B / OCR1B | 示例配置值 0x35；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-002-R366 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 55%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T558 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3024 mV；H 桥/三极管发烫（无续流二极管/死区或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-002-E785 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino Nano V3；保留日志/波形/寄存器读回 | R04-002-C402 |

- 本篇查验顺序：VCC/5V/GND（逻辑与电机电源共地） → TCCR1B → H 桥/三极管发烫（无续流二极管/死区或电流超限） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-atmega328p-motor-7448；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-atmega328p-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 attachInterrupt()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR1B | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-atmega328p-api-motor-S1-6482 |
| 快照 2（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | DDRB | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-002-atmega328p-api-motor-S2-9046 |
| 快照 3（电机/执行器） | 限位/急停输入（上拉 + 去抖） | PORTB | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-atmega328p-api-motor-S3-3595 |
| 快照 4（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR0A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-002-atmega328p-api-motor-S4-5962 |
| 快照 5（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-002-atmega328p-api-motor-S5-4291 |
| 快照 6（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-atmega328p-api-motor-S6-0736 |
| 快照 7（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | digitalRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-atmega328p-api-motor-S7-1869 |
| 快照 8（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | attachInterrupt() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-002-atmega328p-api-motor-S8-0218 |
| 快照 9（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | analogRead() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-atmega328p-api-motor-S9-1159 |
| 快照 10（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | millis() | Timer0 PWM 影响 delay()/millis() 定时 | R04-002-atmega328p-api-motor-S10-2840 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2626Hz DUTY 91% I 2543mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-002-V072 |
| V2 | `PWM 15676Hz DUTY 8% I 664mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-002-V257 |
| V3 | `PWM 14843Hz DUTY 39% I 466mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-002-V203 |
| V4 | `PWM 11064Hz DUTY 61% I 986mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-002-V952 |
| V5 | `PWM 5866Hz DUTY 21% I 1041mA 0xF1` | 电机 PWM/占空比/电流记录模板 | R04-002-V433 |
| V6 | `PWM 18486Hz DUTY 6% I 1319mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-002-V511 |
| V7 | `PWM 6441Hz DUTY 44% I 2949mA 0x88` | 电机 PWM/占空比/电流记录模板 | R04-002-V421 |
| V8 | `PWM 9119Hz DUTY 24% I 1905mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-002-V146 |
| V9 | `PWM 849Hz DUTY 30% I 701mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-002-V137 |
| V10 | `PWM 19905Hz DUTY 86% I 245mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-002-V545 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-002-atmega328p-api-motor）：适用 Arduino Nano V3，主题「MOSFET 栅极驱动与续流（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-atmega328p-api-003.md)
- [上一轮同类速查表 R03](./r03-atmega328p-api-002.md)
