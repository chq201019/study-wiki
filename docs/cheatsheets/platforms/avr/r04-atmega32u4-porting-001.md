---
title: "ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——欠压与过流保护（迁移与回归）（其他 AVR → ATmega32U4 · R04-001）"
description: "ATmega32U4 移植/验证速查表：欠压与过流保护（迁移与回归）；适用 其他 AVR → ATmega32U4 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega32u4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / 其他 AVR → ATmega32U4 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 移植/验证速查表：从 其他 AVR 迁到 ATmega32U4——欠压与过流保护（迁移与回归）（其他 AVR → ATmega32U4 · R04-001）

> **适用型号/版本**：ATmega32U4（代表：其他 AVR → ATmega32U4）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-atmega32u4-porting-battery

## 适用范围与版本

- 适用型号：其他 AVR → ATmega32U4
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：移植/测试（avr / atmega32u4）
- 核验日期：2026-12-16
- 本表编号：R04-001-atmega32u4-porting-battery

## 12 个核心要点

1. **从 其他 AVR 平台迁到 ATmega32U4 平台｜迁移范围与版本基线**：目标为 ATmega32U4（其他 AVR → ATmega32U4），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 其他 AVR，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「欠压与过流保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 其他 AVR 平台迁到 ATmega32U4 平台｜核心差异总览**：源 电池/充电管理 控制器：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；目标：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 其他 AVR 平台迁到 ATmega32U4 平台｜引脚/电平/量程/去耦复核**：源侧 RESET（复位与下载）（5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额）；目标侧 RESET（复位与下载）（5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 其他 AVR 平台迁到 ATmega32U4 平台｜控制器实例与寄存器改写**：源侧 MCUCR；目标侧 MCUCR；低功耗用 power-down + 关 ADC/定时器/USB/看门狗。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 其他 AVR 平台迁到 ATmega32U4 平台｜API/驱动调用对照**：源侧 wdt_enable()；目标侧 wdt_enable()；板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 其他 AVR 平台迁到 ATmega32U4 平台｜时钟/分频/采样时间/死区**：源侧 SMCR 的参数按源时钟计算；目标侧按 SMCR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 其他 AVR 平台迁到 ATmega32U4 平台｜中断/DMA/触发与错误处理**：源侧错误语义 睡眠电流偏高（ADC/看门狗/引脚未关）；目标侧 睡眠电流偏高（ADC/看门狗/引脚未关）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 其他 AVR 平台迁到 ATmega32U4 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；目标侧 avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 其他 AVR 平台迁到 ATmega32U4 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 其他 AVR 平台迁到 ATmega32U4 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 其他 AVR 平台迁到 ATmega32U4 平台｜回归与量产复核**：电池 B+/B-、保护板 P+/P- 与充电板接线点、ADMUX 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 其他 AVR 平台迁到 ATmega32U4 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；目标依据 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 其他 AVR：RESET（复位与下载） | ATmega32U4：RESET（复位与下载） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | 其他 AVR：MCUCR | ATmega32U4：MCUCR | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | 其他 AVR：wdt_enable() | ATmega32U4：wdt_enable() | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | 其他 AVR：睡眠电流偏高（ADC/看门狗/引脚未关） | ATmega32U4：睡眠电流偏高（ADC/看门狗/引脚未关） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | 其他 AVR：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i | ATmega32U4：avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-001
 * 主题: 欠压与过流保护（迁移与回归） | 适用: 其他 AVR → ATmega32U4 */
#include <avr/io.h>
void r04_battery_read(void) {
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 ATmega32U4（其他 AVR → ATmega32U4）的「欠压与过流保护（迁移与回归）」场景，先锁定焦点资源 GND（数字/模拟地单点汇接） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-atmega32u4-porting-battery）。

## 易错点与边界条件

- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-001-atmega32u4-porting-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本篇 R04-001-atmega32u4-porting-battery 观察项）。
- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-001-atmega32u4-porting-battery 观察项）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-atmega32u4-porting-battery）
- 版本边界：R04-001-atmega32u4-porting-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 其他 AVR 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚与电气）：查验 其他 AVR 与 ATmega32U4 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GND（数字/模拟地单点汇接） 的目标引脚（R04-001-atmega32u4-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 MCUCR 改写为目标侧 MCUCR，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-atmega32u4-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 wdt_enable() 改写为目标侧 wdt_enable()，按目标平台重写中断/DMA/触发与 睡眠电流偏高（ADC/看门狗/引脚未关） 的错误恢复（R04-001-atmega32u4-porting-battery）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-atmega32u4-porting-battery）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 版本、实测数据与遗留差异（R04-001-atmega32u4-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（其他 AVR → ATmega32U4）：围绕「欠压与过流保护（迁移与回归）」在 GND（数字/模拟地单点汇接） 上搭建最小测试，记录 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `SMCR` 的读回值。
- 任务 B：以 电池 B+/B-、保护板 P+/P- 与充电板接线点 作交叉查验，对照 `ADMUX` 与 `GND（数字/模拟地单点汇接）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「睡眠电流偏高（ADC/看门狗/引脚未关）」边界场景，按本页定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 其他 AVR → ATmega32U4｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-atmega32u4-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATmega32U4 | 其他 AVR → ATmega32U4
# 主题: 欠压与过流保护（迁移与回归） | 域: 电池/充电管理 | 焦点: GND（数字/模拟地单点汇接）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | GND（数字/模拟地单点汇接） / 电池 B+/B-、保护板 P+/P- 与充电板接线点 复用与电平/量程核对 | R04-001-P532 |
| 寄存器与标志 | ADCSRA / ADCH | 示例配置值 0x54；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-001-R747 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 34%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T751 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3241 mV；5V 系统与 3.3V 模块电平/电源不匹配 | 断电检查接线与极性后重试并记录波形 | R04-001-E858 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | 其他 AVR → ATmega32U4；保留日志/波形/寄存器读回 | R04-001-C342 |

- 本表复核顺序：GND（数字/模拟地单点汇接） → ADCSRA → 5V 系统与 3.3V 模块电平/电源不匹配 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-atmega32u4-battery-8918；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-atmega32u4-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-001-atmega32u4-porting-battery-S1-8281 |
| 快照 2（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-001-atmega32u4-porting-battery-S2-2852 |
| 快照 3（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-001-atmega32u4-porting-battery-S3-3591 |
| 快照 4（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-atmega32u4-porting-battery-S4-8404 |
| 快照 5（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-001-atmega32u4-porting-battery-S5-1830 |
| 快照 6（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-001-atmega32u4-porting-battery-S6-5873 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-001-atmega32u4-porting-battery-S7-3953 |
| 快照 8（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-001-atmega32u4-porting-battery-S8-1207 |
| 快照 9（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-001-atmega32u4-porting-battery-S9-5693 |
| 快照 10（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-atmega32u4-porting-battery-S10-8941 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3616mV 134mA NTC 33C 0xE0 0xF9` | 电池电压/电流/NTC 记录模板 | R04-001-V716 |
| V2 | `BAT 3534mV 653mA NTC 29C 0xDA 0x11` | 电池电压/电流/NTC 记录模板 | R04-001-V908 |
| V3 | `BAT 4053mV 249mA NTC 20C 0xA1 0xFB` | 电池电压/电流/NTC 记录模板 | R04-001-V560 |
| V4 | `BAT 3849mV 840mA NTC 29C 0x39 0xE5` | 电池电压/电流/NTC 记录模板 | R04-001-V956 |
| V5 | `BAT 3940mV 1049mA NTC 59C 0x72 0xF5` | 电池电压/电流/NTC 记录模板 | R04-001-V379 |
| V6 | `BAT 3349mV 1159mA NTC 31C 0x21 0x0A` | 电池电压/电流/NTC 记录模板 | R04-001-V541 |
| V7 | `BAT 3659mV 1431mA NTC 58C 0x86 0x91` | 电池电压/电流/NTC 记录模板 | R04-001-V229 |
| V8 | `BAT 3931mV 1798mA NTC 44C 0xC1 0x67` | 电池电压/电流/NTC 记录模板 | R04-001-V205 |
| V9 | `BAT 3998mV 1284mA NTC 25C 0x16 0xC5` | 电池电压/电流/NTC 记录模板 | R04-001-V174 |
| V10 | `BAT 3584mV 1105mA NTC 25C 0x61 0xCA` | 电池电压/电流/NTC 记录模板 | R04-001-V650 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-001-atmega32u4-porting-battery）：适用 其他 AVR → ATmega32U4，主题「欠压与过流保护（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-atmega32u4-porting-002.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-porting-001.md)
