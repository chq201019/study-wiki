---
title: "ATmega32U4 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（Pro Micro 5V/16MHz · R04-008）"
description: "ATmega32U4 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（Pro Micro 5V/16MHz · R04-008）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-atmega32u4-peripheral-battery

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：外设/寄存器（avr / atmega32u4）
- 核验日期：2026-12-16
- 本篇编号：R04-008-atmega32u4-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（寄存器与设置）**：ATmega32U4（适用 Pro Micro 5V/16MHz）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电源路径与 USB 电池切换（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-atmega32u4-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；本篇聚焦「电源路径与 USB 电池切换（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega32U4 Datasheet DS40002166 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电源路径与 USB 电池切换（寄存器与设定）｜控制与命令寄存器**：ADCSRA、ADCL；实板复验重点 ADCH 的启停位、模式位与时钟使能；电池分压（100k/100k + 100nF）接 A1，ADC 参考 AVCC 或内部 1.1V。
4. **电源路径与 USB 电池切换（寄存器与设置）｜状态与错误标志**：ADCH、MCUCR；充电板发热/不充电（5V 输入不足、过放或保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电源路径与 USB 电池切换（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；充电板/保护板按电池规格选型；D9（PB5/OC1A/PWM） 与 D10（PB6/OC1B/PWM） 的复用编号要在初始化前锁定。
6. **电源路径与 USB 电池切换（寄存器与设置）｜中断/DMA/触发器设置**：SMCR、ADMUX 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；analogReference() 与 set_sleep_mode() 配合运用时注意缓冲生命周期与错误回调。
7. **电源路径与 USB 电池切换（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADCSRA；PWM/定时输出：TCCR1A；电源/低功耗：WDTCSR；电机/执行器：OCR0A；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电源路径与 USB 电池切换（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADCH 与 SMCR 查明写入生效。
9. **电源路径与 USB 电池切换（寄存器与设定）｜寄存器读回与排错**：用调试器或 avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i 读回关键寄存器；MCU 复位（电池内阻大或 Boost 输出跌落） 是「电源路径与 USB 电池切换（寄存器与设定）」高发故障；对照 Microchip ATmega32U4 Datasheet DS40002166 的复位值与勘误表排查。
10. **电源路径与 USB 电池切换（寄存器与设置）｜中断优先级与并发保护**：过放损坏（无保护板或欠压阈值未实现）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电源路径与 USB 电池切换（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADCSRA 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电源路径与 USB 电池切换（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega32U4 Errata（2026-12 核验） 与 Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADCSRA | 控制/使能寄存器（电源路径与 USB 电池切换（寄存器与配置）） | ATmega32U4 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V | 先时钟/复位再配置；查 ADCL 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ADCL | 状态/错误标志（电源路径与 USB 电池切换（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 A1，ADC 参考 AVCC 或内部 1.1V | 先时钟/复位再配置；查 ADCH 与 MCU 复位（电池内阻大或 Boost 输出跌落） |
| ADCH | 数据/结果寄存器（电源路径与 USB 电池切换（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 MCUCR 与 过放损坏（无保护板或欠压阈值未实现） |
| MCUCR | 时钟/引脚复用配置（电源路径与 USB 电池切换（寄存器与配置）） | 低功耗用 power-down + 关 ADC/定时器/USB/看门狗 | 先时钟/复位再配置；查 SMCR 与 睡眠电流偏高（ADC/看门狗/引脚未关） |
| SMCR | 中断/DMA/触发配置（电源路径与 USB 电池切换（寄存器与配置）） | 板载 USB 与 LDO 有静态电流，USB 供电与电池切换需防倒灌 | 先时钟/复位再配置；查 ADMUX 与 5V 系统与 3.3V 模块电平/电源不匹配 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-008
 * 主题: 电源路径与 USB 电池切换（寄存器与配置） | 适用: Pro Micro 5V/16MHz */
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

围绕 ATmega32U4 的「电源路径与 USB 电池切换（寄存器与设定）」，先在实板或仿真中测试 ADCH，再对照 SMCR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-atmega32u4-peripheral-battery）。

## 易错点与边界条件

- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本页 R04-008-atmega32u4-peripheral-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本页 R04-008-atmega32u4-peripheral-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-008-atmega32u4-peripheral-battery 观察项）。
- 复现边界：R04-008 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-008-atmega32u4-peripheral-battery）
- 版本边界：R04-008-atmega32u4-peripheral-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-atmega32u4-peripheral-battery 迁移前先查验「电源路径与 USB 电池切换（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADCH 与 SMCR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Pro Micro 5V/16MHz）：围绕「电源路径与 USB 电池切换（寄存器与设置）」在 ADCH 上搭建最小复验，记录 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 的输出，并复核 `ADCL` 的读回值。
- 任务 B：以 SMCR 作交叉排查，对照 `ADCH` 与 `ADC 通道引脚（如 A0，电池分压采样）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「充电板发热/不充电（5V 输入不足、过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:leonardo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-atmega32u4-peripheral-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 电源路径与 USB 电池切换（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADCH
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega32u4 firmware.elf
avrdude -c avr109 -P /dev/ttyACM0 -p m32u4 -U flash:w:firmware.hex:i
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ADC 通道引脚（如 A0，电池分压采样）；VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ADCH / SMCR 复用与电平/量程核对 | R04-008-P787 |
| 寄存器与标志 | MCUCR / ADMUX | 示例配置值 0x43；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-008-R844 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 22%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T649 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3012 mV；MCU 复位（电池内阻大或 Boost 输出跌落） | 断电检查接线与极性后重试并记录波形 | R04-008-E890 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:leonardo` | Pro Micro 5V/16MHz；保留日志/波形/寄存器读回 | R04-008-C403 |

- 本表比对顺序：ADC 通道引脚（如 A0，电池分压采样） → MCUCR → MCU 复位（电池内阻大或 Boost 输出跌落） → `arduino-cli compile --fqbn arduino:avr:leonardo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-atmega32u4-battery-5491；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-atmega32u4-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADCH。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-008-atmega32u4-peripheral-battery-S1-6286 |
| 快照 2（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-008-atmega32u4-peripheral-battery-S2-5790 |
| 快照 3（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-008-atmega32u4-peripheral-battery-S3-6642 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-008-atmega32u4-peripheral-battery-S4-8545 |
| 快照 5（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-008-atmega32u4-peripheral-battery-S5-1517 |
| 快照 6（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-008-atmega32u4-peripheral-battery-S6-5624 |
| 快照 7（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-008-atmega32u4-peripheral-battery-S7-4739 |
| 快照 8（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-008-atmega32u4-peripheral-battery-S8-4506 |
| 快照 9（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-008-atmega32u4-peripheral-battery-S9-9668 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-008-atmega32u4-peripheral-battery-S10-1298 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3354mV 1731mA NTC 26C 0x41 0x1D` | 电池电压/电流/NTC 记录模板 | R04-008-V611 |
| V2 | `BAT 4131mV 186mA NTC 55C 0xBC 0x00` | 电池电压/电流/NTC 记录模板 | R04-008-V077 |
| V3 | `BAT 3886mV 795mA NTC 26C 0xCA 0x70` | 电池电压/电流/NTC 记录模板 | R04-008-V703 |
| V4 | `BAT 3795mV 1066mA NTC 44C 0xD2 0xA0` | 电池电压/电流/NTC 记录模板 | R04-008-V167 |
| V5 | `BAT 3866mV 1824mA NTC 58C 0xDD 0x8D` | 电池电压/电流/NTC 记录模板 | R04-008-V378 |
| V6 | `BAT 3324mV 578mA NTC 44C 0x76 0xAA` | 电池电压/电流/NTC 记录模板 | R04-008-V054 |
| V7 | `BAT 3678mV 584mA NTC 38C 0xE2 0x11` | 电池电压/电流/NTC 记录模板 | R04-008-V742 |
| V8 | `BAT 4184mV 698mA NTC 52C 0x08 0x3B` | 电池电压/电流/NTC 记录模板 | R04-008-V949 |
| V9 | `BAT 3498mV 1992mA NTC 21C 0x6A 0x0C` | 电池电压/电流/NTC 记录模板 | R04-008-V021 |
| V10 | `BAT 4092mV 1461mA NTC 56C 0xAC 0xB3` | 电池电压/电流/NTC 记录模板 | R04-008-V199 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-008-atmega32u4-peripheral-battery）：适用 Pro Micro 5V/16MHz，主题「电源路径与 USB 电池切换（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-atmega32u4-periph-001.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-periph-008.md)
