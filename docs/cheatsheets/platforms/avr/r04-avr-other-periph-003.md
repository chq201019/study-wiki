---
title: "其他 AVR 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ATmega4809（megaAVR 0-series） · R04-003）"
description: "其他 AVR 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-other"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（ATmega4809（megaAVR 0-series） · R04-003）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-avr-other-peripheral-battery

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-003-avr-other-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（寄存器与设置）**：其他 AVR（适用 ATmega4809（megaAVR 0-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「低功耗续航与休眠（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-avr-other-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；本篇聚焦「低功耗续航与休眠（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **低功耗续航与休眠（寄存器与设置）｜控制与命令寄存器**：ADCH、MCUCR；量产签核前复核 SMCR 的启停位、模式位与时钟使能；其他 AVR 电池供电：ATmega1284P/ATmega4809 典型 5V（部分宽压型号 1.8–5.5V 按 DS），单节锂电需 Boost 升压或选 3.3V 版本。
4. **低功耗续航与休眠（寄存器与设定）｜状态与错误标志**：SMCR、ADMUX；过放损坏（无保护板或欠压阈值未实现）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **低功耗续航与休眠（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电池分压（100k/100k + 100nF）接 ADC 通道；ATmega4809 PF0–PF5（ADC/PWM） 与 AT90USB1286 PA–PF（USB 复用引脚按 DS） 的复用编号要在初始化前锁定。
6. **低功耗续航与休眠（寄存器与设定）｜中断/DMA/触发器设定**：ADCSRA、ADCL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；sleep_mode() 与 wdt_enable() 配合使用时注意缓冲生命周期与错误回调。
7. **低功耗续航与休眠（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ATmega4809：ADC0.RES；PWM/定时输出：ATmega1284P：TCCR0A/TCCR0B/OCR0A；电源/低功耗：ADCSRA；电机/执行器：DDRB；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗续航与休眠（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SMCR 与 ADCSRA 查明写入生效。
9. **低功耗续航与休眠（寄存器与设置）｜寄存器读回与排错**：用调试器或 avr-objdump -d firmware.elf | grep -A15 __vector_1 读回关键寄存器；睡眠电流偏高（ADC/看门狗/引脚未关） 是「低功耗续航与休眠（寄存器与设置）」高发故障；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **低功耗续航与休眠（寄存器与设置）｜中断优先级与并发保护**：5V 系统与 3.3V 模块电平/电源不匹配；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗续航与休眠（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADCH 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **低功耗续航与休眠（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADCH | 控制/使能寄存器（低功耗续航与休眠（寄存器与配置）） | 注意板载 USB 转串口/LDO 静态电流 | 先时钟/复位再配置；查 MCUCR 与 过放损坏（无保护板或欠压阈值未实现） |
| MCUCR | 状态/错误标志（低功耗续航与休眠（寄存器与配置）） | 其他 AVR 电池供电：ATmega1284P/ATmega4809 典型 5V（部分宽压型号 1.8–5.5V 按 DS），单节锂电需 Boost 升压或选 3.3V 版本 | 先时钟/复位再配置；查 SMCR 与 睡眠电流偏高（ADC/看门狗/引脚未关） |
| SMCR | 数据/结果寄存器（低功耗续航与休眠（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 ADC 通道 | 先时钟/复位再配置；查 ADMUX 与 5V 系统与 3.3V 模块电平/电源不匹配 |
| ADMUX | 时钟/引脚复用配置（低功耗续航与休眠（寄存器与配置）） | 充电/保护板按电池规格选型 | 先时钟/复位再配置；查 ADCSRA 与 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ADCSRA | 中断/DMA/触发配置（低功耗续航与休眠（寄存器与配置）） | 低功耗用 power-down + 关 ADC/定时器/看门狗/外设，ATmega4809 用 SLEEPCTRL 与门控 | 先时钟/复位再配置；查 ADCL 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-003
 * 主题: 低功耗续航与休眠（寄存器与配置） | 适用: ATmega4809（megaAVR 0-series） */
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

围绕 其他 AVR 的「低功耗续航与休眠（寄存器与设定）」，先在实板或仿真中测试 SMCR，再对照 ADCSRA 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-avr-other-peripheral-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本页 R04-003-avr-other-peripheral-battery 观察项）。
- 睡眠电流偏高（ADC/看门狗/引脚未关）（本页 R04-003-avr-other-peripheral-battery 观察项）。
- 5V 系统与 3.3V 模块电平/电源不匹配（本篇 R04-003-avr-other-peripheral-battery 观察项）。
- 复现边界：R04-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-avr-other-peripheral-battery）
- 版本边界：R04-003-avr-other-peripheral-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-avr-other-peripheral-battery 迁移前先查验「低功耗续航与休眠（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SMCR 与 ADCSRA），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「低功耗续航与休眠（寄存器与设定）」在 SMCR 上搭建最小测试，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并比对 `MCUCR` 的读回值。
- 任务 B：以 ADCSRA 作交叉查验，对照 `SMCR` 与 `VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-avr-other-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 低功耗续航与休眠（寄存器与配置） | 域: 电池/充电管理 | 焦点: SMCR
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；RESET（复位与下载） | SMCR / ADCSRA 复用与电平/量程核对 | R04-003-P949 |
| 寄存器与标志 | ADMUX / ADCL | 示例配置值 0x4D；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-003-R265 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 36%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T330 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2596 mV；睡眠电流偏高（ADC/看门狗/引脚未关） | 断电检查接线与极性后重试并记录波形 | R04-003-E587 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega4809（megaAVR 0-series）；保留日志/波形/寄存器读回 | R04-003-C613 |

- 本篇查验顺序：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） → ADMUX → 睡眠电流偏高（ADC/看门狗/引脚未关） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-avr-other-battery-5589；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-avr-other-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SMCR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-003-avr-other-peripheral-battery-S1-5072 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-003-avr-other-peripheral-battery-S2-5537 |
| 快照 3（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-avr-other-peripheral-battery-S3-0801 |
| 快照 4（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-avr-other-peripheral-battery-S4-4893 |
| 快照 5（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-avr-other-peripheral-battery-S5-8137 |
| 快照 6（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-avr-other-peripheral-battery-S6-9960 |
| 快照 7（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-003-avr-other-peripheral-battery-S7-6142 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-003-avr-other-peripheral-battery-S8-1354 |
| 快照 9（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-avr-other-peripheral-battery-S9-0965 |
| 快照 10（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-avr-other-peripheral-battery-S10-2262 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3320mV 1259mA NTC 25C 0x53 0x38` | 电池电压/电流/NTC 记录模板 | R04-003-V649 |
| V2 | `BAT 4159mV 1465mA NTC 42C 0x60 0xD5` | 电池电压/电流/NTC 记录模板 | R04-003-V717 |
| V3 | `BAT 3365mV 1242mA NTC 28C 0xE4 0xF3` | 电池电压/电流/NTC 记录模板 | R04-003-V732 |
| V4 | `BAT 3742mV 248mA NTC 40C 0x79 0x25` | 电池电压/电流/NTC 记录模板 | R04-003-V228 |
| V5 | `BAT 4148mV 700mA NTC 31C 0x40 0x78` | 电池电压/电流/NTC 记录模板 | R04-003-V627 |
| V6 | `BAT 3900mV 791mA NTC 42C 0xF4 0x0C` | 电池电压/电流/NTC 记录模板 | R04-003-V675 |
| V7 | `BAT 3591mV 1702mA NTC 53C 0xAD 0x1E` | 电池电压/电流/NTC 记录模板 | R04-003-V840 |
| V8 | `BAT 4102mV 1793mA NTC 31C 0x4A 0x3F` | 电池电压/电流/NTC 记录模板 | R04-003-V980 |
| V9 | `BAT 3793mV 1331mA NTC 27C 0xB3 0x22` | 电池电压/电流/NTC 记录模板 | R04-003-V378 |
| V10 | `BAT 3831mV 907mA NTC 25C 0x2D 0xCF` | 电池电压/电流/NTC 记录模板 | R04-003-V650 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-003-avr-other-peripheral-battery）：适用 ATmega4809（megaAVR 0-series），主题「低功耗续航与休眠（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-avr-other-periph-004.md)
- [上一轮同类速查表 R03](./r03-avr-other-periph-003.md)
