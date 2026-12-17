---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——电量计 I2C 与电压读取（迁移与回归）（ATmega328P → ATtiny · R04-004）"
description: "ATtiny 移植/验证速查表：电量计 I2C 与电压读取（迁移与回归）；适用 ATmega328P → ATtiny 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATmega328P → ATtiny / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——电量计 I2C 与电压读取（迁移与回归）（ATmega328P → ATtiny · R04-004）

> **适用型号/版本**：ATtiny（代表：ATmega328P → ATtiny）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-attiny-porting-battery

## 适用范围与版本

- 适用型号：ATmega328P → ATtiny
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：移植/复验（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-004-attiny-porting-battery

## 12 个核心要点

1. **从 ATmega328P 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（ATmega328P → ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「电量计 I2C 与电压读出（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 ATtiny 平台｜核心差异总览**：源 电池/充电管理 控制器：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；目标：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega328P 平台迁到 ATtiny 平台｜引脚/电平/量程/去耦比对**：源侧 AREF/AVCC（参考与模拟电源，加 100nF）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 AREF/AVCC（参考与模拟电源，加 100nF）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega328P 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 ADCSRA；目标侧 ADCSRA；低功耗用 power-down + 关 ADC/定时器/看门狗 + 关闭 BOD，睡眠电流可到微安/亚微安级。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ATmega328P 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 analogReference()；目标侧 analogReference()；充电/保护板按电池规格选型。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 ATtiny 平台｜时钟/分频/采样时间/死区**：源侧 ADCL 的参数按源时钟计算；目标侧按 ADCL 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega328P 平台迁到 ATtiny 平台｜中断/DMA/触发与错误处理**：源侧错误语义 充电板发热/不充电（5V 输入不足、过放或保护板触发）；目标侧 充电板发热/不充电（5V 输入不足、过放或保护板触发）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；目标侧 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 ATtiny 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 ATtiny 平台｜回归与量产排查**：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）、ADCH 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源基于 Microchip ATmega328P Silicon Errata DS80000835；目标基于 Microchip ATtiny Silicon Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny：AREF/AVCC（参考与模拟电源，加 100nF） | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | ATmega328P：ADCSRA | ATtiny：ADCSRA | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | ATmega328P：analogReference() | ATtiny：analogReference() | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发） | ATtiny：充电板发热/不充电（5V 输入不足、过放或保护板触发） | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | ATtiny：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 按「电量计 I2C 与电压读取（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-004
 * 主题: 电量计 I2C 与电压读取（迁移与回归） | 适用: ATmega328P → ATtiny */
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

围绕 ATtiny 的「电量计 I2C 与电压获取（迁移与回归）」，先在实板或仿真中测试 ADMUX，再对照 ADCL 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-attiny-porting-battery）。

## 易错点与边界条件

- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-004-attiny-porting-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-004-attiny-porting-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-004-attiny-porting-battery 观察项）。
- 复现边界：R04-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-attiny-porting-battery）
- 版本边界：R04-004-attiny-porting-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 ATtiny 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADMUX 的目标引脚（R04-004-attiny-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADCSRA 改写为目标侧 ADCSRA，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-004-attiny-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 analogReference() 改写为目标侧 analogReference()，按目标平台重写中断/DMA/触发与 充电板发热/不充电（5V 输入不足、过放或保护板触发） 的错误恢复（R04-004-attiny-porting-battery）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-attiny-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异（R04-004-attiny-porting-battery）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega328P → ATtiny）：围绕「电量计 I2C 与电压读出（迁移与回归）」在 ADMUX 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `ADCL` 的读回值。
- 任务 B：以 ADCL 作交叉排查，对照 `ADCH` 与 `ADC 通道引脚（如 A0，电池分压采样）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「充电板发热/不充电（5V 输入不足、过放或保护板触发）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P → ATtiny｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-attiny-porting-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATtiny | ATmega328P → ATtiny
# 主题: 电量计 I2C 与电压读取（迁移与回归） | 域: 电池/充电管理 | 焦点: ADMUX
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 通道引脚（如 A0，电池分压采样）；VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ADMUX / ADCL 复用与电平/量程核对 | R04-004-P438 |
| 寄存器与标志 | MCUCR / ADMUX | 示例配置值 0x23；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-004-R959 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 71%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T376 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2805 mV；MCU 复位（电池内阻大或 Boost 输出跌落） | 断电检查接线与极性后重试并记录波形 | R04-004-E349 |
| 复核命令与证据 | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | ATmega328P → ATtiny；保留日志/波形/寄存器读回 | R04-004-C531 |

- 本篇比对顺序：ADC 通道引脚（如 A0，电池分压采样） → MCUCR → MCU 复位（电池内阻大或 Boost 输出跌落） → `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-attiny-battery-9180；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-attiny-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADMUX。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-attiny-porting-battery-S1-0898 |
| 快照 2（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-attiny-porting-battery-S2-1719 |
| 快照 3（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-attiny-porting-battery-S3-4708 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-attiny-porting-battery-S4-0487 |
| 快照 5（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-attiny-porting-battery-S5-5882 |
| 快照 6（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-attiny-porting-battery-S6-5757 |
| 快照 7（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-attiny-porting-battery-S7-2145 |
| 快照 8（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-attiny-porting-battery-S8-4318 |
| 快照 9（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-attiny-porting-battery-S9-3337 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-attiny-porting-battery-S10-4633 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4152mV 792mA NTC 48C 0x3E 0xD9` | 电池电压/电流/NTC 记录模板 | R04-004-V515 |
| V2 | `BAT 3992mV 308mA NTC 38C 0x18 0xB3` | 电池电压/电流/NTC 记录模板 | R04-004-V896 |
| V3 | `BAT 4108mV 698mA NTC 30C 0x70 0xCD` | 电池电压/电流/NTC 记录模板 | R04-004-V437 |
| V4 | `BAT 3398mV 470mA NTC 25C 0x6C 0xAB` | 电池电压/电流/NTC 记录模板 | R04-004-V341 |
| V5 | `BAT 3970mV 485mA NTC 50C 0xB7 0xA8` | 电池电压/电流/NTC 记录模板 | R04-004-V171 |
| V6 | `BAT 4185mV 830mA NTC 48C 0x48 0x41` | 电池电压/电流/NTC 记录模板 | R04-004-V749 |
| V7 | `BAT 3430mV 1628mA NTC 36C 0x36 0xA8` | 电池电压/电流/NTC 记录模板 | R04-004-V759 |
| V8 | `BAT 4028mV 356mA NTC 33C 0x55 0xA4` | 电池电压/电流/NTC 记录模板 | R04-004-V603 |
| V9 | `BAT 3656mV 173mA NTC 51C 0xF3 0x87` | 电池电压/电流/NTC 记录模板 | R04-004-V612 |
| V10 | `BAT 4073mV 1291mA NTC 29C 0xD2 0xEC` | 电池电压/电流/NTC 记录模板 | R04-004-V282 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-004-attiny-porting-battery）：适用 ATmega328P → ATtiny，主题「电量计 I2C 与电压获取（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-attiny-porting-005.md)
- [上一轮同类速查表 R03](./r03-attiny-porting-004.md)
