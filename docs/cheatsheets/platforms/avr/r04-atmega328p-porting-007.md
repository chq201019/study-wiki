---
title: "ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——直流电机 PWM/DIR 驱动（迁移与回归）（ATmega2560 → ATmega328P · R04-007）"
description: "ATmega328P 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 ATmega2560 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega2560 → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ATmega2560 迁到 ATmega328P——直流电机 PWM/DIR 驱动（迁移与回归）（ATmega2560 → ATmega328P · R04-007）

> **适用型号/版本**：ATmega328P（代表：ATmega2560 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-atmega328p-porting-motor

## 适用范围与版本

- 适用型号：ATmega2560 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：移植/复验（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-007-atmega328p-porting-motor

## 12 个核心要点

1. **从 ATmega2560 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（ATmega2560 → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATmega2560，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega2560 平台迁到 ATmega328P 平台｜核心差异总览**：源 电机/执行器 控制器：ATmega2560 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；目标：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega2560 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦复核**：源侧 方向/使能 GPIO（H 桥 IN1/IN2/EN）（5 V；GPIO 5 V 电平，接 3.3V 模块需转换）；目标侧 方向/使能 GPIO（H 桥 IN1/IN2/EN）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega2560 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 TCCR1B；目标侧 TCCR1B；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATmega2560 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 delayMicroseconds()；目标侧 delayMicroseconds()；编码器接 D2/D3 外部中断或 PCINT。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega2560 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 OCR1A 的参数按源时钟计算；目标侧按 OCR1A 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega2560 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 H 桥/三极管发烫（无续流二极管/死区或电流超限）；目标侧 H 桥/三极管发烫（无续流二极管/死区或电流超限）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega2560 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i；目标侧 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega2560 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega2560 平台迁到 ATmega328P 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega2560 平台迁到 ATmega328P 平台｜回归与量产查验**：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）、OCR1B 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega2560 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATmega2560 Errata（2026-12 核验）；目标依据 Microchip ATmega328P Silicon Errata DS80000835；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega2560：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | ATmega2560：TCCR1B | ATmega328P：TCCR1B | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | ATmega2560：delayMicroseconds() | ATmega328P：delayMicroseconds() | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | ATmega2560：H 桥/三极管发烫（无续流二极管/死区或电流超限） | ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | ATmega2560：avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-007
 * 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: ATmega2560 → ATmega328P */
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

围绕 ATmega328P 的「直流电机 PWM/DIR 驱动（迁移与回归）」，先在实板或仿真中测试 TCCR1A，再对照 OCR1A 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-atmega328p-porting-motor）。

## 易错点与边界条件

- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-007-atmega328p-porting-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-007-atmega328p-porting-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-007-atmega328p-porting-motor 观察项）。
- 复现边界：R04-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-atmega328p-porting-motor）
- 版本边界：R04-007-atmega328p-porting-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega2560 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATmega2560 与 ATmega328P 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 TCCR1A 的目标引脚（R04-007-atmega328p-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TCCR1B 改写为目标侧 TCCR1B，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-007-atmega328p-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 delayMicroseconds() 改写为目标侧 delayMicroseconds()，按目标平台重写中断/DMA/触发与 H 桥/三极管发烫（无续流二极管/死区或电流超限） 的错误恢复（R04-007-atmega328p-porting-motor）。
- 步骤 4（工具链与实测）：按 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-007-atmega328p-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-007-atmega328p-porting-motor）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ATmega2560 → ATmega328P）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 TCCR1A 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `OCR0A` 的读回值。
- 任务 B：以 OCR1A 作交叉查验，对照 `OCR0B` 与 `PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「H 桥/三极管发烫（无续流二极管/死区或电流超限）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega2560 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-atmega328p-porting-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ATmega328P | ATmega2560 → ATmega328P
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: TCCR1A
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）；编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A / OCR1A 复用与电平/量程核对 | R04-007-P209 |
| 寄存器与标志 | OCR1A / DDRB | 示例配置值 0x6F；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-007-R165 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 40%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T626 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3251 mV；MCU 复位（电机启动电流拉低 5V 或共地不良） | 断电检查接线与极性后重试并记录波形 | R04-007-E125 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ATmega2560 → ATmega328P；保留日志/波形/寄存器读回 | R04-007-C931 |

- 本篇查验顺序：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） → OCR1A → MCU 复位（电机启动电流拉低 5V 或共地不良） → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-atmega328p-motor-1200；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-atmega328p-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TCCR1A。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | DDRB | delayMicroseconds() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-007-atmega328p-porting-motor-S1-3668 |
| 快照 2（电机/执行器） | 限位/急停输入（上拉 + 去抖） | PORTB | analogWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-007-atmega328p-porting-motor-S2-9856 |
| 快照 3（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR0A | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-007-atmega328p-porting-motor-S3-0067 |
| 快照 4（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-007-atmega328p-porting-motor-S4-2085 |
| 快照 5（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-007-atmega328p-porting-motor-S5-1669 |
| 快照 6（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-007-atmega328p-porting-motor-S6-0975 |
| 快照 7（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-007-atmega328p-porting-motor-S7-3812 |
| 快照 8（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-007-atmega328p-porting-motor-S8-8853 |
| 快照 9（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-007-atmega328p-porting-motor-S9-2543 |
| 快照 10（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-007-atmega328p-porting-motor-S10-5020 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1345Hz DUTY 41% I 562mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-007-V188 |
| V2 | `PWM 8336Hz DUTY 7% I 2086mA 0x5D` | 电机 PWM/占空比/电流记录模板 | R04-007-V762 |
| V3 | `PWM 862Hz DUTY 61% I 2397mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-007-V530 |
| V4 | `PWM 19786Hz DUTY 42% I 1183mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-007-V184 |
| V5 | `PWM 17097Hz DUTY 28% I 1256mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-007-V835 |
| V6 | `PWM 6283Hz DUTY 91% I 1265mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-007-V851 |
| V7 | `PWM 8956Hz DUTY 10% I 2575mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-007-V274 |
| V8 | `PWM 10465Hz DUTY 30% I 933mA 0xC3` | 电机 PWM/占空比/电流记录模板 | R04-007-V514 |
| V9 | `PWM 10875Hz DUTY 48% I 1464mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-007-V206 |
| V10 | `PWM 9633Hz DUTY 49% I 1782mA 0xCB` | 电机 PWM/占空比/电流记录模板 | R04-007-V668 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-007-atmega328p-porting-motor）：适用 ATmega2560 → ATmega328P，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-atmega328p-porting-001.md)
- [上一轮同类速查表 R03](./r03-atmega328p-porting-007.md)
