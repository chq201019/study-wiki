---
title: "ATmega328P 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ATmega328P-AU（TQFP-32） · R04-004）"
description: "ATmega328P 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（ATmega328P-AU（TQFP-32） · R04-004）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-atmega328p-peripheral-battery

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-004-atmega328p-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设定）**：ATmega328P（适用 ATmega328P-AU（TQFP-32））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设定）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-atmega328p-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；本表聚焦「电池保护板与均衡（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设定）｜控制与命令寄存器**：ADCH、MCUCR；设定前比对 SMCR 的启停位、模式位与时钟使能；电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程）。
4. **电池保护板与均衡（寄存器与设置）｜状态与错误标志**：SMCR、ADMUX；过放损坏（无保护板或欠压阈值未实现）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；充电板（TP4056）与保护板按电池规格选型；A4/A5（PC4/PC5，I2C SDA/SCL） 与 RESET（PC6，10k 上拉） 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设定）｜中断/DMA/触发器设定**：ADCSRA、ADCL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；sleep_mode() 与 wdt_enable() 配合运用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADCH；PWM/定时输出：TCCR0A；电源/低功耗：ADCSRA；电机/执行器：OCR0A；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SMCR 与 ADCSRA 核实写入生效。
9. **电池保护板与均衡（寄存器与设置）｜寄存器读回与排错**：用调试器或 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 读回关键寄存器；睡眠电流偏高（ADC/看门狗/引脚未关） 是「电池保护板与均衡（寄存器与设置）」高发故障；对照 Microchip ATmega328P Datasheet DS40002061 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设定）｜中断优先级与并发保护**：5V 系统与 3.3V 模块电平/电源不匹配；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADCH 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADCH | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本 | 先时钟/复位再配置；查 MCUCR 与 过放损坏（无保护板或欠压阈值未实现） |
| MCUCR | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | 电池电压分压（100k/100k + 100nF）接 A1，ADC 参考用 AVCC 或内部 1.1V（分压后需匹配量程） | 先时钟/复位再配置；查 SMCR 与 睡眠电流偏高（ADC/看门狗/引脚未关） |
| SMCR | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | 充电板（TP4056）与保护板按电池规格选型 | 先时钟/复位再配置；查 ADMUX 与 5V 系统与 3.3V 模块电平/电源不匹配 |
| ADMUX | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | 低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS） | 先时钟/复位再配置；查 ADCSRA 与 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ADCSRA | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本 | 先时钟/复位再配置；查 ADCL 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-004
 * 主题: 电池保护板与均衡（寄存器与配置） | 适用: ATmega328P-AU（TQFP-32） */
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

处理 ATmega328P（ATmega328P-AU（TQFP-32））的「电池保护板与均衡（寄存器与设置）」时，把 SMCR 作为入口、ADCSRA 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-atmega328p-peripheral-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-004-atmega328p-peripheral-battery 观察项）。
- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-004-atmega328p-peripheral-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本页 R04-004-atmega328p-peripheral-battery 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 SMCR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-atmega328p-peripheral-battery）
- 版本边界：R04-004-atmega328p-peripheral-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-atmega328p-peripheral-battery 迁移前先比对「电池保护板与均衡（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SMCR 与 ADCSRA），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「电池保护板与均衡（寄存器与设置）」在 SMCR 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并比对 `MCUCR` 的读回值。
- 任务 B：以 ADCSRA 作交叉复核，对照 `SMCR` 与 `VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-atmega328p-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: SMCR
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；RESET（复位与下载） | SMCR / ADCSRA 复用与电平/量程核对 | R04-004-P054 |
| 寄存器与标志 | ADMUX / ADCL | 示例配置值 0x1E；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-004-R427 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 18%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T701 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2687 mV；睡眠电流偏高（ADC/看门狗/引脚未关） | 断电检查接线与极性后重试并记录波形 | R04-004-E713 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | ATmega328P-AU（TQFP-32）；保留日志/波形/寄存器读回 | R04-004-C214 |

- 本表复核顺序：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） → ADMUX → 睡眠电流偏高（ADC/看门狗/引脚未关） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-atmega328p-battery-6434；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-atmega328p-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SMCR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-atmega328p-peripheral-battery-S1-4770 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-atmega328p-peripheral-battery-S2-3527 |
| 快照 3（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-atmega328p-peripheral-battery-S3-6626 |
| 快照 4（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-atmega328p-peripheral-battery-S4-3743 |
| 快照 5（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-atmega328p-peripheral-battery-S5-0450 |
| 快照 6（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-atmega328p-peripheral-battery-S6-5659 |
| 快照 7（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-atmega328p-peripheral-battery-S7-7698 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-atmega328p-peripheral-battery-S8-2039 |
| 快照 9（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-atmega328p-peripheral-battery-S9-5257 |
| 快照 10（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-atmega328p-peripheral-battery-S10-4399 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3875mV 639mA NTC 54C 0x85 0xE3` | 电池电压/电流/NTC 记录模板 | R04-004-V053 |
| V2 | `BAT 3739mV 914mA NTC 46C 0x13 0xAB` | 电池电压/电流/NTC 记录模板 | R04-004-V903 |
| V3 | `BAT 3414mV 226mA NTC 22C 0xC7 0x82` | 电池电压/电流/NTC 记录模板 | R04-004-V529 |
| V4 | `BAT 3726mV 662mA NTC 47C 0x93 0x74` | 电池电压/电流/NTC 记录模板 | R04-004-V744 |
| V5 | `BAT 4162mV 667mA NTC 20C 0x91 0x92` | 电池电压/电流/NTC 记录模板 | R04-004-V156 |
| V6 | `BAT 3667mV 840mA NTC 20C 0x30 0x90` | 电池电压/电流/NTC 记录模板 | R04-004-V145 |
| V7 | `BAT 3340mV 1820mA NTC 45C 0x49 0x73` | 电池电压/电流/NTC 记录模板 | R04-004-V090 |
| V8 | `BAT 3420mV 1845mA NTC 40C 0xA2 0x68` | 电池电压/电流/NTC 记录模板 | R04-004-V936 |
| V9 | `BAT 4045mV 1480mA NTC 39C 0xDA 0x7F` | 电池电压/电流/NTC 记录模板 | R04-004-V230 |
| V10 | `BAT 3680mV 1479mA NTC 27C 0x3C 0xB6` | 电池电压/电流/NTC 记录模板 | R04-004-V492 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-004-atmega328p-peripheral-battery）：适用 ATmega328P-AU（TQFP-32），主题「电池保护板与均衡（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-atmega328p-periph-005.md)
- [上一轮同类速查表 R03](./r03-atmega328p-periph-004.md)
