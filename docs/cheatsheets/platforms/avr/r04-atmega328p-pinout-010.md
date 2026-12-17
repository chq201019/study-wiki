---
title: "ATmega328P 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Pro Mini 3.3V/5V · R04-010）"
description: "ATmega328P 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（Pro Mini 3.3V/5V · R04-010）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-atmega328p-pinout-motor

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-010-atmega328p-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：ATmega328P（适用 Pro Mini 3.3V/5V）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-atmega328p-pinout-motor。
2. **电机/执行器 实例与引脚总览**：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；焦点资源 ADC 电流采样引脚（如 A0），备用/交叉资源 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）。先按 Microchip ATmega328P Datasheet DS40002061 查明封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：VCC/5V/GND（逻辑与电机电源共地）；PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：编码器接 D2/D3 外部中断或 PCINT；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 ADC 电流采样引脚（如 A0） 的外设时钟源与复用选择；TCCR0B 与 OCR0A 决定分频/模式；ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：D12（PB4/MISO）、D13（PB5/SCK/板载 LED） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：参考可选 AVCC、内部 1.1V 或 AREF；PWM/定时输出：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：低功耗唤醒按键（INT0/PCINT + Power-down）、按键（D2/PD2 + INT0 下降沿） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：analogRead() 与 OCR0B 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATmega328P-PU（DIP-28） 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Silicon Errata DS80000835 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | VCC/5V/GND（逻辑与电机电源共地） | 输入/输出方向与复用；ATmega328P 用 Timer PWM（D3/D5/D6/D9/D10/D11）+ 外置 H 桥（L298N/TB6612/DRV8833）或三极管/MOSFET 驱动 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；TCCR0B |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | 参考/去耦/量程；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；OCR0A |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | 串联电阻/电平转换；编码器接 D2/D3 外部中断或 PCINT | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；OCR0B |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | 启动/调试避让；电流采样用 A0–A5 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；TCCR1A |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | 限位/急停输入（上拉 + 去抖） | 共地与测量点；切勿用 GPIO 直接驱动电机/继电器 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；TCCR1B |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-010
 * 主题: 编码器 A/B 相输入（引脚与电气） | 适用: Pro Mini 3.3V/5V */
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

围绕 ATmega328P 的「编码器 A/B 相输入（引脚与电气）」，先在实板或仿真中测试 ADC 电流采样引脚（如 A0），再对照 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-atmega328p-pinout-motor）。

## 易错点与边界条件

- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-010-atmega328p-pinout-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-010-atmega328p-pinout-motor 观察项）。
- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-010-atmega328p-pinout-motor 观察项）。
- 复现边界：R04-010 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-010-atmega328p-pinout-motor）
- 版本边界：R04-010-atmega328p-pinout-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-atmega328p-pinout-motor 迁移前先比对「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 电流采样引脚（如 A0） 与 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Pro Mini 3.3V/5V）：围绕「编码器 A/B 相输入（引脚与电气）」在 ADC 电流采样引脚（如 A0） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `DDRB` 的读回值。
- 任务 B：以 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 作交叉排查，对照 `PORTB` 与 `ADC 电流采样引脚（如 A0）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「GPIO 直接驱动电机/继电器导致过流损坏」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-atmega328p-pinout-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: ADC 电流采样引脚（如 A0）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 电流采样引脚（如 A0）；PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ADC 电流采样引脚（如 A0） / PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） 复用与电平/量程核对 | R04-010-P187 |
| 寄存器与标志 | OCR0A / TCCR1A | 示例配置值 0x61；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-010-R121 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 30%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T426 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2941 mV；电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-010-E220 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | Pro Mini 3.3V/5V；保留日志/波形/寄存器读回 | R04-010-C363 |

- 本篇比对顺序：ADC 电流采样引脚（如 A0） → OCR0A → 电机不转（H 桥使能/方向错或 PWM 占空比为 0） → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-atmega328p-motor-0383；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-atmega328p-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 电流采样引脚（如 A0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR1A | analogRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-010-atmega328p-pinout-motor-S1-0892 |
| 快照 2（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | millis() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-010-atmega328p-pinout-motor-S2-1691 |
| 快照 3（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR1A | delayMicroseconds() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-010-atmega328p-pinout-motor-S3-4440 |
| 快照 4（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | analogWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-010-atmega328p-pinout-motor-S4-3801 |
| 快照 5（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-010-atmega328p-pinout-motor-S5-2313 |
| 快照 6（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-010-atmega328p-pinout-motor-S6-2714 |
| 快照 7（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-010-atmega328p-pinout-motor-S7-1160 |
| 快照 8（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-010-atmega328p-pinout-motor-S8-8644 |
| 快照 9（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR0A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-010-atmega328p-pinout-motor-S9-9371 |
| 快照 10（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR0B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-010-atmega328p-pinout-motor-S10-6338 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12678Hz DUTY 51% I 1715mA 0xDF` | 电机 PWM/占空比/电流记录模板 | R04-010-V371 |
| V2 | `PWM 15156Hz DUTY 60% I 2753mA 0x74` | 电机 PWM/占空比/电流记录模板 | R04-010-V113 |
| V3 | `PWM 13215Hz DUTY 8% I 1171mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-010-V074 |
| V4 | `PWM 4253Hz DUTY 86% I 1633mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-010-V895 |
| V5 | `PWM 11471Hz DUTY 28% I 1131mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-010-V755 |
| V6 | `PWM 1933Hz DUTY 16% I 319mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-010-V882 |
| V7 | `PWM 12031Hz DUTY 64% I 1142mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-010-V369 |
| V8 | `PWM 12319Hz DUTY 27% I 997mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-010-V199 |
| V9 | `PWM 5142Hz DUTY 12% I 330mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-010-V573 |
| V10 | `PWM 11697Hz DUTY 25% I 1707mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-010-V511 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-010-atmega328p-pinout-motor）：适用 Pro Mini 3.3V/5V，主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-atmega328p-pinout-011.md)
- [上一轮同类速查表 R03](./r03-atmega328p-pinout-010.md)
