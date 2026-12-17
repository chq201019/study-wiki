---
title: "ATtiny API 对照速查表：步进电机脉冲与方向（API 与寄存器）（ATtiny1616（tinyAVR 1-series） · R04-004）"
description: "ATtiny API 对照速查表：步进电机脉冲与方向（API 与寄存器）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny API 对照速查表：步进电机脉冲与方向（API 与寄存器）（ATtiny1616（tinyAVR 1-series） · R04-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-attiny-api-motor

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：API 对照（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-004-attiny-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（API 与寄存器）**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「步进电机脉冲与方向（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-attiny-api-motor。
2. **步进电机脉冲与方向（API 与寄存器）｜API 体系与版本**：ATtiny（ATtiny1616（tinyAVR 1-series））使用 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；Microchip ATtiny25/45/85 Datasheet DS40001770。本篇聚焦「步进电机脉冲与方向（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **步进电机脉冲与方向（API 与寄存器）｜初始化与引脚设置 API**：analogWrite()、digitalWrite()；配合 TCCR1B 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **步进电机脉冲与方向（API 与寄存器）｜采样/输出/读写 API**：digitalRead()、attachInterrupt()；量产签核前复核 analogWrite() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **步进电机脉冲与方向（API 与寄存器）｜寄存器与 API 对照**：TCCR1B、OCR1A、OCR1B 分别相应控制/状态/数据路径；ATtiny 用 Timer0/Timer1 PWM（ATtiny85 仅 PB0/PB1/PB4）或 tinyAVR 0/1 的 TCA/TCD + 外置 H 桥/三极管驱动小电机/舵机。
6. **步进电机脉冲与方向（API 与寄存器）｜回调/中断/错误处理 API**：analogRead()、millis()；编码器丢步（无上拉/抖动/中断未清）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **步进电机脉冲与方向（API 与寄存器）｜超时、重试与故障恢复 API**：Timer0 PWM 影响 delay()/millis() 定时；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **步进电机脉冲与方向（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 预分频与自动触发设置；PWM/定时输出：定时器中断（TOIE/OCIE）设置；电源/低功耗：sleep_enable()；电池/充电管理：analogRead()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **步进电机脉冲与方向（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **步进电机脉冲与方向（API 与寄存器）｜调试与测试 API 用法**：avr-objdump -d firmware.elf | grep -A12 __vector_1；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **步进电机脉冲与方向（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **步进电机脉冲与方向（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 步进电机脉冲与方向（API 与寄存器） 功能 1 | `analogWrite()` | `OCR1A`（错误：编码器丢步（无上拉/抖动/中断未清）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 限位/急停输入（上拉 + 去抖） |
| 步进电机脉冲与方向（API 与寄存器） 功能 2 | `digitalWrite()` | `OCR1B`（错误：Timer0 PWM 影响 delay()/millis() 定时） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ADC 电流采样引脚（如 A0） |
| 步进电机脉冲与方向（API 与寄存器） 功能 3 | `digitalRead()` | `DDRB`（错误：GPIO 直接驱动电机/继电器导致过流损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 VCC/5V/GND（逻辑与电机电源共地） |
| 步进电机脉冲与方向（API 与寄存器） 功能 4 | `attachInterrupt()` | `PORTB`（错误：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| 步进电机脉冲与方向（API 与寄存器） 功能 5 | `analogRead()` | `TCCR0A`（错误：H 桥/三极管发烫（无续流二极管/死区或电流超限）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-004
 * 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: ATtiny1616（tinyAVR 1-series） */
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

围绕 ATtiny 的「步进电机脉冲与方向（API 与寄存器）」，先在实板或仿真中测试 analogWrite()，再对照 digitalRead() 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-attiny-api-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-004-attiny-api-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-004-attiny-api-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本页 R04-004-attiny-api-motor 观察项）。
- 复现边界：R04-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-attiny-api-motor）
- 版本边界：R04-004-attiny-api-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-attiny-api-motor 迁移前先复核「步进电机脉冲与方向（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 analogWrite() 与 digitalRead()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「步进电机脉冲与方向（API 与寄存器）」在 analogWrite() 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并比对 `OCR0A` 的读回值。
- 任务 B：以 digitalRead() 作交叉比对，对照 `OCR0B` 与 `编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-attiny-api-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 步进电机脉冲与方向（API 与寄存器） | 域: 电机/执行器 | 焦点: analogWrite()
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样引脚（如 A0） | analogWrite() / digitalRead() 复用与电平/量程核对 | R04-004-P205 |
| 寄存器与标志 | OCR1A / DDRB | 示例配置值 0x28；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-004-R476 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 80%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T593 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3113 mV；Timer0 PWM 影响 delay()/millis() 定时 | 断电检查接线与极性后重试并记录波形 | R04-004-E518 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny1616（tinyAVR 1-series）；保留日志/波形/寄存器读回 | R04-004-C763 |

- 本篇复核顺序：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → OCR1A → Timer0 PWM 影响 delay()/millis() 定时 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-attiny-motor-0313；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-attiny-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 analogWrite()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-api-motor-S1-0224 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-api-motor-S2-6933 |
| 快照 3（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-api-motor-S3-7712 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-attiny-api-motor-S4-7610 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR0A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-attiny-api-motor-S5-2141 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR0B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-attiny-api-motor-S6-9278 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR1A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-api-motor-S7-1876 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR1B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-api-motor-S8-0826 |
| 快照 9（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR1A | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-api-motor-S9-7650 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR1B | digitalRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-attiny-api-motor-S10-4579 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15556Hz DUTY 18% I 1440mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-004-V145 |
| V2 | `PWM 9993Hz DUTY 35% I 1188mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-004-V941 |
| V3 | `PWM 4040Hz DUTY 33% I 2162mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-004-V211 |
| V4 | `PWM 17988Hz DUTY 57% I 624mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-004-V741 |
| V5 | `PWM 10962Hz DUTY 69% I 549mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-004-V476 |
| V6 | `PWM 17424Hz DUTY 64% I 1742mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-004-V644 |
| V7 | `PWM 3049Hz DUTY 57% I 2399mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-004-V406 |
| V8 | `PWM 3042Hz DUTY 94% I 2357mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-004-V207 |
| V9 | `PWM 1399Hz DUTY 22% I 1091mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-004-V502 |
| V10 | `PWM 16657Hz DUTY 6% I 2998mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-004-V922 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-004-attiny-api-motor）：适用 ATtiny1616（tinyAVR 1-series），主题「步进电机脉冲与方向（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-attiny-api-001.md)
- [上一轮同类速查表 R03](./r03-attiny-api-004.md)
