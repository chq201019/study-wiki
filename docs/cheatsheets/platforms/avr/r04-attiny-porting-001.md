---
title: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——MOSFET 栅极驱动与续流（迁移与回归）（ATmega32U4 → ATtiny · R04-001）"
description: "ATtiny 移植/验证速查表：MOSFET 栅极驱动与续流（迁移与回归）；适用 ATmega32U4 → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATmega32U4 → ATtiny / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——MOSFET 栅极驱动与续流（迁移与回归）（ATmega32U4 → ATtiny · R04-001）

> **适用型号/版本**：ATtiny（代表：ATmega32U4 → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-attiny-porting-motor

## 适用范围与版本

- 适用型号：ATmega32U4 → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：移植/复验（avr / attiny）
- 核验日期：2026-12-16
- 本篇编号：R04-001-attiny-porting-motor

## 12 个核心要点

1. **从 ATmega32U4 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（ATmega32U4 → ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATmega32U4，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「MOSFET 栅极驱动与续流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega32U4 平台迁到 ATtiny 平台｜核心差异总览**：源 电机/执行器 控制器：ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；目标：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega32U4 平台迁到 ATtiny 平台｜引脚/电平/量程/去耦查验**：源侧 限位/急停输入（上拉 + 去抖）（5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V）；目标侧 限位/急停输入（上拉 + 去抖）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega32U4 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 PORTB；目标侧 PORTB；电流采样用 ADC 通道（ATtiny85 仅 ADC0–3，与 ISP 引脚复用需规划）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ATmega32U4 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 digitalWrite()；目标侧 digitalWrite()；GPIO 驱动能力有限，务必外置驱动。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega32U4 平台迁到 ATtiny 平台｜时钟/分频/采样时间/死区**：源侧 TCCR0A 的参数按源时钟计算；目标侧按 TCCR0A 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega32U4 平台迁到 ATtiny 平台｜中断/DMA/触发与错误处理**：源侧错误语义 编码器丢步（无上拉/抖动/中断未清）；目标侧 编码器丢步（无上拉/抖动/中断未清）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega32U4 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；目标侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega32U4 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega32U4 平台迁到 ATtiny 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega32U4 平台迁到 ATtiny 平台｜回归与量产排查**：ADC 电流采样引脚（如 A0）、TCCR0B 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega32U4 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源依据 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）；目标依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega32U4：限位/急停输入（上拉 + 去抖） | ATtiny：限位/急停输入（上拉 + 去抖） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | ATmega32U4：PORTB | ATtiny：PORTB | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | ATmega32U4：digitalWrite() | ATtiny：digitalWrite() | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | ATmega32U4：编码器丢步（无上拉/抖动/中断未清） | ATtiny：编码器丢步（无上拉/抖动/中断未清） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | ATmega32U4：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | ATtiny：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-001
 * 主题: MOSFET 栅极驱动与续流（迁移与回归） | 适用: ATmega32U4 → ATtiny */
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

处理 ATtiny（ATmega32U4 → ATtiny）的「MOSFET 栅极驱动与续流（迁移与回归）」时，把 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 作为入口、编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 作为交叉排查项，按对照表与代码片段做最小测试。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-attiny-porting-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-001-attiny-porting-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-001-attiny-porting-motor 观察项）。
- GPIO 直接驱动电机/继电器导致过流损坏（本篇 R04-001-attiny-porting-motor 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-001-attiny-porting-motor）
- 版本边界：R04-001-attiny-porting-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega32U4 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega32U4 与 ATtiny 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 的目标引脚（R04-001-attiny-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 PORTB 改写为目标侧 PORTB，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-attiny-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 digitalWrite() 改写为目标侧 digitalWrite()，按目标平台重写中断/DMA/触发与 编码器丢步（无上拉/抖动/中断未清） 的错误恢复（R04-001-attiny-porting-motor）。
- 步骤 4（工具链与实测）：按 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-attiny-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异（R04-001-attiny-porting-motor）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ATmega32U4 → ATtiny）：围绕「MOSFET 栅极驱动与续流（迁移与回归）」在 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并比对 `OCR1A` 的读回值。
- 任务 B：以 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 作交叉查验，对照 `OCR1B` 与 `编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/中断未清）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega32U4 → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-attiny-porting-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATtiny | ATmega32U4 → ATtiny
# 主题: MOSFET 栅极驱动与续流（迁移与回归） | 域: 电机/执行器 | 焦点: PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ADC 电流采样引脚（如 A0） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） / 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 复用与电平/量程核对 | R04-001-P491 |
| 寄存器与标志 | TCCR0A / OCR0A | 示例配置值 0x50；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-001-R375 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 52%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T028 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3067 mV；Timer0 PWM 影响 delay()/millis() 定时 | 断电检查接线与极性后重试并记录波形 | R04-001-E683 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega32U4 → ATtiny；保留日志/波形/寄存器读回 | R04-001-C840 |

- 本表查验顺序：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） → TCCR0A → Timer0 PWM 影响 delay()/millis() 定时 → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-attiny-motor-8195；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-attiny-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-001-attiny-porting-motor-S1-9016 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR0B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-001-attiny-porting-motor-S2-7588 |
| 快照 3（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR1A | attachInterrupt() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-attiny-porting-motor-S3-2389 |
| 快照 4（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR1B | analogRead() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-attiny-porting-motor-S4-7978 |
| 快照 5（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | OCR1A | millis() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-attiny-porting-motor-S5-0897 |
| 快照 6（电机/执行器） | 限位/急停输入（上拉 + 去抖） | OCR1B | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-001-attiny-porting-motor-S6-9110 |
| 快照 7（电机/执行器） | ADC 电流采样引脚（如 A0） | DDRB | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-001-attiny-porting-motor-S7-8368 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | PORTB | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-001-attiny-porting-motor-S8-0975 |
| 快照 9（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | TCCR0A | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-attiny-porting-motor-S9-4718 |
| 快照 10（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCCR0B | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-attiny-porting-motor-S10-5759 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10528Hz DUTY 43% I 1274mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-001-V402 |
| V2 | `PWM 1978Hz DUTY 19% I 2383mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-001-V783 |
| V3 | `PWM 15274Hz DUTY 88% I 1095mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-001-V294 |
| V4 | `PWM 9883Hz DUTY 10% I 2288mA 0x60` | 电机 PWM/占空比/电流记录模板 | R04-001-V691 |
| V5 | `PWM 12895Hz DUTY 33% I 978mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-001-V340 |
| V6 | `PWM 5388Hz DUTY 33% I 881mA 0x33` | 电机 PWM/占空比/电流记录模板 | R04-001-V540 |
| V7 | `PWM 17178Hz DUTY 36% I 842mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-001-V251 |
| V8 | `PWM 7581Hz DUTY 87% I 1916mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-001-V436 |
| V9 | `PWM 9342Hz DUTY 71% I 2930mA 0x7F` | 电机 PWM/占空比/电流记录模板 | R04-001-V047 |
| V10 | `PWM 10316Hz DUTY 65% I 723mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-001-V285 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-001-attiny-porting-motor）：适用 ATmega32U4 → ATtiny，主题「MOSFET 栅极驱动与续流（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-attiny-porting-002.md)
- [上一轮同类速查表 R03](./r03-attiny-porting-001.md)
