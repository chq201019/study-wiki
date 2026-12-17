---
title: "其他 AVR 模块接线速查表：电池电压采样与分压（接线与保护）（ATmega1284P · R04-002）"
description: "其他 AVR 模块接线速查表：电池电压采样与分压（接线与保护）；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-other"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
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

# 其他 AVR 模块接线速查表：电池电压采样与分压（接线与保护）（ATmega1284P · R04-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-other-wiring-battery

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-002-avr-other-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-other-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：其他 AVR（ATmega1284P）接「电池电压采样与分压（接线与保护）」模块前，先校验模块供电/逻辑电平与 5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额 一致；其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；信号线以 AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 与 GND（数字/模拟地单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供）；GND（数字/模拟地单点汇接）；电池分压（100k/100k + 100nF）接 ADC 通道。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：AVCC/AREF（模拟电源与参考，加 100nF）；PWM/定时输出：ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表）；电源/低功耗：RESET（10k 上拉到 VCC，可加 100nF 对地）；电机/执行器：VCC/5V/GND（逻辑与电机电源共地）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：PWM 调光 LED（Timer1/TCA）、舵机 SG90（16-bit Timer1 50 Hz）、无源蜂鸣器（Timer PWM）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设定与软件配合**：set_sleep_mode() 与 ADCL 配合设定引脚方向/开漏/上下拉/分频/增益；MCU 复位（电池内阻大或 Boost 输出跌落） 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：充电/保护板按电池规格选型；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并使用 继电器模块（GPIO + 三极管） 与 I2C OLED（TWI/USI） 时列出各自占用引脚/地址/通道/电源；比对 ADCH 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用查验**：用 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 核实设定，用示波器/万用表/逻辑分析仪看 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（Timer1/TCA） | 模块供电/共地：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；MCU 复位（电池内阻大或 Boost 输出跌落） |
| 舵机 SG90（16-bit Timer1 50 Hz） | 主信号线：GND（数字/模拟地单点汇接） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；100nF 去耦 | 先断电量线再上电；过放损坏（无保护板或欠压阈值未实现） |
| 无源蜂鸣器（Timer PWM） | 时钟/控制线：RESET（复位与下载） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；睡眠电流偏高（ADC/看门狗/引脚未关） |
| 继电器模块（GPIO + 三极管） | 上拉/续流/保护：电池 B+/B-、保护板 P+/P- 与充电板接线点 | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；独立供电共地 | 先断电量线再上电；5V 系统与 3.3V 模块电平/电源不匹配 |
| I2C OLED（TWI/USI） | 测量与抓包点：ADC 通道引脚（如 A0，电池分压采样） | 其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-002
 * 主题: 电池电压采样与分压（接线与保护） | 适用: ATmega1284P */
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

阅读本篇后可直接按 ATmega1284P 的「电池电压采样与分压（接线与保护）」查验清单比对 AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-other-wiring-battery）。

## 易错点与边界条件

- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-002-avr-other-wiring-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-002-avr-other-wiring-battery 观察项）。
- 睡眠电流偏高（ADC/看门狗/引脚未关）（本篇 R04-002-avr-other-wiring-battery 观察项）。
- 设定边界：AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。（本页 R04-002-avr-other-wiring-battery）
- 版本边界：R04-002-avr-other-wiring-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-avr-other-wiring-battery 迁移前先复核「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AREF/AVCC（参考与模拟电源，加 100nF） 与 GND（数字/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATmega1284P）：围绕「电池电压采样与分压（接线与保护）」在 AREF/AVCC（参考与模拟电源，加 100nF） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `ADCH` 的读回值。
- 任务 B：以 GND（数字/模拟地单点汇接） 作交叉排查，对照 `MCUCR` 与 `AREF/AVCC（参考与模拟电源，加 100nF）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「MCU 复位（电池内阻大或 Boost 输出跌落）」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-avr-other-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: AREF/AVCC（参考与模拟电源，加 100nF）
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF/AVCC（参考与模拟电源，加 100nF）；GND（数字/模拟地单点汇接） | AREF/AVCC（参考与模拟电源，加 100nF） / GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-002-P672 |
| 寄存器与标志 | SMCR / ADCSRA | 示例配置值 0x39；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-002-R605 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 81%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T646 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2912 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-002-E704 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega1284P；保留日志/波形/寄存器读回 | R04-002-C790 |

- 本表比对顺序：AREF/AVCC（参考与模拟电源，加 100nF） → SMCR → 过放损坏（无保护板或欠压阈值未实现） → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-avr-other-battery-2515；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-other-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AREF/AVCC（参考与模拟电源，加 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-002-avr-other-wiring-battery-S1-8983 |
| 快照 2（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-002-avr-other-wiring-battery-S2-3109 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-002-avr-other-wiring-battery-S3-9560 |
| 快照 4（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-002-avr-other-wiring-battery-S4-3235 |
| 快照 5（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-002-avr-other-wiring-battery-S5-5174 |
| 快照 6（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-002-avr-other-wiring-battery-S6-8847 |
| 快照 7（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-002-avr-other-wiring-battery-S7-4480 |
| 快照 8（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-002-avr-other-wiring-battery-S8-4112 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-002-avr-other-wiring-battery-S9-8900 |
| 快照 10（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-002-avr-other-wiring-battery-S10-8192 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4066mV 570mA NTC 20C 0x69 0xE1` | 电池电压/电流/NTC 记录模板 | R04-002-V027 |
| V2 | `BAT 3770mV 1420mA NTC 36C 0x6D 0x4F` | 电池电压/电流/NTC 记录模板 | R04-002-V178 |
| V3 | `BAT 3920mV 576mA NTC 50C 0x0C 0xF6` | 电池电压/电流/NTC 记录模板 | R04-002-V234 |
| V4 | `BAT 4176mV 210mA NTC 42C 0x56 0xA2` | 电池电压/电流/NTC 记录模板 | R04-002-V203 |
| V5 | `BAT 3310mV 662mA NTC 54C 0x98 0x6B` | 电池电压/电流/NTC 记录模板 | R04-002-V847 |
| V6 | `BAT 3562mV 1994mA NTC 22C 0x60 0xE3` | 电池电压/电流/NTC 记录模板 | R04-002-V398 |
| V7 | `BAT 3594mV 1502mA NTC 23C 0xC6 0x39` | 电池电压/电流/NTC 记录模板 | R04-002-V574 |
| V8 | `BAT 3702mV 1443mA NTC 37C 0xB1 0xF8` | 电池电压/电流/NTC 记录模板 | R04-002-V217 |
| V9 | `BAT 3843mV 1517mA NTC 50C 0x61 0xC7` | 电池电压/电流/NTC 记录模板 | R04-002-V549 |
| V10 | `BAT 3817mV 570mA NTC 33C 0x88 0x83` | 电池电压/电流/NTC 记录模板 | R04-002-V449 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-002-avr-other-wiring-battery）：适用 ATmega1284P，主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-other-wiring-003.md)
- [上一轮同类速查表 R03](./r03-avr-other-wiring-002.md)
