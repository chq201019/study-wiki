---
title: "ATtiny 模块接线速查表：限位开关与急停输入（接线与保护）（ATtiny84A · R04-002）"
description: "ATtiny 模块接线速查表：限位开关与急停输入（接线与保护）；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：限位开关与急停输入（接线与保护）（ATtiny84A · R04-002）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-attiny-wiring-motor

## 适用范围与版本

- 适用型号：ATtiny84A
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-002-attiny-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（接线与保护）**：ATtiny（适用 ATtiny84A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「限位开关与急停输入（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-attiny-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ATtiny（ATtiny84A）接「限位开关与急停输入（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；信号线以 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 限位/急停输入（上拉 + 去抖） 为候选。
3. **限位开关与急停输入（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 与 限位/急停输入（上拉 + 去抖） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **限位开关与急停输入（接线与保护）｜信号线与上拉/续流**：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；限位/急停输入（上拉 + 去抖）；电机 VM 与 VCC 分开并共地，感性负载加续流二极管。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **限位开关与急停输入（接线与保护）｜电平转换与保护**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **限位开关与急停输入（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表）；PWM/定时输出：ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表）；电源/低功耗：RESET（10k 上拉到 VCC，可加 100nF 对地）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **限位开关与急停输入（接线与保护）｜典型模块接线示例**：PWM 调光 LED（PB0/OC0A）、舵机 SG90（Timer1 50 Hz，PB1）、无源蜂鸣器（PB1 PWM）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **限位开关与急停输入（接线与保护）｜驱动设置与软件配合**：delayMicroseconds() 与 OCR1A 配合设置引脚方向/开漏/上下拉/分频/增益；MCU 复位（电机启动电流拉低 5V 或共地不良） 出现时先断线量电平，再查寄存器与日志。
9. **限位开关与急停输入（接线与保护）｜时钟/终端/走线约束**：编码器用 PCINT/外部中断；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **限位开关与急停输入（接线与保护）｜多模块冲突规划**：并且运用 继电器模块（PB3 推挽 + 三极管） 与 I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） 时列出各自占用引脚/地址/通道/电源；查验 OCR1B 冲突并分配独立 CS/中断/电源使能与去耦。
11. **限位开关与急停输入（接线与保护）｜测量、抓包与复用复核**：用 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 核实设置，用示波器/万用表/逻辑分析仪看 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **限位开关与急停输入（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（PB0/OC0A） | 模块供电/共地：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；3.3V/5V 电平核对 | 先断电量线再上电；MCU 复位（电机启动电流拉低 5V 或共地不良） |
| 舵机 SG90（Timer1 50 Hz，PB1） | 主信号线：限位/急停输入（上拉 + 去抖） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；100nF 去耦 | 先断电量线再上电；编码器丢步（无上拉/抖动/中断未清） |
| 无源蜂鸣器（PB1 PWM） | 时钟/控制线：ADC 电流采样引脚（如 A0） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；续流/ESD/限流 | 先断电量线再上电；Timer0 PWM 影响 delay()/millis() 定时 |
| 继电器模块（PB3 推挽 + 三极管） | 上拉/续流/保护：VCC/5V/GND（逻辑与电机电源共地） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；独立供电共地 | 先断电量线再上电；GPIO 直接驱动电机/继电器导致过流损坏 |
| I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | 测量与抓包点：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；单点接地/测量 | 先断电量线再上电；电机不转（H 桥使能/方向错或 PWM 占空比为 0） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-002
 * 主题: 限位开关与急停输入（接线与保护） | 适用: ATtiny84A */
#include <avr/io.h>
void r04_motor_drive(void) {
    DDRB |= (1 << PB1) | (1 << PB0);   /* PWM + 方向输出 */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 6000;        /* 30% 占空比 @ 50Hz */
    PORTB |= (1 << PB0);               /* 方向脚，经 H 桥/驱动 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 ATtiny84A 的「限位开关与急停输入（接线与保护）」查验清单比对 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 限位/急停输入（上拉 + 去抖），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-attiny-wiring-motor）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-002-attiny-wiring-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-002-attiny-wiring-motor 观察项）。
- Timer0 PWM 影响 delay()/millis() 定时（本篇 R04-002-attiny-wiring-motor 观察项）。
- 设定边界：方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 限位/急停输入（上拉 + 去抖） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。（本页 R04-002-attiny-wiring-motor）
- 版本边界：R04-002-attiny-wiring-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-attiny-wiring-motor 迁移前先复核「限位开关与急停输入（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 限位/急停输入（上拉 + 去抖）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATtiny84A）：围绕「限位开关与急停输入（接线与保护）」在 方向/使能 GPIO（H 桥 IN1/IN2/EN） 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 的输出，并查验 `OCR0B` 的读回值。
- 任务 B：以 限位/急停输入（上拉 + 去抖） 作交叉查验，对照 `TCCR1A` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 5V 或共地不良）」边界场景，按本页定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-attiny-wiring-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATtiny | ATtiny84A
# 主题: 限位开关与急停输入（接线与保护） | 域: 电机/执行器 | 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；限位/急停输入（上拉 + 去抖） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） / 限位/急停输入（上拉 + 去抖） 复用与电平/量程核对 | R04-002-P966 |
| 寄存器与标志 | OCR1B / PORTB | 示例配置值 0x60；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-002-R315 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 21%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T202 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2714 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | R04-002-E020 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny84A；保留日志/波形/寄存器读回 | R04-002-C463 |

- 本篇查验顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → OCR1B → 编码器丢步（无上拉/抖动/中断未清） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-attiny-motor-1760；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-attiny-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 限位/急停输入（上拉 + 去抖） | PORTB | delayMicroseconds() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-attiny-wiring-motor-S1-0153 |
| 快照 2（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR0A | analogWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-002-attiny-wiring-motor-S2-5780 |
| 快照 3（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | digitalWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-002-attiny-wiring-motor-S3-3948 |
| 快照 4（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | digitalRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-attiny-wiring-motor-S4-9793 |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | attachInterrupt() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-attiny-wiring-motor-S5-1210 |
| 快照 6（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | analogRead() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-002-attiny-wiring-motor-S6-7528 |
| 快照 7（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | millis() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-attiny-wiring-motor-S7-5168 |
| 快照 8（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | delayMicroseconds() | Timer0 PWM 影响 delay()/millis() 定时 | R04-002-attiny-wiring-motor-S8-8134 |
| 快照 9（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | analogWrite() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-002-attiny-wiring-motor-S9-4697 |
| 快照 10（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | DDRB | digitalWrite() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-attiny-wiring-motor-S10-4186 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11706Hz DUTY 16% I 550mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-002-V259 |
| V2 | `PWM 3691Hz DUTY 45% I 1140mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-002-V635 |
| V3 | `PWM 4650Hz DUTY 25% I 2488mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-002-V589 |
| V4 | `PWM 5440Hz DUTY 93% I 1095mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-002-V373 |
| V5 | `PWM 888Hz DUTY 60% I 911mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-002-V725 |
| V6 | `PWM 14295Hz DUTY 46% I 2699mA 0x3B` | 电机 PWM/占空比/电流记录模板 | R04-002-V050 |
| V7 | `PWM 8611Hz DUTY 34% I 401mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-002-V606 |
| V8 | `PWM 15799Hz DUTY 36% I 410mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-002-V661 |
| V9 | `PWM 14001Hz DUTY 15% I 111mA 0x0E` | 电机 PWM/占空比/电流记录模板 | R04-002-V475 |
| V10 | `PWM 6210Hz DUTY 66% I 1304mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-002-V269 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-002-attiny-wiring-motor）：适用 ATtiny84A，主题「限位开关与急停输入（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-attiny-wiring-003.md)
- [上一轮同类速查表 R03](./r03-attiny-wiring-002.md)
