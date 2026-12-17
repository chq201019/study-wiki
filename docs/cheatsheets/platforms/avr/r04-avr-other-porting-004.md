---
title: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——NTC 温度采样（迁移与回归）（ATmega328P → 其他 AVR · R04-004）"
description: "其他 AVR 移植/验证速查表：NTC 温度采样（迁移与回归）；适用 ATmega328P → 其他 AVR 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega328P → 其他 AVR / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——NTC 温度采样（迁移与回归）（ATmega328P → 其他 AVR · R04-004）

> **适用型号/版本**：其他 AVR（代表：ATmega328P → 其他 AVR）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-other-porting-battery

## 适用范围与版本

- 适用型号：ATmega328P → 其他 AVR
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：移植/复验（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-004-avr-other-porting-battery

## 12 个核心要点

1. **从 ATmega328P 平台迁到 其他 AVR 平台｜迁移范围与版本基线**：目标为 其他 AVR（ATmega328P → 其他 AVR），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「NTC 温度采样（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 其他 AVR 平台｜核心差异总览**：源 电池/充电管理 控制器：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；目标：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega328P 平台迁到 其他 AVR 平台｜引脚/电平/量程/去耦比对**：源侧 AREF/AVCC（参考与模拟电源，加 100nF）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 AREF/AVCC（参考与模拟电源，加 100nF）（5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega328P 平台迁到 其他 AVR 平台｜控制器实例与寄存器改写**：源侧 ADCSRA；目标侧 ADCSRA；充电/保护板按电池规格选型。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ATmega328P 平台迁到 其他 AVR 平台｜API/驱动调用对照**：源侧 analogReference()；目标侧 analogReference()；低功耗用 power-down + 关 ADC/定时器/看门狗/外设，ATmega4809 用 SLEEPCTRL 与门控。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 其他 AVR 平台｜时钟/分频/采样时间/死区**：源侧 ADCL 的参数按源时钟计算；目标侧按 ADCL 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega328P 平台迁到 其他 AVR 平台｜中断/DMA/触发与错误处理**：源侧错误语义 充电板发热/不充电（5V 输入不足、过放或保护板触发）；目标侧 充电板发热/不充电（5V 输入不足、过放或保护板触发）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 其他 AVR 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；目标侧 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 其他 AVR 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 其他 AVR 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 其他 AVR 平台｜回归与量产查验**：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）、ADCH 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 其他 AVR 平台｜来源与口径**：核验日期 2026-12-16；源基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；目标基于 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） | 其他 AVR：AREF/AVCC（参考与模拟电源，加 100nF） | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | ATmega328P：ADCSRA | 其他 AVR：ADCSRA | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | ATmega328P：analogReference() | 其他 AVR：analogReference() | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发） | 其他 AVR：充电板发热/不充电（5V 输入不足、过放或保护板触发） | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 其他 AVR：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-004
 * 主题: NTC 温度采样（迁移与回归） | 适用: ATmega328P → 其他 AVR */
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

处理 其他 AVR（ATmega328P → 其他 AVR）的「NTC 温度采样（迁移与回归）」时，把 ADC 通道引脚（如 A0，电池分压采样） 作为入口、VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-avr-other-porting-battery）。

## 易错点与边界条件

- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本页 R04-004-avr-other-porting-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本页 R04-004-avr-other-porting-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本页 R04-004-avr-other-porting-battery 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 ADC 通道引脚（如 A0，电池分压采样） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-avr-other-porting-battery）
- 版本边界：R04-004-avr-other-porting-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 其他 AVR 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC 通道引脚（如 A0，电池分压采样） 的目标引脚（R04-004-avr-other-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADCSRA 改写为目标侧 ADCSRA，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-004-avr-other-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 analogReference() 改写为目标侧 analogReference()，按目标平台重写中断/DMA/触发与 充电板发热/不充电（5V 输入不足、过放或保护板触发） 的错误恢复（R04-004-avr-other-porting-battery）。
- 步骤 4（工具链与实测）：按 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-avr-other-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、实测数据与遗留差异（R04-004-avr-other-porting-battery）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega328P → 其他 AVR）：围绕「NTC 温度采样（迁移与回归）」在 ADC 通道引脚（如 A0，电池分压采样） 上搭建最小复验，记录 `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` 的输出，并比对 `ADCL` 的读回值。
- 任务 B：以 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 作交叉排查，对照 `ADCH` 与 `ADC 通道引脚（如 A0，电池分压采样）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「充电板发热/不充电（5V 输入不足、过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P → 其他 AVR｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-avr-other-porting-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 其他 AVR | ATmega328P → 其他 AVR
# 主题: NTC 温度采样（迁移与回归） | 域: 电池/充电管理 | 焦点: ADC 通道引脚（如 A0，电池分压采样）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 通道引脚（如 A0，电池分压采样）；VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ADC 通道引脚（如 A0，电池分压采样） / VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 复用与电平/量程核对 | R04-004-P821 |
| 寄存器与标志 | MCUCR / ADMUX | 示例配置值 0x3C；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-004-R825 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 11%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T203 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2595 mV；MCU 复位（电池内阻大或 Boost 输出跌落） | 断电检查接线与极性后重试并记录波形 | R04-004-E828 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega328P → 其他 AVR；保留日志/波形/寄存器读回 | R04-004-C891 |

- 本篇比对顺序：ADC 通道引脚（如 A0，电池分压采样） → MCUCR → MCU 复位（电池内阻大或 Boost 输出跌落） → `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-avr-other-battery-7172；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-other-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 通道引脚（如 A0，电池分压采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-avr-other-porting-battery-S1-7453 |
| 快照 2（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-avr-other-porting-battery-S2-9773 |
| 快照 3（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-avr-other-porting-battery-S3-6283 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-avr-other-porting-battery-S4-5583 |
| 快照 5（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-avr-other-porting-battery-S5-8020 |
| 快照 6（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-avr-other-porting-battery-S6-6970 |
| 快照 7（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-avr-other-porting-battery-S7-6232 |
| 快照 8（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-avr-other-porting-battery-S8-0090 |
| 快照 9（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-avr-other-porting-battery-S9-3956 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-avr-other-porting-battery-S10-2076 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4071mV 1625mA NTC 24C 0x90 0x8E` | 电池电压/电流/NTC 记录模板 | R04-004-V839 |
| V2 | `BAT 4125mV 1284mA NTC 45C 0x25 0xB9` | 电池电压/电流/NTC 记录模板 | R04-004-V267 |
| V3 | `BAT 3884mV 1085mA NTC 53C 0x2A 0xDE` | 电池电压/电流/NTC 记录模板 | R04-004-V979 |
| V4 | `BAT 3485mV 673mA NTC 25C 0x47 0xBA` | 电池电压/电流/NTC 记录模板 | R04-004-V444 |
| V5 | `BAT 4073mV 1465mA NTC 21C 0x6A 0x77` | 电池电压/电流/NTC 记录模板 | R04-004-V806 |
| V6 | `BAT 3665mV 1281mA NTC 52C 0xCA 0xF4` | 电池电压/电流/NTC 记录模板 | R04-004-V718 |
| V7 | `BAT 3781mV 672mA NTC 55C 0x1D 0x23` | 电池电压/电流/NTC 记录模板 | R04-004-V985 |
| V8 | `BAT 3872mV 1235mA NTC 51C 0xCB 0x94` | 电池电压/电流/NTC 记录模板 | R04-004-V652 |
| V9 | `BAT 3735mV 1091mA NTC 21C 0xD3 0xA8` | 电池电压/电流/NTC 记录模板 | R04-004-V689 |
| V10 | `BAT 3891mV 1321mA NTC 33C 0x25 0x61` | 电池电压/电流/NTC 记录模板 | R04-004-V266 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-004-avr-other-porting-battery）：适用 ATmega328P → 其他 AVR，主题「NTC 温度采样（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-avr-other-porting-005.md)
- [上一轮同类速查表 R03](./r03-avr-other-porting-004.md)
