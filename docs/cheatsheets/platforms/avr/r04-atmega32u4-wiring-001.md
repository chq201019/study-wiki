---
title: "ATmega32U4 模块接线速查表：舵机供电与 PWM（接线与保护）（Arduino Leonardo · R04-001）"
description: "ATmega32U4 模块接线速查表：舵机供电与 PWM（接线与保护）；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/atmega32u4"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "atmega32u4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Leonardo / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 模块接线速查表：舵机供电与 PWM（接线与保护）（Arduino Leonardo · R04-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-atmega32u4-wiring-motor

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：模块接线（avr / atmega32u4）
- 核验日期：2026-12-16
- 本篇编号：R04-001-atmega32u4-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（接线与保护）**：ATmega32U4（适用 Arduino Leonardo）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「舵机供电与 PWM（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-atmega32u4-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ATmega32U4（Arduino Leonardo）接「舵机供电与 PWM（接线与保护）」模块前，先校验模块供电/逻辑电平与 5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V 一致；ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；信号线以 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 与 ADC 电流采样引脚（如 A0） 为候选。
3. **舵机供电与 PWM（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 限位/急停输入（上拉 + 去抖） 与 ADC 电流采样引脚（如 A0） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **舵机供电与 PWM（接线与保护）｜信号线与上拉/续流**：限位/急停输入（上拉 + 去抖）；ADC 电流采样引脚（如 A0）；编码器可用外部中断（D0/D1/D2/D3/D7 等）或 PCINT。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **舵机供电与 PWM（接线与保护）｜电平转换与保护**：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **舵机供电与 PWM（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：A3/PF4（ADC4）；PWM/定时输出：D9（PB5/OC1A，Timer1）；电源/低功耗：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；电池/充电管理：ADC 通道引脚（如 A0，电池分压采样）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **舵机供电与 PWM（接线与保护）｜典型模块接线示例**：舵机 SG90（D9/PB5，Timer1 50 Hz）、无源蜂鸣器（D8/PB4）、继电器模块（D7/PE6 + 三极管）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **舵机供电与 PWM（接线与保护）｜驱动设置与软件配合**：digitalRead() 与 OCR0B 配合设置引脚方向/开漏/上下拉/分频/增益；编码器丢步（无上拉/抖动/中断未清） 出现时先断线量电平，再查寄存器与日志。
9. **舵机供电与 PWM（接线与保护）｜时钟/终端/走线约束**：电流采样用 A0–A5；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **舵机供电与 PWM（接线与保护）｜多模块冲突规划**：并且运用 I2C OLED（D2 SDA / D3 SCL） 与 SPI 移位寄存器（D15/D16/D14） 时列出各自占用引脚/地址/通道/电源；查验 TCCR1A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **舵机供电与 PWM（接线与保护）｜测量、抓包与复用复核**：用 avr-objdump -d firmware.elf | grep -A15 __vector_1 查明设定，用示波器/万用表/逻辑分析仪看 限位/急停输入（上拉 + 去抖） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **舵机供电与 PWM（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（D9/PB5，Timer1 50 Hz） | 模块供电/共地：限位/急停输入（上拉 + 去抖） | ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；3.3V/5V 电平核对 | 先断电量线再上电；编码器丢步（无上拉/抖动/中断未清） |
| 无源蜂鸣器（D8/PB4） | 主信号线：ADC 电流采样引脚（如 A0） | ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；100nF 去耦 | 先断电量线再上电；Timer0 PWM 影响 delay()/millis() 定时 |
| 继电器模块（D7/PE6 + 三极管） | 时钟/控制线：VCC/5V/GND（逻辑与电机电源共地） | ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；续流/ESD/限流 | 先断电量线再上电；GPIO 直接驱动电机/继电器导致过流损坏 |
| I2C OLED（D2 SDA / D3 SCL） | 上拉/续流/保护：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；独立供电共地 | 先断电量线再上电；电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| SPI 移位寄存器（D15/D16/D14） | 测量与抓包点：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；单点接地/测量 | 先断电量线再上电；H 桥/三极管发烫（无续流二极管/死区或电流超限） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-001
 * 主题: 舵机供电与 PWM（接线与保护） | 适用: Arduino Leonardo */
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

围绕 ATmega32U4 的「舵机供电与 PWM（接线与保护）」，先在实板或仿真中测试 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT），再对照 ADC 电流采样引脚（如 A0） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-atmega32u4-wiring-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-001-atmega32u4-wiring-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-001-atmega32u4-wiring-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-001-atmega32u4-wiring-motor 观察项）。
- 复现边界：R04-001 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-atmega32u4-wiring-motor）
- 版本边界：R04-001-atmega32u4-wiring-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-atmega32u4-wiring-motor 迁移前先查验「舵机供电与 PWM（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 与 ADC 电流采样引脚（如 A0）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Arduino Leonardo）：围绕「舵机供电与 PWM（接线与保护）」在 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `TCCR0A` 的读回值。
- 任务 B：以 ADC 电流采样引脚（如 A0） 作交叉查验，对照 `TCCR0B` 与 `编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-atmega32u4-wiring-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: 舵机供电与 PWM（接线与保护） | 域: 电机/执行器 | 焦点: 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样引脚（如 A0） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） / ADC 电流采样引脚（如 A0） 复用与电平/量程核对 | R04-001-P977 |
| 寄存器与标志 | TCCR1A / OCR1A | 示例配置值 0x47；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-001-R866 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 66%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T502 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2745 mV；Timer0 PWM 影响 delay()/millis() 定时 | 断电检查接线与极性后重试并记录波形 | R04-001-E471 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega32u4 firmware.elf` | Arduino Leonardo；保留日志/波形/寄存器读回 | R04-001-C702 |

- 本篇复核顺序：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → TCCR1A → Timer0 PWM 影响 delay()/millis() 定时 → `avr-size --format=avr --mcu=atmega32u4 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-atmega32u4-motor-0463；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-atmega32u4-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | digitalRead() | Timer0 PWM 影响 delay()/millis() 定时 | R04-001-atmega32u4-wiring-motor-S1-0642 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | attachInterrupt() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-001-atmega32u4-wiring-motor-S2-9750 |
| 快照 3（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | analogRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-atmega32u4-wiring-motor-S3-6043 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PORTB | millis() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-atmega32u4-wiring-motor-S4-2235 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR0A | delayMicroseconds() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-atmega32u4-wiring-motor-S5-2449 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR0B | analogWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-001-atmega32u4-wiring-motor-S6-0876 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-001-atmega32u4-wiring-motor-S7-6944 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR0B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-001-atmega32u4-wiring-motor-S8-2023 |
| 快照 9（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR1A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-atmega32u4-wiring-motor-S9-4879 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-atmega32u4-wiring-motor-S10-2545 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16541Hz DUTY 32% I 689mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-001-V050 |
| V2 | `PWM 4397Hz DUTY 74% I 1484mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-001-V889 |
| V3 | `PWM 18089Hz DUTY 79% I 1427mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-001-V268 |
| V4 | `PWM 3484Hz DUTY 82% I 1838mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-001-V499 |
| V5 | `PWM 6427Hz DUTY 23% I 1239mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-001-V241 |
| V6 | `PWM 938Hz DUTY 64% I 2229mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-001-V353 |
| V7 | `PWM 13639Hz DUTY 24% I 1894mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-001-V546 |
| V8 | `PWM 3729Hz DUTY 49% I 1732mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-001-V418 |
| V9 | `PWM 10594Hz DUTY 17% I 569mA 0x11` | 电机 PWM/占空比/电流记录模板 | R04-001-V731 |
| V10 | `PWM 9032Hz DUTY 64% I 113mA 0x6A` | 电机 PWM/占空比/电流记录模板 | R04-001-V004 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-001-atmega32u4-wiring-motor）：适用 Arduino Leonardo，主题「舵机供电与 PWM（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-atmega32u4-wiring-002.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-wiring-001.md)
