---
title: "ATmega32U4 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Arduino Micro · R04-007）"
description: "ATmega32U4 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 Arduino Micro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / Arduino Micro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（Arduino Micro · R04-007）

> **适用型号/版本**：ATmega32U4（代表：Arduino Micro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-atmega32u4-peripheral-battery

## 适用范围与版本

- 适用型号：Arduino Micro
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16
- 本篇编号：R04-007-atmega32u4-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设置）**：ATmega32U4（适用 Arduino Micro）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-atmega32u4-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；本篇聚焦「电池保护板与均衡（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设定）｜控制与命令寄存器**：MCUCR、SMCR；调试时优先查明 ADMUX 的启停位、模式位与时钟使能；板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌。
4. **电池保护板与均衡（寄存器与设置）｜状态与错误标志**：ADMUX、ADCSRA；睡眠电流偏高（ADC/看门狗/引脚未关）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；多节电池需 BMS 均衡；D3/SCL（PD0/INT0/PCINT/PWM） 与 D4（PD4） 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设置）｜中断/DMA/触发器设置**：ADCL、ADCH 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；wdt_enable() 与 wdt_reset() 配合运用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：DIDR0；PWM/定时输出：TCCR1A；电源/低功耗：MCUCR；电机/执行器：OCR1B；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADMUX 与 ADCL 核实写入生效。
9. **电池保护板与均衡（寄存器与设定）｜寄存器读回与排错**：用调试器或 avr-size --format=avr --mcu=atmega32u4 firmware.elf 读回关键寄存器；5V 系统与 3.3V 模块电平/电源不匹配 是「电池保护板与均衡（寄存器与设定）」高发异常；对照 Microchip ATmega32U4 Datasheet DS40002166 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设定）｜中断优先级与并发保护**：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 MCUCR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual 与 LUFA 文档 与 Microchip ATmega32U4 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MCUCR | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | 低功耗用 power-down + 关 ADC/定时器/USB/看门狗 | 先时钟/复位再配置；查 SMCR 与 睡眠电流偏高（ADC/看门狗/引脚未关） |
| SMCR | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | 板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌 | 先时钟/复位再配置；查 ADMUX 与 5V 系统与 3.3V 模块电平/电源不匹配 |
| ADMUX | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | 多节电池需 BMS 均衡 | 先时钟/复位再配置；查 ADCSRA 与 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ADCSRA | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | ATmega32U4 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V | 先时钟/复位再配置；查 ADCL 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ADCL | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 A1，ADC 参考 AVCC 或内部 1.1V | 先时钟/复位再配置；查 ADCH 与 MCU 复位（电池内阻大或 Boost 输出跌落） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-007
 * 主题: 电池保护板与均衡（寄存器与配置） | 适用: Arduino Micro */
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

阅读本篇后可直接按 Arduino Micro 的「电池保护板与均衡（寄存器与设置）」排查清单查验 ADMUX 与 ADCL，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-atmega32u4-peripheral-battery）。

## 易错点与边界条件

- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-007-atmega32u4-peripheral-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本页 R04-007-atmega32u4-peripheral-battery 观察项）。
- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-007-atmega32u4-peripheral-battery 观察项）。
- 设置边界：ADMUX 与 ADCL 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位。（本页 R04-007-atmega32u4-peripheral-battery）
- 版本边界：R04-007-atmega32u4-peripheral-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-atmega32u4-peripheral-battery 迁移前先查验「电池保护板与均衡（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADMUX 与 ADCL），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（Arduino Micro）：围绕「电池保护板与均衡（寄存器与设定）」在 ADMUX 上搭建最小测试，记录 `avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `SMCR` 的读回值。
- 任务 B：以 ADCL 作交叉复核，对照 `ADMUX` 与 `GND（数字/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「睡眠电流偏高（ADC/看门狗/引脚未关）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Micro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-atmega32u4-peripheral-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ATmega32U4 | Arduino Micro
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADMUX
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADMUX / ADCL 复用与电平/量程核对 | R04-007-P352 |
| 寄存器与标志 | ADCSRA / ADCH | 示例配置值 0x40；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-007-R795 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 59%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T517 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3310 mV；5V 系统与 3.3V 模块电平/电源不匹配 | 断电检查接线与极性后重试并记录波形 | R04-007-E245 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Micro；保留日志/波形/寄存器读回 | R04-007-C036 |

- 本篇复核顺序：GND（数字/模拟地单点汇接） → ADCSRA → 5V 系统与 3.3V 模块电平/电源不匹配 → `avrdude -c usbasp -p m32u4 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-atmega32u4-battery-6385；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-atmega32u4-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADMUX。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-007-atmega32u4-peripheral-battery-S1-3606 |
| 快照 2（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-007-atmega32u4-peripheral-battery-S2-1940 |
| 快照 3（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-007-atmega32u4-peripheral-battery-S3-5906 |
| 快照 4（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-007-atmega32u4-peripheral-battery-S4-9100 |
| 快照 5（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-007-atmega32u4-peripheral-battery-S5-6513 |
| 快照 6（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-007-atmega32u4-peripheral-battery-S6-9122 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-007-atmega32u4-peripheral-battery-S7-7241 |
| 快照 8（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-007-atmega32u4-peripheral-battery-S8-5350 |
| 快照 9（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-007-atmega32u4-peripheral-battery-S9-8436 |
| 快照 10（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-007-atmega32u4-peripheral-battery-S10-9288 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3778mV 1034mA NTC 24C 0x48 0x66` | 电池电压/电流/NTC 记录模板 | R04-007-V765 |
| V2 | `BAT 3834mV 1164mA NTC 59C 0xFC 0xEA` | 电池电压/电流/NTC 记录模板 | R04-007-V485 |
| V3 | `BAT 3564mV 1999mA NTC 38C 0xA5 0x55` | 电池电压/电流/NTC 记录模板 | R04-007-V956 |
| V4 | `BAT 4199mV 1678mA NTC 43C 0xAF 0x0C` | 电池电压/电流/NTC 记录模板 | R04-007-V716 |
| V5 | `BAT 3878mV 483mA NTC 24C 0x22 0x14` | 电池电压/电流/NTC 记录模板 | R04-007-V197 |
| V6 | `BAT 3383mV 304mA NTC 45C 0x97 0x4F` | 电池电压/电流/NTC 记录模板 | R04-007-V690 |
| V7 | `BAT 3304mV 1645mA NTC 54C 0x01 0x31` | 电池电压/电流/NTC 记录模板 | R04-007-V277 |
| V8 | `BAT 3645mV 734mA NTC 42C 0xC7 0x54` | 电池电压/电流/NTC 记录模板 | R04-007-V812 |
| V9 | `BAT 3734mV 1982mA NTC 27C 0x3A 0x03` | 电池电压/电流/NTC 记录模板 | R04-007-V126 |
| V10 | `BAT 4182mV 607mA NTC 37C 0xBB 0x72` | 电池电压/电流/NTC 记录模板 | R04-007-V804 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-007-atmega32u4-peripheral-battery）：适用 Arduino Micro，主题「电池保护板与均衡（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-atmega32u4-periph-008.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-periph-007.md)
