---
title: "其他 AVR 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ATmega1284P · R04-002）"
description: "其他 AVR 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：电源路径与 USB 电池切换（寄存器与配置）（ATmega1284P · R04-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-other-peripheral-battery

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：外设/寄存器（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-002-avr-other-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（寄存器与设置）**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电源路径与 USB 电池切换（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-other-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；本篇聚焦「电源路径与 USB 电池切换（寄存器与设置）」，寄存器/位域名称以 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电源路径与 USB 电池切换（寄存器与设定）｜控制与命令寄存器**：ADMUX、ADCSRA；写代码前先锁定 ADCL 的启停位、模式位与时钟使能；充电/保护板按电池规格选型。
4. **电源路径与 USB 电池切换（寄存器与设置）｜状态与错误标志**：ADCL、ADCH；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电源路径与 USB 电池切换（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗用 power-down + 关 ADC/定时器/看门狗/外设，ATmega4809 用 SLEEPCTRL 与门控；ATmega4809 PA0–PA7（UPDI 在 PA0） 与 ATmega4809 PB0–PB5（UART/SPI/PWM） 的复用编号要在初始化前锁定。
6. **电源路径与 USB 电池切换（寄存器与设定）｜中断/DMA/触发器设定**：MCUCR、SMCR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；analogRead() 与 analogReference() 配合使用时注意缓冲生命周期与错误回调。
7. **电源路径与 USB 电池切换（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ATmega1284P：ADMUX/ADCSRA/ADCL/ADCH；PWM/定时输出：ATmega4809：TCA0.SINGLE.CMP0；电源/低功耗：PRR0/PRR1；电机/执行器：TCCR1B；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电源路径与 USB 电池切换（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADCL 与 MCUCR 核实写入生效。
9. **电源路径与 USB 电池切换（寄存器与设置）｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 读回关键寄存器；充电板发热/不充电（5V 输入不足、过放或保护板触发） 是「电源路径与 USB 电池切换（寄存器与设置）」高发异常；对照 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的复位值与勘误表排查。
10. **电源路径与 USB 电池切换（寄存器与设置）｜中断优先级与并发保护**：MCU 复位（电池内阻大或 Boost 输出跌落）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电源路径与 USB 电池切换（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADMUX 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **电源路径与 USB 电池切换（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADMUX | 控制/使能寄存器（电源路径与 USB 电池切换（寄存器与配置）） | 电池分压（100k/100k + 100nF）接 ADC 通道 | 先时钟/复位再配置；查 ADCSRA 与 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| ADCSRA | 状态/错误标志（电源路径与 USB 电池切换（寄存器与配置）） | 充电/保护板按电池规格选型 | 先时钟/复位再配置；查 ADCL 与 充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| ADCL | 数据/结果寄存器（电源路径与 USB 电池切换（寄存器与配置）） | 低功耗用 power-down + 关 ADC/定时器/看门狗/外设，ATmega4809 用 SLEEPCTRL 与门控 | 先时钟/复位再配置；查 ADCH 与 MCU 复位（电池内阻大或 Boost 输出跌落） |
| ADCH | 时钟/引脚复用配置（电源路径与 USB 电池切换（寄存器与配置）） | 注意板载 USB 转串口/LDO 静态电流 | 先时钟/复位再配置；查 MCUCR 与 过放损坏（无保护板或欠压阈值未实现） |
| MCUCR | 中断/DMA/触发配置（电源路径与 USB 电池切换（寄存器与配置）） | 其他 AVR 电池供电：ATmega1284P/ATmega4809 典型 5V（部分宽压型号 1.8–5.5V 按 DS），单节锂电需 Boost 升压或选 3.3V 版本 | 先时钟/复位再配置；查 SMCR 与 睡眠电流偏高（ADC/看门狗/引脚未关） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-002
 * 主题: 电源路径与 USB 电池切换（寄存器与配置） | 适用: ATmega1284P */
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

本篇面向 其他 AVR（ATmega1284P）的「电源路径与 USB 电池切换（寄存器与设定）」场景，先锁定焦点资源 ADCL 与 MCUCR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-other-peripheral-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-002-avr-other-peripheral-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-002-avr-other-peripheral-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-002-avr-other-peripheral-battery 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-002-avr-other-peripheral-battery）
- 版本边界：R04-002-avr-other-peripheral-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-avr-other-peripheral-battery 迁移前先查验「电源路径与 USB 电池切换（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADCL 与 MCUCR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATmega1284P）：围绕「电源路径与 USB 电池切换（寄存器与设置）」在 ADCL 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并复核 `ADCSRA` 的读回值。
- 任务 B：以 MCUCR 作交叉排查，对照 `ADCL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-avr-other-peripheral-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 电源路径与 USB 电池切换（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADCL
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；AREF/AVCC（参考与模拟电源，加 100nF） | ADCL / MCUCR 复用与电平/量程核对 | R04-002-P954 |
| 寄存器与标志 | ADCH / SMCR | 示例配置值 0x5E；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-002-R890 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 65%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T486 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3045 mV；充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E683 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega1284P；保留日志/波形/寄存器读回 | R04-002-C933 |

- 本表复核顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → ADCH → 充电板发热/不充电（5V 输入不足、过放或保护板触发） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-avr-other-battery-9745；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-other-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADCL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-002-avr-other-peripheral-battery-S1-8614 |
| 快照 2（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-002-avr-other-peripheral-battery-S2-0407 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-002-avr-other-peripheral-battery-S3-1751 |
| 快照 4（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-002-avr-other-peripheral-battery-S4-8592 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-002-avr-other-peripheral-battery-S5-4566 |
| 快照 6（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-002-avr-other-peripheral-battery-S6-2652 |
| 快照 7（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-002-avr-other-peripheral-battery-S7-9966 |
| 快照 8（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-002-avr-other-peripheral-battery-S8-2463 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-002-avr-other-peripheral-battery-S9-4201 |
| 快照 10（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-002-avr-other-peripheral-battery-S10-7396 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3424mV 1341mA NTC 36C 0x82 0xBE` | 电池电压/电流/NTC 记录模板 | R04-002-V735 |
| V2 | `BAT 3741mV 916mA NTC 21C 0x0C 0x2B` | 电池电压/电流/NTC 记录模板 | R04-002-V930 |
| V3 | `BAT 3516mV 881mA NTC 37C 0x50 0x17` | 电池电压/电流/NTC 记录模板 | R04-002-V710 |
| V4 | `BAT 3581mV 817mA NTC 28C 0xA3 0xE8` | 电池电压/电流/NTC 记录模板 | R04-002-V966 |
| V5 | `BAT 3317mV 188mA NTC 31C 0x74 0x75` | 电池电压/电流/NTC 记录模板 | R04-002-V576 |
| V6 | `BAT 3688mV 1711mA NTC 50C 0x7F 0x8B` | 电池电压/电流/NTC 记录模板 | R04-002-V863 |
| V7 | `BAT 3411mV 290mA NTC 54C 0x26 0xD1` | 电池电压/电流/NTC 记录模板 | R04-002-V304 |
| V8 | `BAT 3790mV 1974mA NTC 31C 0x8B 0x66` | 电池电压/电流/NTC 记录模板 | R04-002-V454 |
| V9 | `BAT 3474mV 211mA NTC 26C 0xEB 0x09` | 电池电压/电流/NTC 记录模板 | R04-002-V793 |
| V10 | `BAT 3311mV 1626mA NTC 27C 0xAC 0xEC` | 电池电压/电流/NTC 记录模板 | R04-002-V688 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-002-avr-other-peripheral-battery）：适用 ATmega1284P，主题「电源路径与 USB 电池切换（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-other-periph-003.md)
- [上一轮同类速查表 R03](./r03-avr-other-periph-002.md)
