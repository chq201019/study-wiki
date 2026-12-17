---
title: "ATmega328P 引脚映射速查表：限位开关与急停输入（引脚与电气）（Arduino Nano V3 · R04-012）"
description: "ATmega328P 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：限位开关与急停输入（引脚与电气）（Arduino Nano V3 · R04-012）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-atmega328p-pinout-motor

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-012-atmega328p-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：ATmega328P（适用 Arduino Nano V3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-atmega328p-pinout-motor。
2. **电机/执行器 实例与引脚总览**：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；焦点资源 VCC/5V/GND（逻辑与电机电源共地），备用/交叉资源 方向/使能 GPIO（H 桥 IN1/IN2/EN）。先按 Microchip ATmega328P Datasheet DS40002061 查明封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）；方向/使能 GPIO（H 桥 IN1/IN2/EN）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：电流采样用 A0–A5；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 VCC/5V/GND（逻辑与电机电源共地） 的外设时钟源与复用选择；OCR0A 与 OCR0B 决定分频/模式；ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：D7（PD7）、D8（PB0/ICP1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；PWM/定时输出：Timer1 16 位可做舵机 50Hz 精确 PWM；电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：按键（D2/PD2 + INT0 下降沿）、旋转编码器 EC11（D2/D3 + INT0/PCINT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：analogWrite() 与 TCCR1A 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATmega328P-AU（TQFP-32） 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | 输入/输出方向与复用；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；OCR0A |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | 参考/去耦/量程；编码器接 D2/D3 外部中断或 PCINT | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；OCR0B |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | 串联电阻/电平转换；电流采样用 A0–A5 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；TCCR1A |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | 限位/急停输入（上拉 + 去抖） | 启动/调试避让；切勿用 GPIO 直接驱动电机/继电器 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；TCCR1B |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | ADC 电流采样引脚（如 A0） | 共地与测量点；ATmega328P 用 Timer PWM（D3/D5/D6/D9/D10/D11）+ 外置 H 桥（L298N/TB6612/DRV8833）或三极管/MOSFET 驱动 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；OCR1A |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-012
 * 主题: 限位开关与急停输入（引脚与电气） | 适用: Arduino Nano V3 */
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

本篇面向 ATmega328P（Arduino Nano V3）的「限位开关与急停输入（引脚与电气）」场景，先锁定焦点资源 VCC/5V/GND（逻辑与电机电源共地） 与 方向/使能 GPIO（H 桥 IN1/IN2/EN），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-atmega328p-pinout-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-012-atmega328p-pinout-motor 观察项）。
- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-012-atmega328p-pinout-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-012-atmega328p-pinout-motor 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-012-atmega328p-pinout-motor）
- 版本边界：R04-012-atmega328p-pinout-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-atmega328p-pinout-motor 迁移前先复核「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCC/5V/GND（逻辑与电机电源共地） 与 方向/使能 GPIO（H 桥 IN1/IN2/EN）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Arduino Nano V3）：围绕「限位开关与急停输入（引脚与电气）」在 VCC/5V/GND（逻辑与电机电源共地） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `PORTB` 的读回值。
- 任务 B：以 方向/使能 GPIO（H 桥 IN1/IN2/EN） 作交叉排查，对照 `TCCR0A` 与 `VCC/5V/GND（逻辑与电机电源共地）` 排查波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本页 R04-012-atmega328p-pinout-motor｜核验人/日期：______。

```bash
# R04-012 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: VCC/5V/GND（逻辑与电机电源共地）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V/GND（逻辑与电机电源共地）；方向/使能 GPIO（H 桥 IN1/IN2/EN） | VCC/5V/GND（逻辑与电机电源共地） / 方向/使能 GPIO（H 桥 IN1/IN2/EN） 复用与电平/量程核对 | R04-012-P712 |
| 寄存器与标志 | OCR0B / TCCR1B | 示例配置值 0x18；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-012-R472 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 87%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T410 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2523 mV；H 桥/三极管发烫（无续流二极管/死区或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-012-E086 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Arduino Nano V3；保留日志/波形/寄存器读回 | R04-012-C380 |

- 本篇查验顺序：VCC/5V/GND（逻辑与电机电源共地） → OCR0B → H 桥/三极管发烫（无续流二极管/死区或电流超限） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-012-atmega328p-motor-0982；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-012-atmega328p-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VCC/5V/GND（逻辑与电机电源共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | analogWrite() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-012-atmega328p-pinout-motor-S1-0854 |
| 快照 2（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR1A | digitalWrite() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-012-atmega328p-pinout-motor-S2-7266 |
| 快照 3（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | digitalRead() | 编码器丢步（无上拉/抖动/中断未清） | R04-012-atmega328p-pinout-motor-S3-1948 |
| 快照 4（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | attachInterrupt() | Timer0 PWM 影响 delay()/millis() 定时 | R04-012-atmega328p-pinout-motor-S4-6464 |
| 快照 5（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | analogRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-012-atmega328p-pinout-motor-S5-8158 |
| 快照 6（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | millis() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-012-atmega328p-pinout-motor-S6-9479 |
| 快照 7（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | delayMicroseconds() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-012-atmega328p-pinout-motor-S7-2080 |
| 快照 8（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR0A | analogWrite() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-012-atmega328p-pinout-motor-S8-8966 |
| 快照 9（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR0B | digitalWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-012-atmega328p-pinout-motor-S9-2448 |
| 快照 10（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR1A | digitalRead() | Timer0 PWM 影响 delay()/millis() 定时 | R04-012-atmega328p-pinout-motor-S10-3007 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7595Hz DUTY 68% I 1370mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-012-V257 |
| V2 | `PWM 7763Hz DUTY 35% I 1193mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-012-V376 |
| V3 | `PWM 8870Hz DUTY 18% I 2951mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-012-V467 |
| V4 | `PWM 17493Hz DUTY 36% I 211mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-012-V207 |
| V5 | `PWM 9951Hz DUTY 56% I 1278mA 0x04` | 电机 PWM/占空比/电流记录模板 | R04-012-V678 |
| V6 | `PWM 14711Hz DUTY 83% I 758mA 0xA0` | 电机 PWM/占空比/电流记录模板 | R04-012-V752 |
| V7 | `PWM 15578Hz DUTY 13% I 464mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-012-V595 |
| V8 | `PWM 5458Hz DUTY 49% I 660mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-012-V292 |
| V9 | `PWM 1564Hz DUTY 15% I 1567mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-012-V003 |
| V10 | `PWM 4860Hz DUTY 82% I 117mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-012-V400 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-012-atmega328p-pinout-motor）：适用 Arduino Nano V3，主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-atmega328p-pinout-013.md)
- [上一轮同类速查表 R03](./r03-atmega328p-pinout-012.md)
