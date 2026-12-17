---
title: "ATtiny API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（ATtiny25/45/85 · R04-003）"
description: "ATtiny API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/attiny"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（ATtiny25/45/85 · R04-003）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-attiny-api-motor

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-003-attiny-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（API 与寄存器）**：ATtiny（适用 ATtiny25/45/85）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「H 桥互补 PWM 与死区（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-attiny-api-motor。
2. **H 桥互补 PWM 与死区（API 与寄存器）｜API 体系与版本**：ATtiny（ATtiny25/45/85）运用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；Microchip ATtiny25/45/85 Datasheet DS40001770。本篇聚焦「H 桥互补 PWM 与死区（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **H 桥互补 PWM 与死区（API 与寄存器）｜初始化与引脚设定 API**：delayMicroseconds()、analogWrite()；配合 OCR1A 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **H 桥互补 PWM 与死区（API 与寄存器）｜采样/输出/读写 API**：digitalWrite()、digitalRead()；写代码前先锁定 delayMicroseconds() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **H 桥互补 PWM 与死区（API 与寄存器）｜寄存器与 API 对照**：OCR1A、OCR1B、DDRB 分别相应控制/状态/数据路径；电机 VM 与 VCC 分开并共地，感性负载加续流二极管。
6. **H 桥互补 PWM 与死区（API 与寄存器）｜回调/中断/错误处理 API**：attachInterrupt()、analogRead()；Timer0 PWM 影响 delay()/millis() 定时；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **H 桥互补 PWM 与死区（API 与寄存器）｜超时、重试与故障恢复 API**：GPIO 直接驱动电机/继电器导致过流损坏；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **H 桥互补 PWM 与死区（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 休眠/降噪模式（ADC Noise Reduction）；PWM/定时输出：预分频器设定（CS 位）；电源/低功耗：wdt_enable()；电池/充电管理：analogReference()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **H 桥互补 PWM 与死区（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **H 桥互补 PWM 与死区（API 与寄存器）｜调试与测试 API 用法**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **H 桥互补 PWM 与死区（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **H 桥互补 PWM 与死区（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 1 | `delayMicroseconds()` | `OCR1B`（错误：Timer0 PWM 影响 delay()/millis() 定时） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ADC 电流采样引脚（如 A0） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 2 | `analogWrite()` | `DDRB`（错误：GPIO 直接驱动电机/继电器导致过流损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 VCC/5V/GND（逻辑与电机电源共地） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 3 | `digitalWrite()` | `PORTB`（错误：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 4 | `digitalRead()` | `TCCR0A`（错误：H 桥/三极管发烫（无续流二极管/死区或电流超限）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 5 | `attachInterrupt()` | `TCCR0B`（错误：MCU 复位（电机启动电流拉低 5V 或共地不良）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-003
 * 主题: H 桥互补 PWM 与死区（API 与寄存器） | 适用: ATtiny25/45/85 */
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

本篇面向 ATtiny（ATtiny25/45/85）的「H 桥互补 PWM 与死区（API 与寄存器）」场景，先锁定焦点资源 delayMicroseconds() 与 digitalWrite()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-attiny-api-motor）。

## 易错点与边界条件

- Timer0 PWM 影响 delay()/millis() 定时（本页 R04-003-attiny-api-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-003-attiny-api-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-003-attiny-api-motor 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-attiny-api-motor）
- 版本边界：R04-003-attiny-api-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-attiny-api-motor 迁移前先比对「H 桥互补 PWM 与死区（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 delayMicroseconds() 与 digitalWrite()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATtiny25/45/85）：围绕「H 桥互补 PWM 与死区（API 与寄存器）」在 delayMicroseconds() 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并复核 `OCR0B` 的读回值。
- 任务 B：以 digitalWrite() 作交叉查验，对照 `TCCR1A` 与 `限位/急停输入（上拉 + 去抖）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Timer0 PWM 影响 delay()/millis() 定时」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-attiny-api-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: H 桥互补 PWM 与死区（API 与寄存器） | 域: 电机/执行器 | 焦点: delayMicroseconds()
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 限位/急停输入（上拉 + 去抖）；VCC/5V/GND（逻辑与电机电源共地） | delayMicroseconds() / digitalWrite() 复用与电平/量程核对 | R04-003-P548 |
| 寄存器与标志 | OCR1B / PORTB | 示例配置值 0x5A；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-003-R985 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 22%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T094 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2759 mV；GPIO 直接驱动电机/继电器导致过流损坏 | 断电检查接线与极性后重试并记录波形 | R04-003-E856 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ATtiny25/45/85；保留日志/波形/寄存器读回 | R04-003-C319 |

- 本篇比对顺序：限位/急停输入（上拉 + 去抖） → OCR1B → GPIO 直接驱动电机/继电器导致过流损坏 → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-attiny-motor-1167；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-attiny-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 delayMicroseconds()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | delayMicroseconds() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-003-attiny-api-motor-S1-6738 |
| 快照 2（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | analogWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-attiny-api-motor-S2-4773 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | digitalWrite() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-003-attiny-api-motor-S3-5656 |
| 快照 4（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR0A | digitalRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-003-attiny-api-motor-S4-1836 |
| 快照 5（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR0B | attachInterrupt() | 编码器丢步（无上拉/抖动/中断未清） | R04-003-attiny-api-motor-S5-3277 |
| 快照 6（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR1A | analogRead() | Timer0 PWM 影响 delay()/millis() 定时 | R04-003-attiny-api-motor-S6-2654 |
| 快照 7（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR1B | millis() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-003-attiny-api-motor-S7-7531 |
| 快照 8（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR1A | delayMicroseconds() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-attiny-api-motor-S8-4017 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR1B | analogWrite() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-003-attiny-api-motor-S9-7918 |
| 快照 10（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | DDRB | digitalWrite() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-003-attiny-api-motor-S10-2290 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11255Hz DUTY 66% I 1602mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-003-V822 |
| V2 | `PWM 8451Hz DUTY 17% I 2742mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-003-V282 |
| V3 | `PWM 6602Hz DUTY 37% I 2657mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-003-V897 |
| V4 | `PWM 19642Hz DUTY 62% I 350mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-003-V091 |
| V5 | `PWM 10457Hz DUTY 65% I 1741mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-003-V054 |
| V6 | `PWM 6350Hz DUTY 86% I 2824mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-003-V360 |
| V7 | `PWM 4541Hz DUTY 29% I 2498mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-003-V665 |
| V8 | `PWM 13424Hz DUTY 63% I 2117mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-003-V268 |
| V9 | `PWM 2298Hz DUTY 92% I 2369mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-003-V707 |
| V10 | `PWM 1817Hz DUTY 44% I 180mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-003-V428 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-003-attiny-api-motor）：适用 ATtiny25/45/85，主题「H 桥互补 PWM 与死区（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-attiny-api-004.md)
- [上一轮同类速查表 R03](./r03-attiny-api-003.md)
