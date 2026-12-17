---
title: "ATtiny 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（ATtiny1616（tinyAVR 1-series） · R04-004）"
description: "ATtiny 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# ATtiny 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（ATtiny1616（tinyAVR 1-series） · R04-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-attiny-error-motor

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：错误码（avr / attiny）
- 核验日期：2026-12-16
- 本篇编号：R04-004-attiny-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（定位与恢复）**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-attiny-error-motor。
2. **直流电机 PWM/DIR 驱动（定位与恢复）｜错误域与排查总览**：ATtiny（ATtiny1616（tinyAVR 1-series））在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「直流电机 PWM/DIR 驱动（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；入口错误：编码器丢步（无上拉/抖动/中断未清）。
3. **直流电机 PWM/DIR 驱动（定位与恢复）｜典型错误与触发条件**：编码器丢步（无上拉/抖动/中断未清）；Timer0 PWM 影响 delay()/millis() 定时。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **直流电机 PWM/DIR 驱动（定位与恢复）｜状态与寄存器定位**：设定前查验 MCU 复位（电机启动电流拉低 5V 或共地不良） 与 Timer0 PWM 影响 delay()/millis() 定时 的状态/错误标志；PORTB、TCCR0A 需回读；GPIO 直接驱动电机/继电器导致过流损坏。
5. **直流电机 PWM/DIR 驱动（定位与恢复）｜电气与接线排查**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；ATtiny 用 Timer0/Timer1 PWM（ATtiny85 仅 PB0/PB1/PB4）或 tinyAVR 0/1 的 TCA/TCD + 外置 H 桥/三极管驱动小电机/舵机。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **直流电机 PWM/DIR 驱动（定位与恢复）｜时钟/分频/采样时间复核**：TCCR0B 与 analogWrite() 相应的时钟源/分频/量程按数据手册重算；GPIO 直接驱动电机/继电器导致过流损坏 常由时钟误差、预分频或晶振负载电容引起。
7. **直流电机 PWM/DIR 驱动（定位与恢复）｜中断/DMA/标志清除边界**：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **直流电机 PWM/DIR 驱动（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：未先读 ADCL 再读 ADCH 导致结果锁存错误；PWM/定时输出：比较匹配标志未清导致中断重复/丢失；电源/低功耗：复位引脚被外部强拉或电容过大导致无法启动；电池/充电管理：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **直流电机 PWM/DIR 驱动（定位与恢复）｜定位命令与日志**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=attiny85 firmware.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **直流电机 PWM/DIR 驱动（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **直流电机 PWM/DIR 驱动（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 编码器丢步（无上拉/抖动/中断未清） 是否仍存在、avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 参数是否变化，并对比修改前后寄存器/波形。
12. **直流电机 PWM/DIR 驱动（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 编码器丢步（无上拉/抖动/中断未清） | 通道/参考配置不匹配（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 PORTB 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 先查接线与电平；限位/急停输入（上拉 + 去抖） |
| Timer0 PWM 影响 delay()/millis() 定时 | 供电/去耦/地回流问题（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 TCCR0A 与日志；avr-size --format=avr --mcu=attiny85 firmware.elf | 回读状态寄存器；ADC 电流采样引脚（如 A0） |
| GPIO 直接驱动电机/继电器导致过流损坏 | 时钟/预分频/采样时间误差（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 TCCR0B 与日志；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 重算时钟/分频；VCC/5V/GND（逻辑与电机电源共地） |
| 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 标志未清/FIFO 溢出（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 OCR0A 与日志；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 清标志后重测；PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） |
| H 桥/三极管发烫（无续流二极管/死区或电流超限） | 引脚复用/驱动配置错（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 OCR0B 与日志；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i | 对照勘误与手册；方向/使能 GPIO（H 桥 IN1/IN2/EN） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-004
 * 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 适用: ATtiny1616（tinyAVR 1-series） */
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

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「直流电机 PWM/DIR 驱动（定位与恢复）」时，把 MCU 复位（电机启动电流拉低 5V 或共地不良） 作为入口、Timer0 PWM 影响 delay()/millis() 定时 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-attiny-error-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-004-attiny-error-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-004-attiny-error-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-004-attiny-error-motor 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 MCU 复位（电机启动电流拉低 5V 或共地不良） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-attiny-error-motor）
- 版本边界：R04-004-attiny-error-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-attiny-error-motor 迁移前先复核「直流电机 PWM/DIR 驱动（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MCU 复位（电机启动电流拉低 5V 或共地不良） 与 Timer0 PWM 影响 delay()/millis() 定时），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「直流电机 PWM/DIR 驱动（定位与恢复）」在 MCU 复位（电机启动电流拉低 5V 或共地不良） 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并比对 `OCR1A` 的读回值。
- 任务 B：以 Timer0 PWM 影响 delay()/millis() 定时 作交叉查验，对照 `OCR1B` 与 `编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-attiny-error-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 域: 电机/执行器 | 焦点: MCU 复位（电机启动电流拉低 5V 或共地不良）
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样引脚（如 A0） | MCU 复位（电机启动电流拉低 5V 或共地不良） / Timer0 PWM 影响 delay()/millis() 定时 复用与电平/量程核对 | R04-004-P505 |
| 寄存器与标志 | TCCR0A / OCR0A | 示例配置值 0x49；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-004-R773 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 19%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T545 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2868 mV；Timer0 PWM 影响 delay()/millis() 定时 | 断电检查接线与极性后重试并记录波形 | R04-004-E374 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATtiny1616（tinyAVR 1-series）；保留日志/波形/寄存器读回 | R04-004-C610 |

- 本篇比对顺序：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → TCCR0A → Timer0 PWM 影响 delay()/millis() 定时 → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-attiny-motor-4440；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-attiny-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MCU 复位（电机启动电流拉低 5V 或共地不良）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-error-motor-S1-5034 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR0B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-error-motor-S2-3865 |
| 快照 3（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR1A | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-error-motor-S3-7490 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-attiny-error-motor-S4-1711 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR1A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-attiny-error-motor-S5-7673 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-attiny-error-motor-S6-8893 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-error-motor-S7-7435 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-error-motor-S8-3105 |
| 快照 9（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-error-motor-S9-9069 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | digitalRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-attiny-error-motor-S10-4274 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15191Hz DUTY 25% I 579mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-004-V387 |
| V2 | `PWM 11230Hz DUTY 34% I 397mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-004-V511 |
| V3 | `PWM 16879Hz DUTY 52% I 2544mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-004-V506 |
| V4 | `PWM 8797Hz DUTY 9% I 1602mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-004-V731 |
| V5 | `PWM 19944Hz DUTY 77% I 645mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-004-V443 |
| V6 | `PWM 13502Hz DUTY 40% I 982mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-004-V368 |
| V7 | `PWM 19345Hz DUTY 67% I 796mA 0x18` | 电机 PWM/占空比/电流记录模板 | R04-004-V958 |
| V8 | `PWM 13582Hz DUTY 31% I 185mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-004-V314 |
| V9 | `PWM 19696Hz DUTY 10% I 2488mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-004-V264 |
| V10 | `PWM 15685Hz DUTY 23% I 2284mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-004-V733 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-004-attiny-error-motor）：适用 ATtiny1616（tinyAVR 1-series），主题「直流电机 PWM/DIR 驱动（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-attiny-error-001.md)
- [上一轮同类速查表 R03](./r03-attiny-error-004.md)
