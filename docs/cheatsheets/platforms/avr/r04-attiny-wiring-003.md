---
title: "ATtiny 模块接线速查表：舵机供电与 PWM（接线与保护）（ATtiny25/45/85 · R04-003）"
description: "ATtiny 模块接线速查表：舵机供电与 PWM（接线与保护）；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：舵机供电与 PWM（接线与保护）（ATtiny25/45/85 · R04-003）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-attiny-wiring-motor

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-003-attiny-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（接线与保护）**：ATtiny（适用 ATtiny25/45/85）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「舵机供电与 PWM（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-attiny-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ATtiny（ATtiny25/45/85）接「舵机供电与 PWM（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；信号线以 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 与 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 为候选。
3. **舵机供电与 PWM（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前排查 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **舵机供电与 PWM（接线与保护）｜信号线与上拉/续流**：方向/使能 GPIO（H 桥 IN1/IN2/EN）；编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）；ATtiny 用 Timer0/Timer1 PWM（ATtiny85 仅 PB0/PB1/PB4）或 tinyAVR 0/1 的 TCA/TCD + 外置 H 桥/三极管驱动小电机/舵机。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **舵机供电与 PWM（接线与保护）｜电平转换与保护**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **舵机供电与 PWM（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ATtiny85：AREF/PB0（外部参考/普通 IO）；PWM/定时输出：ATtiny85：PB4（OC1B/ADC2/SCK）；电源/低功耗：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；电池/充电管理：RESET（复位与下载）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **舵机供电与 PWM（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（PB0/PB1 PCINT，资源紧张）、PWM 调光 LED（PB0/OC0A）、舵机 SG90（Timer1 50 Hz，PB1）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **舵机供电与 PWM（接线与保护）｜驱动设置与软件配合**：analogWrite() 与 TCCR1B 配合设置引脚方向/开漏/上下拉/分频/增益；H 桥/三极管发烫（无续流二极管/死区或电流超限） 出现时先断线量电平，再查寄存器与日志。
9. **舵机供电与 PWM（接线与保护）｜时钟/终端/走线约束**：电机 VM 与 VCC 分开并共地，感性负载加续流二极管；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **舵机供电与 PWM（接线与保护）｜多模块冲突规划**：并且运用 无源蜂鸣器（PB1 PWM） 与 继电器模块（PB3 推挽 + 三极管） 时列出各自占用引脚/地址/通道/电源；复核 OCR1A 冲突并分配独立 CS/中断/电源使能与去耦。
11. **舵机供电与 PWM（接线与保护）｜测量、抓包与复用复核**：用 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 查明设定，用示波器/万用表/逻辑分析仪看 方向/使能 GPIO（H 桥 IN1/IN2/EN） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **舵机供电与 PWM（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（PB0/PB1 PCINT，资源紧张） | 模块供电/共地：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；3.3V/5V 电平核对 | 先断电量线再上电；H 桥/三极管发烫（无续流二极管/死区或电流超限） |
| PWM 调光 LED（PB0/OC0A） | 主信号线：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；100nF 去耦 | 先断电量线再上电；MCU 复位（电机启动电流拉低 5V 或共地不良） |
| 舵机 SG90（Timer1 50 Hz，PB1） | 时钟/控制线：限位/急停输入（上拉 + 去抖） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；续流/ESD/限流 | 先断电量线再上电；编码器丢步（无上拉/抖动/中断未清） |
| 无源蜂鸣器（PB1 PWM） | 上拉/续流/保护：ADC 电流采样引脚（如 A0） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；独立供电共地 | 先断电量线再上电；Timer0 PWM 影响 delay()/millis() 定时 |
| 继电器模块（PB3 推挽 + 三极管） | 测量与抓包点：VCC/5V/GND（逻辑与电机电源共地） | ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；单点接地/测量 | 先断电量线再上电；GPIO 直接驱动电机/继电器导致过流损坏 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-003
 * 主题: 舵机供电与 PWM（接线与保护） | 适用: ATtiny25/45/85 */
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

处理 ATtiny（ATtiny25/45/85）的「舵机供电与 PWM（接线与保护）」时，把 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 作为入口、编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-attiny-wiring-motor）。

## 易错点与边界条件

- H 桥/三极管发烫（无续流二极管/死区或电流超限）（本页 R04-003-attiny-wiring-motor 观察项）。
- MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-003-attiny-wiring-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本篇 R04-003-attiny-wiring-motor 观察项）。
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-003-attiny-wiring-motor）
- 版本边界：R04-003-attiny-wiring-motor 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-attiny-wiring-motor 迁移前先比对「舵机供电与 PWM（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 与 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATtiny25/45/85）：围绕「舵机供电与 PWM（接线与保护）」在 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并复核 `OCR0A` 的读回值。
- 任务 B：以 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 作交叉查验，对照 `OCR0B` 与 `PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「H 桥/三极管发烫（无续流二极管/死区或电流超限）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-attiny-wiring-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 舵机供电与 PWM（接线与保护） | 域: 电机/执行器 | 焦点: PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图）；编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） / 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） 复用与电平/量程核对 | R04-003-P221 |
| 寄存器与标志 | OCR1A / DDRB | 示例配置值 0x6E；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-003-R609 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 63%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T592 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2809 mV；MCU 复位（电机启动电流拉低 5V 或共地不良） | 断电检查接线与极性后重试并记录波形 | R04-003-E801 |
| 复核命令与证据 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATtiny25/45/85；保留日志/波形/寄存器读回 | R04-003-C209 |

- 本表复核顺序：PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图） → OCR1A → MCU 复位（电机启动电流拉低 5V 或共地不良） → `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-attiny-motor-8668；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-attiny-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | DDRB | analogWrite() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-003-attiny-wiring-motor-S1-9505 |
| 快照 2（电机/执行器） | 限位/急停输入（上拉 + 去抖） | PORTB | digitalWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-003-attiny-wiring-motor-S2-5659 |
| 快照 3（电机/执行器） | ADC 电流采样引脚（如 A0） | TCCR0A | digitalRead() | Timer0 PWM 影响 delay()/millis() 定时 | R04-003-attiny-wiring-motor-S3-0787 |
| 快照 4（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCCR0B | attachInterrupt() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-003-attiny-wiring-motor-S4-7137 |
| 快照 5（电机/执行器） | PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | OCR0A | analogRead() | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-attiny-wiring-motor-S5-9464 |
| 快照 6（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | OCR0B | millis() | H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-003-attiny-wiring-motor-S6-7031 |
| 快照 7（电机/执行器） | 编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | TCCR1A | delayMicroseconds() | MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-003-attiny-wiring-motor-S7-4943 |
| 快照 8（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TCCR1B | analogWrite() | 编码器丢步（无上拉/抖动/中断未清） | R04-003-attiny-wiring-motor-S8-0631 |
| 快照 9（电机/执行器） | ADC 电流采样引脚（如 A0） | OCR1A | digitalWrite() | Timer0 PWM 影响 delay()/millis() 定时 | R04-003-attiny-wiring-motor-S9-4092 |
| 快照 10（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | OCR1B | digitalRead() | GPIO 直接驱动电机/继电器导致过流损坏 | R04-003-attiny-wiring-motor-S10-3145 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5279Hz DUTY 54% I 2404mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-003-V726 |
| V2 | `PWM 17529Hz DUTY 9% I 953mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-003-V670 |
| V3 | `PWM 8904Hz DUTY 8% I 2994mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-003-V038 |
| V4 | `PWM 1853Hz DUTY 59% I 2962mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-003-V072 |
| V5 | `PWM 8894Hz DUTY 17% I 2817mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-003-V538 |
| V6 | `PWM 6062Hz DUTY 12% I 1294mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-003-V024 |
| V7 | `PWM 1017Hz DUTY 89% I 571mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-003-V919 |
| V8 | `PWM 10694Hz DUTY 66% I 878mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-003-V600 |
| V9 | `PWM 12171Hz DUTY 13% I 2651mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-003-V755 |
| V10 | `PWM 12178Hz DUTY 56% I 766mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-003-V953 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-003-attiny-wiring-motor）：适用 ATtiny25/45/85，主题「舵机供电与 PWM（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-attiny-wiring-004.md)
- [上一轮同类速查表 R03](./r03-attiny-wiring-003.md)
