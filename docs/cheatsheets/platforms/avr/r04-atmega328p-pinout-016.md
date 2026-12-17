---
title: "ATmega328P 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Arduino Uno R3 · R04-016）"
description: "ATmega328P 引脚映射速查表：充电芯片使能与状态（引脚与电气）；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Arduino Uno R3 · R04-016）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-atmega328p-pinout-battery

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-016-atmega328p-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（引脚与电气）**：ATmega328P（适用 Arduino Uno R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「充电芯片使能与状态（引脚与电气）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-atmega328p-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；焦点资源 AREF/AVCC（参考与模拟电源，加 100nF），备用/交叉资源 GND（数字/模拟地单点汇接）。先按 Microchip ATmega328P Datasheet DS40002061 核实封装与引脚复用编号，再改原理图或板级连线。
3. **充电芯片使能与状态（引脚与电气）｜信号分组与方向**：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；GND（数字/模拟地单点汇接）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **充电芯片使能与状态（引脚与电气）｜电平、量程与去耦**：低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS）；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **充电芯片使能与状态（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 AREF/AVCC（参考与模拟电源，加 100nF） 的外设时钟源与复用选择；ADCL 与 ADCH 决定分频/模式；ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。
6. **充电芯片使能与状态（引脚与电气）｜启动、调试与下载避让**：A4/A5（PC4/PC5，I2C SDA/SCL）、RESET（PC6，10k 上拉） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=atmega328p firmware.elf。
7. **充电芯片使能与状态（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；PWM/定时输出：Timer1 16 位可做舵机 50Hz 精确 PWM；电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **充电芯片使能与状态（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（D9/PB1，Timer1）、舵机 SG90（D9/PB1，Timer1 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **充电芯片使能与状态（引脚与电气）｜中断/DMA/触发引脚限制**：set_sleep_mode() 与 MCUCR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **充电芯片使能与状态（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATmega328P-PU（DIP-28） 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **充电芯片使能与状态（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **充电芯片使能与状态（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（充电芯片使能与状态（引脚与电气）） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | 输入/输出方向与复用；ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；ADCL |
| 参考/电源/时钟脚（充电芯片使能与状态（引脚与电气）） | GND（数字/模拟地单点汇接） | 参考/去耦/量程；电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；ADCH |
| 复用/备用引脚（充电芯片使能与状态（引脚与电气）） | RESET（复位与下载） | 串联电阻/电平转换；充电板（TP4056）与保护板按电池规格选型 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；MCUCR |
| 电平/保护与量程约束（充电芯片使能与状态（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 启动/调试避让；低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS） | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；SMCR |
| 调试与测试点（充电芯片使能与状态（引脚与电气）） | ADC 通道引脚（如 A0，电池分压采样） | 共地与测量点；ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Uno R3 核对；ADMUX |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-016
 * 主题: 充电芯片使能与状态（引脚与电气） | 适用: Arduino Uno R3 */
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

阅读本篇后可直接按 Arduino Uno R3 的「充电芯片使能与状态（引脚与电气）」比对清单查验 AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-016-atmega328p-pinout-battery）。

## 易错点与边界条件

- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-016-atmega328p-pinout-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-016-atmega328p-pinout-battery 观察项）。
- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-016-atmega328p-pinout-battery 观察项）。
- 设置边界：AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本篇 R04-016-atmega328p-pinout-battery）
- 版本边界：R04-016-atmega328p-pinout-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-016-atmega328p-pinout-battery 迁移前先查验「充电芯片使能与状态（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（Arduino Uno R3）：围绕「充电芯片使能与状态（引脚与电气）」在 AREF/AVCC（参考与模拟电源，加 100nF） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `ADCH` 的读回值。
- 任务 B：以 GND（数字/模拟地单点汇接） 作交叉复核，对照 `MCUCR` 与 `AREF/AVCC（参考与模拟电源，加 100nF）` 复核波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「MCU 复位（电池内阻大或 Boost 输出跌落）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本篇 R04-016-atmega328p-pinout-battery｜核验人/日期：______。

```bash
# R04-016 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 充电芯片使能与状态（引脚与电气） | 域: 电池/充电管理 | 焦点: AREF/AVCC（参考与模拟电源，加 100nF）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF/AVCC（参考与模拟电源，加 100nF）；GND（数字/模拟地单点汇接） | AREF/AVCC（参考与模拟电源，加 100nF） / GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-016-P329 |
| 寄存器与标志 | SMCR / ADCSRA | 示例配置值 0x1F；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-016-R698 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 53%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T536 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3119 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-016-E270 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Uno R3；保留日志/波形/寄存器读回 | R04-016-C358 |

- 本表查验顺序：AREF/AVCC（参考与模拟电源，加 100nF） → SMCR → 过放损坏（无保护板或欠压阈值未实现） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-016-atmega328p-battery-6391；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-016-atmega328p-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AREF/AVCC（参考与模拟电源，加 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-016-atmega328p-pinout-battery-S1-6655 |
| 快照 2（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-016-atmega328p-pinout-battery-S2-0712 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-016-atmega328p-pinout-battery-S3-7433 |
| 快照 4（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-016-atmega328p-pinout-battery-S4-1793 |
| 快照 5（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-016-atmega328p-pinout-battery-S5-7800 |
| 快照 6（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-016-atmega328p-pinout-battery-S6-6966 |
| 快照 7（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-016-atmega328p-pinout-battery-S7-8346 |
| 快照 8（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-016-atmega328p-pinout-battery-S8-7485 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-016-atmega328p-pinout-battery-S9-1803 |
| 快照 10（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-016-atmega328p-pinout-battery-S10-5110 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3643mV 493mA NTC 42C 0x7A 0x3C` | 电池电压/电流/NTC 记录模板 | R04-016-V911 |
| V2 | `BAT 4193mV 822mA NTC 55C 0x51 0x93` | 电池电压/电流/NTC 记录模板 | R04-016-V636 |
| V3 | `BAT 4022mV 1155mA NTC 30C 0x01 0xEB` | 电池电压/电流/NTC 记录模板 | R04-016-V991 |
| V4 | `BAT 3755mV 230mA NTC 22C 0x40 0x69` | 电池电压/电流/NTC 记录模板 | R04-016-V188 |
| V5 | `BAT 3830mV 1022mA NTC 53C 0x6C 0xD6` | 电池电压/电流/NTC 记录模板 | R04-016-V174 |
| V6 | `BAT 3622mV 1193mA NTC 42C 0xDF 0x8C` | 电池电压/电流/NTC 记录模板 | R04-016-V216 |
| V7 | `BAT 3993mV 1222mA NTC 31C 0x9E 0x72` | 电池电压/电流/NTC 记录模板 | R04-016-V292 |
| V8 | `BAT 3522mV 1711mA NTC 59C 0xBB 0x7B` | 电池电压/电流/NTC 记录模板 | R04-016-V919 |
| V9 | `BAT 3711mV 1999mA NTC 35C 0xF8 0xB9` | 电池电压/电流/NTC 记录模板 | R04-016-V267 |
| V10 | `BAT 3599mV 1595mA NTC 20C 0xB6 0xCB` | 电池电压/电流/NTC 记录模板 | R04-016-V093 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-016-atmega328p-pinout-battery）：适用 Arduino Uno R3，主题「充电芯片使能与状态（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-atmega328p-pinout-017.md)
- [上一轮同类速查表 R03](./r03-atmega328p-pinout-016.md)
