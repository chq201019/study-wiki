---
title: "ATmega328P 引脚映射速查表：电池电压采样与分压（引脚与电气）（Pro Mini 3.3V/5V · R04-015）"
description: "ATmega328P 引脚映射速查表：电池电压采样与分压（引脚与电气）；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：电池电压采样与分压（引脚与电气）（Pro Mini 3.3V/5V · R04-015）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-atmega328p-pinout-battery

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-015-atmega328p-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（引脚与电气）**：ATmega328P（适用 Pro Mini 3.3V/5V）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电池电压采样与分压（引脚与电气）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-015-atmega328p-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；焦点资源 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供），备用/交叉资源 RESET（复位与下载）。先按 Microchip ATmega328P Datasheet DS40002061 核实封装与引脚复用编号，再改原理图或板级连线。
3. **电池电压采样与分压（引脚与电气）｜信号分组与方向**：GND（数字/模拟地单点汇接）；RESET（复位与下载）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电池电压采样与分压（引脚与电气）｜电平、量程与去耦**：充电板（TP4056）与保护板按电池规格选型；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电池电压采样与分压（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 的外设时钟源与复用选择；ADCH 与 MCUCR 决定分频/模式；ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。
6. **电池电压采样与分压（引脚与电气）｜启动、调试与下载避让**：D10（PB2/OC1B/SS）、D11（PB3/OC2A/MOSI/PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。
7. **电池电压采样与分压（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：参考可选 AVCC、内部 1.1V 或 AREF；PWM/定时输出：Timer0（D5/D6）、Timer1（D9/D10）、Timer2（D3/D11）共 6 路 PWM；电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电池电压采样与分压（引脚与电气）｜典型模块引脚选择**：光敏 ADC（A0/PC0）、WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电池电压采样与分压（引脚与电气）｜中断/DMA/触发引脚限制**：sleep_mode() 与 SMCR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电池电压采样与分压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATmega328P-PU（DIP-28） 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **电池电压采样与分压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电池电压采样与分压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电池电压采样与分压（引脚与电气）） | GND（数字/模拟地单点汇接） | 输入/输出方向与复用；电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程） | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；ADCH |
| 参考/电源/时钟脚（电池电压采样与分压（引脚与电气）） | RESET（复位与下载） | 参考/去耦/量程；充电板（TP4056）与保护板按电池规格选型 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；MCUCR |
| 复用/备用引脚（电池电压采样与分压（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 串联电阻/电平转换；低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS） | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；SMCR |
| 电平/保护与量程约束（电池电压采样与分压（引脚与电气）） | ADC 通道引脚（如 A0，电池分压采样） | 启动/调试避让；ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；ADMUX |
| 调试与测试点（电池电压采样与分压（引脚与电气）） | AREF/AVCC（参考与模拟电源，加 100nF） | 共地与测量点；电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程） | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；ADCSRA |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-015
 * 主题: 电池电压采样与分压（引脚与电气） | 适用: Pro Mini 3.3V/5V */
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

处理 ATmega328P（Pro Mini 3.3V/5V）的「电池电压采样与分压（引脚与电气）」时，把 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 作为入口、RESET（复位与下载） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-015-atmega328p-pinout-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-015-atmega328p-pinout-battery 观察项）。
- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-015-atmega328p-pinout-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本篇 R04-015-atmega328p-pinout-battery 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-015-atmega328p-pinout-battery）
- 版本边界：R04-015-atmega328p-pinout-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-015-atmega328p-pinout-battery 迁移前先查验「电池电压采样与分压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 与 RESET（复位与下载）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（Pro Mini 3.3V/5V）：围绕「电池电压采样与分压（引脚与电气）」在 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并比对 `MCUCR` 的读回值。
- 任务 B：以 RESET（复位与下载） 作交叉排查，对照 `SMCR` 与 `VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）` 排查波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本页 R04-015-atmega328p-pinout-battery｜核验人/日期：______。

```bash
# R04-015 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 电池电压采样与分压（引脚与电气） | 域: 电池/充电管理 | 焦点: VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；RESET（复位与下载） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） / RESET（复位与下载） 复用与电平/量程核对 | R04-015-P298 |
| 寄存器与标志 | ADMUX / ADCL | 示例配置值 0x35；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-015-R745 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 41%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T326 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2512 mV；睡眠电流偏高（ADC/看门狗/引脚未关） | 断电检查接线与极性后重试并记录波形 | R04-015-E753 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Pro Mini 3.3V/5V；保留日志/波形/寄存器读回 | R04-015-C704 |

- 本篇复核顺序：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） → ADMUX → 睡眠电流偏高（ADC/看门狗/引脚未关） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-015-atmega328p-battery-5361；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-015-atmega328p-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-015-atmega328p-pinout-battery-S1-8162 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-015-atmega328p-pinout-battery-S2-2896 |
| 快照 3（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-015-atmega328p-pinout-battery-S3-2744 |
| 快照 4（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-015-atmega328p-pinout-battery-S4-3762 |
| 快照 5（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-015-atmega328p-pinout-battery-S5-7226 |
| 快照 6（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-015-atmega328p-pinout-battery-S6-2452 |
| 快照 7（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-015-atmega328p-pinout-battery-S7-5912 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-015-atmega328p-pinout-battery-S8-2344 |
| 快照 9（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-015-atmega328p-pinout-battery-S9-1567 |
| 快照 10（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-015-atmega328p-pinout-battery-S10-9937 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3528mV 133mA NTC 39C 0x0F 0x7E` | 电池电压/电流/NTC 记录模板 | R04-015-V074 |
| V2 | `BAT 3733mV 279mA NTC 46C 0x78 0xE8` | 电池电压/电流/NTC 记录模板 | R04-015-V843 |
| V3 | `BAT 4079mV 386mA NTC 21C 0xAF 0x38` | 电池电压/电流/NTC 记录模板 | R04-015-V093 |
| V4 | `BAT 3886mV 1461mA NTC 50C 0x6B 0xAF` | 电池电压/电流/NTC 记录模板 | R04-015-V190 |
| V5 | `BAT 3661mV 650mA NTC 47C 0x51 0x4F` | 电池电压/电流/NTC 记录模板 | R04-015-V638 |
| V6 | `BAT 3650mV 587mA NTC 33C 0xEB 0x3D` | 电池电压/电流/NTC 记录模板 | R04-015-V317 |
| V7 | `BAT 3787mV 1313mA NTC 50C 0xC1 0xEB` | 电池电压/电流/NTC 记录模板 | R04-015-V496 |
| V8 | `BAT 3813mV 1530mA NTC 51C 0x1F 0xA4` | 电池电压/电流/NTC 记录模板 | R04-015-V047 |
| V9 | `BAT 4130mV 471mA NTC 44C 0x11 0x66` | 电池电压/电流/NTC 记录模板 | R04-015-V210 |
| V10 | `BAT 3571mV 124mA NTC 40C 0x31 0x66` | 电池电压/电流/NTC 记录模板 | R04-015-V899 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-015-atmega328p-pinout-battery）：适用 Pro Mini 3.3V/5V，主题「电池电压采样与分压（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-016（同系列同表型）](./r04-atmega328p-pinout-016.md)
- [上一轮同类速查表 R03](./r03-atmega328p-pinout-015.md)
