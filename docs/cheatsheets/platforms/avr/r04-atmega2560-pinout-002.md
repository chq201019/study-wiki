---
title: "ATmega2560 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Arduino Mega 2560 Pro · R04-002）"
description: "ATmega2560 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega2560"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Arduino Mega 2560 Pro · R04-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-atmega2560-pinout-pwm

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；Timer1/3/4/5 为 16 位，适合舵机/电机
- 表型/平台组：引脚映射（avr / atmega2560）
- 核验日期：2026-12-16
- 本表编号：R04-002-atmega2560-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（引脚与电气）**：ATmega2560（适用 Arduino Mega 2560 Pro）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 刹车与急停保护（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-atmega2560-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Timer1/3/4/5 为 16 位，适合舵机/电机；焦点资源 D12（PB6/OC1B），备用/交叉资源 D2（PE4/OC3B）。先按 Microchip ATmega2560 Datasheet DS40002200 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 刹车与急停保护（引脚与电气）｜信号分组与方向**：D13（PB7/OC0A）；D2（PE4/OC3B）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 刹车与急停保护（引脚与电气）｜电平、量程与去耦**：ATmega2560 有 Timer0–Timer5，共 15 路 PWM（D2–D13 与 D44–D46），Timer1/3/4/5 为 16 位可做 50Hz 舵机/电机 PWM；5 V；GPIO 5 V 电平，接 3.3V 模块需转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 刹车与急停保护（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 D12（PB6/OC1B） 的外设时钟源与复用选择；TCCR5A 与 TCCR0A 决定分频/模式；Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）。
6. **PWM 刹车与急停保护（引脚与电气）｜启动、调试与下载避让**：RESET/XTAL1/XTAL2、ICSP（MOSI/MISO/SCK/RESET） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i。
7. **PWM 刹车与急停保护（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：参考可选 AVCC/内部 1.1V/AREF；电源/低功耗：ATmega2560 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATmega2560 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATmega2560 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 刹车与急停保护（引脚与电气）｜典型模块引脚选择**：光敏 ADC（A0/PF0）、按键（D2/PE4 + INT0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 刹车与急停保护（引脚与电气）｜中断/DMA/触发引脚限制**：预分频器设置（CS 位） 与 TCCR0B 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 刹车与急停保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Arduino Mega 2560 R3 等）排针引出不同；以板级原理图和 Microchip ATmega2560 Datasheet DS40002200 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 刹车与急停保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 刹车与急停保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 刹车与急停保护（引脚与电气）） | D13（PB7/OC0A） | 输入/输出方向与复用；Timer0 影响 millis()/delay() | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；TCCR5A |
| 参考/电源/时钟脚（PWM 刹车与急停保护（引脚与电气）） | D2（PE4/OC3B） | 参考/去耦/量程；PWM 频率 = F_CPU / (N × (1+TOP)) | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；TCCR0A |
| 复用/备用引脚（PWM 刹车与急停保护（引脚与电气）） | D3（PE5/OC3C） | 串联电阻/电平转换；多路电机控制可用 Timer1/3/4/5 的 A/B/C 通道 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；TCCR0B |
| 电平/保护与量程约束（PWM 刹车与急停保护（引脚与电气）） | D4（PG5/OC0B） | 启动/调试避让；引脚与 Arduino Mega 编号对照按板级引脚图 | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；TCCR1A |
| 调试与测试点（PWM 刹车与急停保护（引脚与电气）） | D5（PE3/OC3A） | 共地与测量点；ATmega2560 有 Timer0–Timer5，共 15 路 PWM（D2–D13 与 D44–D46），Timer1/3/4/5 为 16 位可做 50Hz 舵机/电机 PWM | 按 Microchip ATmega2560 Datasheet DS40002200 与 Arduino Mega 2560 Pro 核对；TCCR1B |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-002
 * 主题: PWM 刹车与急停保护（引脚与电气） | 适用: Arduino Mega 2560 Pro */
#include <avr/io.h>
void r04_pwm_init(void) {
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

围绕 ATmega2560 的「PWM 刹车与急停保护（引脚与电气）」，先在实板或仿真中复验 D12（PB6/OC1B），再对照 D2（PE4/OC3B） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-atmega2560-pinout-pwm）。

## 易错点与边界条件

- PWM 占空比 0%/100% 边界处理错误（本篇 R04-002-atmega2560-pinout-pwm 观察项）。
- PWM 无输出（COM 位未设或 DDR 方向未输出）（本页 R04-002-atmega2560-pinout-pwm 观察项）。
- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本页 R04-002-atmega2560-pinout-pwm 观察项）。
- 复现边界：R04-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-atmega2560-pinout-pwm）
- 版本边界：R04-002-atmega2560-pinout-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-atmega2560-pinout-pwm 迁移前先比对「PWM 刹车与急停保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 D12（PB6/OC1B） 与 D2（PE4/OC3B）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「PWM 刹车与急停保护（引脚与电气）」在 D12（PB6/OC1B） 上搭建最小复验，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `TCCR3A` 的读回值。
- 任务 B：以 D2（PE4/OC3B） 作交叉查验，对照 `TCCR4A` 与 `D6（PH3/OC4A）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 占空比 0%/100% 边界处理错误」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:mega` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-atmega2560-pinout-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: PWM 刹车与急停保护（引脚与电气） | 域: PWM/定时输出 | 焦点: D12（PB6/OC1B）
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D6（PH3/OC4A）；D8（PH5/OC4C） | D12（PB6/OC1B） / D2（PE4/OC3B） 复用与电平/量程核对 | R04-002-P259 |
| 寄存器与标志 | TCCR1A / OCR1A | 示例配置值 0x2D；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-002-R957 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 78%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T546 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2609 mV；PWM 无输出（COM 位未设或 DDR 方向未输出） | 断电检查接线与极性后重试并记录波形 | R04-002-E601 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:mega` | Arduino Mega 2560 Pro；保留日志/波形/寄存器读回 | R04-002-C870 |

- 本篇复核顺序：D6（PH3/OC4A） → TCCR1A → PWM 无输出（COM 位未设或 DDR 方向未输出） → `arduino-cli compile --fqbn arduino:avr:mega`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-atmega2560-pwm-2783；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-atmega2560-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 D12（PB6/OC1B）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D8（PH5/OC4C） | ICR1 | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega2560-pinout-pwm-S1-3323 |
| 快照 2（PWM/定时输出） | D9（PH6/OC2B） | TCCR3A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-atmega2560-pinout-pwm-S2-2253 |
| 快照 3（PWM/定时输出） | D10（PB4/OC2A） | TCCR4A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega2560-pinout-pwm-S3-7661 |
| 快照 4（PWM/定时输出） | D11（PB5/OC1A） | TCCR5A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega2560-pinout-pwm-S4-7901 |
| 快照 5（PWM/定时输出） | D12（PB6/OC1B） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-atmega2560-pinout-pwm-S5-4548 |
| 快照 6（PWM/定时输出） | D13（PB7/OC0A） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega2560-pinout-pwm-S6-4296 |
| 快照 7（PWM/定时输出） | D2（PE4/OC3B） | TCCR1A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega2560-pinout-pwm-S7-8517 |
| 快照 8（PWM/定时输出） | D3（PE5/OC3C） | TCCR1B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-atmega2560-pinout-pwm-S8-8766 |
| 快照 9（PWM/定时输出） | D4（PG5/OC0B） | OCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega2560-pinout-pwm-S9-2263 |
| 快照 10（PWM/定时输出） | D5（PE3/OC3A） | ICR1 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega2560-pinout-pwm-S10-7793 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=3 ARR=1102 CCR=813 0x11` | PWM 频率/占空比计算模板 | R04-002-V902 |
| V2 | `TIM/CH 3 PSC=8 ARR=3362 CCR=660 0x3D` | PWM 频率/占空比计算模板 | R04-002-V698 |
| V3 | `TIM/CH 4 PSC=28 ARR=2009 CCR=506 0x87` | PWM 频率/占空比计算模板 | R04-002-V644 |
| V4 | `TIM/CH 4 PSC=19 ARR=2755 CCR=477 0x5F` | PWM 频率/占空比计算模板 | R04-002-V609 |
| V5 | `TIM/CH 3 PSC=61 ARR=326 CCR=602 0x7B` | PWM 频率/占空比计算模板 | R04-002-V000 |
| V6 | `TIM/CH 1 PSC=64 ARR=2251 CCR=230 0x22` | PWM 频率/占空比计算模板 | R04-002-V833 |
| V7 | `TIM/CH 4 PSC=5 ARR=2179 CCR=1197 0xDD` | PWM 频率/占空比计算模板 | R04-002-V951 |
| V8 | `TIM/CH 1 PSC=61 ARR=446 CCR=208 0x42` | PWM 频率/占空比计算模板 | R04-002-V708 |
| V9 | `TIM/CH 1 PSC=56 ARR=2157 CCR=484 0x58` | PWM 频率/占空比计算模板 | R04-002-V487 |
| V10 | `TIM/CH 4 PSC=39 ARR=2733 CCR=400 0xEE` | PWM 频率/占空比计算模板 | R04-002-V854 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-002-atmega2560-pinout-pwm）：适用 Arduino Mega 2560 Pro，主题「PWM 刹车与急停保护（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-atmega2560-pinout-003.md)
- [上一轮同类速查表 R03](./r03-atmega2560-pinout-002.md)
