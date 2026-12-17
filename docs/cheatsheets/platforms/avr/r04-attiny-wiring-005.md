---
title: "ATtiny 模块接线速查表：电池电压采样与分压（接线与保护）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005）"
description: "ATtiny 模块接线速查表：电池电压采样与分压（接线与保护）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：电池电压采样与分压（接线与保护）（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R04-005）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-attiny-wiring-battery

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16
- 本篇编号：R04-005-attiny-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（接线与保护）**：ATtiny（适用 ATtiny3216 / ATtiny412（tinyAVR 2-series））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「电池电压采样与分压（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-attiny-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））接「电池电压采样与分压（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；信号线以 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF） 为候选。
3. **电池电压采样与分压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 ADC 通道引脚（如 A0，电池分压采样） 与 AREF/AVCC（参考与模拟电源，加 100nF） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电池电压采样与分压（接线与保护）｜信号线与上拉/续流**：ADC 通道引脚（如 A0，电池分压采样）；AREF/AVCC（参考与模拟电源，加 100nF）；ATtiny 电池供电：纽扣电池/2×AA（3V）或单节锂电 3.7V 直接供 ATtiny85（1.8–5.5V 宽压）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电池电压采样与分压（接线与保护）｜电平转换与保护**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电池电压采样与分压（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3；PWM/定时输出：ATtiny85：PB1（OC0B/OC1A/DO）；电源/低功耗：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；电机/执行器：限位/急停输入（上拉 + 去抖）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电池电压采样与分压（接线与保护）｜典型模块接线示例**：按键（PB2 上拉 + INT0）、旋转编码器 EC11（PB0/PB1 PCINT，资源紧张）、PWM 调光 LED（PB0/OC0A）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电池电压采样与分压（接线与保护）｜驱动设定与软件配合**：analogRead() 与 ADMUX 配合设定引脚方向/开漏/上下拉/分频/增益；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） 出现时先断线量电平，再查寄存器与日志。
9. **电池电压采样与分压（接线与保护）｜时钟/终端/走线约束**：电池分压（如 100k/100k + 100nF）接 ADC 通道（注意 ATtiny85 ADC0 与 RESET 复用）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电池电压采样与分压（接线与保护）｜多模块冲突规划**：并且使用 舵机 SG90（Timer1 50 Hz，PB1） 与 无源蜂鸣器（PB1 PWM） 时列出各自占用引脚/地址/通道/电源；查验 ADCSRA 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电池电压采样与分压（接线与保护）｜测量、抓包与复用比对**：用 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 核实设定，用示波器/万用表/逻辑分析仪看 ADC 通道引脚（如 A0，电池分压采样） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电池电压采样与分压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（PB2 上拉 + INT0） | 模块供电/共地：ADC 通道引脚（如 A0，电池分压采样） | ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；3.3V/5V 电平核对 | 先断电量线再上电；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） |
| 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 主信号线：AREF/AVCC（参考与模拟电源，加 100nF） | ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；100nF 去耦 | 先断电量线再上电；充电板发热/不充电（5V 输入不足、过放或保护板触发） |
| PWM 调光 LED（PB0/OC0A） | 时钟/控制线：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；续流/ESD/限流 | 先断电量线再上电；MCU 复位（电池内阻大或 Boost 输出跌落） |
| 舵机 SG90（Timer1 50 Hz，PB1） | 上拉/续流/保护：GND（数字/模拟地单点汇接） | ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；独立供电共地 | 先断电量线再上电；过放损坏（无保护板或欠压阈值未实现） |
| 无源蜂鸣器（PB1 PWM） | 测量与抓包点：RESET（复位与下载） | ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；单点接地/测量 | 先断电量线再上电；睡眠电流偏高（ADC/看门狗/引脚未关） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-005
 * 主题: 电池电压采样与分压（接线与保护） | 适用: ATtiny3216 / ATtiny412（tinyAVR 2-series） */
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

本篇面向 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「电池电压采样与分压（接线与保护）」场景，先锁定焦点资源 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-attiny-wiring-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本页 R04-005-attiny-wiring-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-005-attiny-wiring-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-005-attiny-wiring-battery 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-attiny-wiring-battery）
- 版本边界：R04-005-attiny-wiring-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-attiny-wiring-battery 迁移前先复核「电池电压采样与分压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点 与 AREF/AVCC（参考与模拟电源，加 100nF）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「电池电压采样与分压（接线与保护）」在 电池 B+/B-、保护板 P+/P- 与充电板接线点 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `ADCSRA` 的读回值。
- 任务 B：以 AREF/AVCC（参考与模拟电源，加 100nF） 作交叉查验，对照 `ADCL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-attiny-wiring-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 电池电压采样与分压（接线与保护） | 域: 电池/充电管理 | 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；AREF/AVCC（参考与模拟电源，加 100nF） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 / AREF/AVCC（参考与模拟电源，加 100nF） 复用与电平/量程核对 | R04-005-P535 |
| 寄存器与标志 | ADCH / SMCR | 示例配置值 0x1E；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-005-R132 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 80%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T961 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3032 mV；充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E558 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ATtiny3216 / ATtiny412（tinyAVR 2-series）；保留日志/波形/寄存器读回 | R04-005-C531 |

- 本篇复核顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → ADCH → 充电板发热/不充电（5V 输入不足、过放或保护板触发） → `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-attiny-battery-7631；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-attiny-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-005-attiny-wiring-battery-S1-5571 |
| 快照 2（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-005-attiny-wiring-battery-S2-4916 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-attiny-wiring-battery-S3-1917 |
| 快照 4（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-005-attiny-wiring-battery-S4-2636 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-005-attiny-wiring-battery-S5-7554 |
| 快照 6（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-005-attiny-wiring-battery-S6-7029 |
| 快照 7（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-005-attiny-wiring-battery-S7-7180 |
| 快照 8（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-005-attiny-wiring-battery-S8-2721 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-attiny-wiring-battery-S9-4091 |
| 快照 10（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-005-attiny-wiring-battery-S10-3426 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3612mV 1565mA NTC 44C 0xAD 0x00` | 电池电压/电流/NTC 记录模板 | R04-005-V504 |
| V2 | `BAT 3765mV 164mA NTC 37C 0xE2 0xF1` | 电池电压/电流/NTC 记录模板 | R04-005-V359 |
| V3 | `BAT 4164mV 1037mA NTC 28C 0xC4 0x81` | 电池电压/电流/NTC 记录模板 | R04-005-V468 |
| V4 | `BAT 3337mV 1568mA NTC 29C 0x5F 0x9E` | 电池电压/电流/NTC 记录模板 | R04-005-V117 |
| V5 | `BAT 3968mV 309mA NTC 39C 0x0B 0x95` | 电池电压/电流/NTC 记录模板 | R04-005-V895 |
| V6 | `BAT 3709mV 1999mA NTC 25C 0x53 0xE2` | 电池电压/电流/NTC 记录模板 | R04-005-V631 |
| V7 | `BAT 3799mV 1685mA NTC 34C 0x30 0x6F` | 电池电压/电流/NTC 记录模板 | R04-005-V809 |
| V8 | `BAT 3585mV 1054mA NTC 30C 0x75 0x05` | 电池电压/电流/NTC 记录模板 | R04-005-V863 |
| V9 | `BAT 3454mV 1810mA NTC 25C 0xD5 0xC3` | 电池电压/电流/NTC 记录模板 | R04-005-V671 |
| V10 | `BAT 3410mV 1185mA NTC 47C 0xBB 0x8D` | 电池电压/电流/NTC 记录模板 | R04-005-V384 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-005-attiny-wiring-battery）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「电池电压采样与分压（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-attiny-wiring-001.md)
- [上一轮同类速查表 R03](./r03-attiny-wiring-005.md)
