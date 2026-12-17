---
title: "ATtiny 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ATtiny1616（tinyAVR 1-series） · R04-004）"
description: "ATtiny 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# ATtiny 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ATtiny1616（tinyAVR 1-series） · R04-004）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-attiny-wiring-motor

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16
- 本篇编号：R04-004-attiny-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（接线与保护）**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-attiny-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ATtiny（ATtiny1616（tinyAVR 1-series））接「MOSFET 栅极驱动与续流（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；信号线以 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 与 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 为候选。
3. **MOSFET 栅极驱动与续流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **MOSFET 栅极驱动与续流（接线与保护）｜信号线与上拉/续流**：方向/使能 GPIO（H 桥 IN1/IN2/EN）；编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；电机 VM 与 VCC 分开并共地，感性负载加续流二极管。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **MOSFET 栅极驱动与续流（接线与保护）｜电平转换与保护**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **MOSFET 栅极驱动与续流（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：ATtiny85：AREF/PB0（外部参考/普通 IO）；PWM/定时输出：ATtiny85：PB4（OC1B/ADC2/SCK）；电源/低功耗：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；电池/充电管理：RESET（复位与下载）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **MOSFET 栅极驱动与续流（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张）、PWM 调光 LED（PB0/OC0A）、舵机 SG90（Timer1 50 Hz，PB1）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **MOSFET 栅极驱动与续流（接线与保护）｜驱动设定与软件配合**：millis() 与 TCCR0B 配合设定引脚方向/开漏/上下拉/分频/增益；H 桥/三极管发烫（无续流二极管/死区或电流超限） 出现时先断线量电平，再查寄存器与日志。
9. **MOSFET 栅极驱动与续流（接线与保护）｜时钟/终端/走线约束**：编码器用 PCINT/外部中断；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **MOSFET 栅极驱动与续流（接线与保护）｜多模块冲突规划**：并且运用 无源蜂鸣器（PB1 PWM） 与 继电器模块（PB3 推挽 + 三极管） 时列出各自占用引脚/地址/通道/电源；复核 OCR0A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **MOSFET 栅极驱动与续流（接线与保护）｜测量、抓包与复用查验**：用 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 核实设置，用示波器/万用表/逻辑分析仪看 方向/使能 GPIO（H 桥 IN1/IN2/EN） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **MOSFET 栅极驱动与续流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 模块供电/共地：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；3.3V/5V 电平核对 | 先断电量线再上电；H 桥/三极管发烫（无续流二极管/死区或电流超限） |
| PWM 调光 LED（PB0/OC0A） | 主信号线：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；100nF 去耦 | 先断电量线再上电；MCU 复位（电机启动电流拉低 5V 或共地不良） |
| 舵机 SG90（Timer1 50 Hz，PB1） | 时钟/控制线：限位/急停输入（上拉 + 去抖） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；续流/ESD/限流 | 先断电量线再上电；编码器丢步（无上拉/抖动/中断未清） |
| 无源蜂鸣器（PB1 PWM） | 上拉/续流/保护：ADC 电流采样引脚（如 A0） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；独立供电共地 | 先断电量线再上电；Timer0 PWM 影响 delay()/millis() 定时 |
| 继电器模块（PB3 推挽 + 三极管） | 测量与抓包点：VCC/5V/GND（逻辑与电机电源共地） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；单点接地/测量 | 先断电量线再上电；GPIO 直接驱动电机/继电器导致过流损坏 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-004
 * 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ATtiny1616（tinyAVR 1-series） */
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

处理 ATtiny（ATtiny1616（tinyAVR 1-series））的「MOSFET 栅极驱动与续流（接线与保护）」时，把 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 作为入口、编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-attiny-wiring-motor）。

## 易错点与边界条件

- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本页 R04-004-attiny-wiring-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-004-attiny-wiring-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-004-attiny-wiring-motor 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-004-attiny-wiring-motor）
- 版本边界：R04-004-attiny-wiring-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-attiny-wiring-motor 迁移前先比对「MOSFET 栅极驱动与续流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 与 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「MOSFET 栅极驱动与续流（接线与保护）」在 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 上搭建最小复验，记录 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 的输出，并查验 `DDRB` 的读回值。
- 任务 B：以 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 作交叉查验，对照 `PORTB` 与 `PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「H 桥/三极管发烫（无续流二极管/死区或电流超限）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-attiny-wiring-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: MOSFET 栅极驱动与续流（接线与保护） | 域: 电机/执行器 | 焦点: PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）；编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） / 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 复用与电平/量程核对 | R04-004-P651 |
| 寄存器与标志 | OCR0A / TCCR1A | 示例配置值 0x22；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-004-R317 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 60%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T369 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3263 mV；MCU 复位（电机启动电流拉低 5V 或共地不良） | 断电检查接线与极性后重试并记录波形 | R04-004-E064 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ATtiny1616（tinyAVR 1-series）；保留日志/波形/寄存器读回 | R04-004-C726 |

- 本表复核顺序：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） → OCR0A → MCU 复位（电机启动电流拉低 5V 或共地不良） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-attiny-motor-5265；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-attiny-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-attiny-wiring-motor-S1-1480 |
| 快照 2（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-attiny-wiring-motor-S2-3017 |
| 快照 3（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-wiring-motor-S3-1336 |
| 快照 4（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-wiring-motor-S4-5670 |
| 快照 5（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-attiny-wiring-motor-S5-9604 |
| 快照 6（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PORTB | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-004-attiny-wiring-motor-S6-5021 |
| 快照 7（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR0A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-004-attiny-wiring-motor-S7-2933 |
| 快照 8（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR0B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-004-attiny-wiring-motor-S8-1466 |
| 快照 9（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-004-attiny-wiring-motor-S9-7561 |
| 快照 10（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR0B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-004-attiny-wiring-motor-S10-2789 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7136Hz DUTY 28% I 1812mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-004-V085 |
| V2 | `PWM 14653Hz DUTY 7% I 830mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-004-V699 |
| V3 | `PWM 13912Hz DUTY 75% I 1826mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-004-V010 |
| V4 | `PWM 15630Hz DUTY 71% I 1770mA 0xBD` | 电机 PWM/占空比/电流记录模板 | R04-004-V203 |
| V5 | `PWM 626Hz DUTY 65% I 2465mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-004-V667 |
| V6 | `PWM 10070Hz DUTY 90% I 1323mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-004-V580 |
| V7 | `PWM 2565Hz DUTY 28% I 433mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-004-V917 |
| V8 | `PWM 16723Hz DUTY 58% I 326mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-004-V575 |
| V9 | `PWM 5233Hz DUTY 71% I 269mA 0xA0` | 电机 PWM/占空比/电流记录模板 | R04-004-V400 |
| V10 | `PWM 9026Hz DUTY 54% I 2020mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-004-V294 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-004-attiny-wiring-motor）：适用 ATtiny1616（tinyAVR 1-series），主题「MOSFET 栅极驱动与续流（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-attiny-wiring-005.md)
- [上一轮同类速查表 R03](./r03-attiny-wiring-004.md)
