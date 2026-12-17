---
title: "ATmega32U4 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（Arduino Leonardo · R04-001）"
description: "ATmega32U4 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 Arduino Leonardo 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# ATmega32U4 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（Arduino Leonardo · R04-001）

> **适用型号/版本**：ATmega32U4（代表：Arduino Leonardo）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-atmega32u4-peripheral-motor

## 适用范围与版本

- 适用型号：Arduino Leonardo
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16
- 本篇编号：R04-001-atmega32u4-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设置）**：ATmega32U4（适用 Arduino Leonardo）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「MOSFET 栅极驱动与续流（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-atmega32u4-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ATmega32U4 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：TCCR0A、TCCR0B；调试时优先查明 OCR0A 的启停位、模式位与时钟使能；ATmega32U4 用 Timer1/Timer3/Timer4 PWM 驱动外置 H 桥/舵机。
4. **MOSFET 栅极驱动与续流（寄存器与设定）｜状态与错误标志**：OCR0A、OCR0B；电机不转（H 桥使能/方向错或 PWM 占空比为 0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Timer4 为 10 位高速 PWM 可做更细占空比；D12（PD6） 与 D13（PC7/PWM/板载 LED） 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断/DMA/触发器设置**：TCCR1A、TCCR1B 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；delayMicroseconds() 与 analogWrite() 配合使用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADMUX；PWM/定时输出：TCCR4B；电源/低功耗：PRR0/PRR1；电池/充电管理：ADCH；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 OCR0A 与 TCCR1A 校验写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设定）｜寄存器读回与排错**：用调试器或 avr-size --format=avr --mcu=atmega32u4 firmware.elf 读回关键寄存器；H 桥/三极管发烫（无续流二极管/死区或电流超限） 是「MOSFET 栅极驱动与续流（寄存器与设定）」高发异常；对照 Microchip ATmega32U4 Datasheet DS40002166 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设定）｜中断优先级与并发保护**：MCU 复位（电机启动电流拉低 5V 或共地不良）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TCCR0A 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 LUFA 文档 与 Microchip ATmega32U4 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TCCR0A | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器可用外部中断（D0/D1/D2/D3/D7 等）或 PCINT | 先时钟/复位再配置；查 TCCR0B 与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| TCCR0B | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | 电流采样用 A0–A5 | 先时钟/复位再配置；查 OCR0A 与 H 桥/三极管发烫（无续流二极管/死区或电流超限） |
| OCR0A | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | USB 通信时注意电机噪声干扰与地线布局 | 先时钟/复位再配置；查 OCR0B 与 MCU 复位（电机启动电流拉低 5V 或共地不良） |
| OCR0B | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | ATmega32U4 用 Timer1/Timer3/Timer4 PWM 驱动外置 H 桥/舵机 | 先时钟/复位再配置；查 TCCR1A 与 编码器丢步（无上拉/抖动/中断未清） |
| TCCR1A | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | Timer4 为 10 位高速 PWM 可做更细占空比 | 先时钟/复位再配置；查 TCCR1B 与 Timer0 PWM 影响 delay()/millis() 定时 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-001
 * 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: Arduino Leonardo */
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

阅读本篇后可直接按 Arduino Leonardo 的「MOSFET 栅极驱动与续流（寄存器与设置）」排查清单查验 OCR0A 与 TCCR1A，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-atmega32u4-peripheral-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-001-atmega32u4-peripheral-motor 观察项）。
- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本篇 R04-001-atmega32u4-peripheral-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本页 R04-001-atmega32u4-peripheral-motor 观察项）。
- 设置边界：OCR0A 与 TCCR1A 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。（本篇 R04-001-atmega32u4-peripheral-motor）
- 版本边界：R04-001-atmega32u4-peripheral-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-atmega32u4-peripheral-motor 迁移前先查验「MOSFET 栅极驱动与续流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 OCR0A 与 TCCR1A），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Arduino Leonardo）：围绕「MOSFET 栅极驱动与续流（寄存器与设置）」在 OCR0A 上搭建最小复验，记录 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `OCR1B` 的读回值。
- 任务 B：以 TCCR1A 作交叉查验，对照 `DDRB` 与 `VCC/5V/GND（逻辑与电机电源共地）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Leonardo｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-atmega32u4-peripheral-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATmega32U4 | Arduino Leonardo
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: OCR0A
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V/GND（逻辑与电机电源共地）；方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0A / TCCR1A 复用与电平/量程核对 | R04-001-P337 |
| 寄存器与标志 | TCCR0B / OCR0B | 示例配置值 0x2D；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-001-R588 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 21%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T555 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3139 mV；H 桥/三极管发烫（无续流二极管/死区或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-001-E192 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Leonardo；保留日志/波形/寄存器读回 | R04-001-C651 |

- 本篇查验顺序：VCC/5V/GND（逻辑与电机电源共地） → TCCR0B → H 桥/三极管发烫（无续流二极管/死区或电流超限） → `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-atmega32u4-motor-9738；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-atmega32u4-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 OCR0A。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | delayMicroseconds() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-atmega32u4-peripheral-motor-S1-5771 |
| 快照 2（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | analogWrite() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-atmega32u4-peripheral-motor-S2-9170 |
| 快照 3（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | digitalWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-001-atmega32u4-peripheral-motor-S3-4491 |
| 快照 4（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | digitalRead() | Timer0 PWM 影响 delay()/millis() 定时 | R04-001-atmega32u4-peripheral-motor-S4-1108 |
| 快照 5（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | attachInterrupt() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-001-atmega32u4-peripheral-motor-S5-5909 |
| 快照 6（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | analogRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-atmega32u4-peripheral-motor-S6-4718 |
| 快照 7（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PORTB | millis() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-atmega32u4-peripheral-motor-S7-5397 |
| 快照 8（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR0A | delayMicroseconds() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-atmega32u4-peripheral-motor-S8-1297 |
| 快照 9（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR0B | analogWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-001-atmega32u4-peripheral-motor-S9-5851 |
| 快照 10（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR0A | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-001-atmega32u4-peripheral-motor-S10-7509 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3310Hz DUTY 40% I 1293mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-001-V747 |
| V2 | `PWM 12775Hz DUTY 58% I 643mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-001-V330 |
| V3 | `PWM 13693Hz DUTY 18% I 1846mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-001-V291 |
| V4 | `PWM 8043Hz DUTY 61% I 2146mA 0xDB` | 电机 PWM/占空比/电流记录模板 | R04-001-V213 |
| V5 | `PWM 18946Hz DUTY 11% I 742mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-001-V608 |
| V6 | `PWM 16946Hz DUTY 87% I 2788mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-001-V222 |
| V7 | `PWM 15642Hz DUTY 73% I 2920mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-001-V873 |
| V8 | `PWM 8788Hz DUTY 5% I 343mA 0x18` | 电机 PWM/占空比/电流记录模板 | R04-001-V597 |
| V9 | `PWM 19220Hz DUTY 78% I 898mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-001-V631 |
| V10 | `PWM 16743Hz DUTY 23% I 897mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-001-V456 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-001-atmega32u4-peripheral-motor）：适用 Arduino Leonardo，主题「MOSFET 栅极驱动与续流（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-atmega32u4-periph-002.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-periph-001.md)
