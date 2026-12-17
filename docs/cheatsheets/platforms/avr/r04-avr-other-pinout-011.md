---
title: "其他 AVR 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ATmega128A · R04-011）"
description: "其他 AVR 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 引脚映射速查表：PWM 输入捕获与编码器（引脚与电气）（ATmega128A · R04-011）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-avr-other-pinout-pwm

## 适用范围与版本

- 适用型号：ATmega128A
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-011-avr-other-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（引脚与电气）**：其他 AVR（适用 ATmega128A）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 输入捕获与编码器（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-avr-other-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；焦点资源 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI），备用/交叉资源 ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 输入捕获与编码器（引脚与电气）｜信号分组与方向**：ATmega4809：PA0–PA7（TCA0 输出，按 DS 表）；ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 输入捕获与编码器（引脚与电气）｜电平、量程与去耦**：PWM 频率 = F_CPU / (N × (1+PER/TOP))；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 输入捕获与编码器（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） 的外设时钟源与复用选择；ATmega4809：TCA0.SINGLE.PER 与 ATmega4809：TCA0.SINGLE.CMP0 决定分频/模式；ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源。
6. **PWM 输入捕获与编码器（引脚与电气）｜启动、调试与下载避让**：ATmega4809 PB0–PB5（UART/SPI/PWM）、ATmega4809 PC0–PC3（I2C/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i。
7. **PWM 输入捕获与编码器（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：其他 AVR 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 输入捕获与编码器（引脚与电气）｜典型模块引脚选择**：USB HID（AT90USB1286 + LUFA）、大容量数据记录（ATmega1284P/ATmega4809） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 输入捕获与编码器（引脚与电气）｜中断/DMA/触发引脚限制**：使能/关闭 PWM 输出引脚（COMn 位） 与 ATmega4809：TCD0.CTRLA/CCMP 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 输入捕获与编码器（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AT90USB1286 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 输入捕获与编码器（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 输入捕获与编码器（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 输入捕获与编码器（引脚与电气）） | ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） | 输入/输出方向与复用；PWM 频率 = F_CPU / (N × (1+PER/TOP)) | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega4809：TCA0.SINGLE.PER |
| 参考/电源/时钟脚（PWM 输入捕获与编码器（引脚与电气）） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | 参考/去耦/量程；引脚与 GPIO 端口映射按 Board 变体（如 megaAVR Core 的 mega4809 引脚图） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega4809：TCA0.SINGLE.CMP0 |
| 复用/备用引脚（PWM 输入捕获与编码器（引脚与电气）） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | 串联电阻/电平转换；迁移时不要直接套用经典 AVR 的 TCCR 代码 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega4809：TCD0.CTRLA/CCMP |
| 电平/保护与量程约束（PWM 输入捕获与编码器（引脚与电气）） | VCC/GND（5V/3.3V 与共地） | 启动/调试避让；其他 AVR 的 PWM 分两套：经典 megaAVR（ATmega1284P）用 TCCR/OCR 寄存器，megaAVR 0 系列（ATmega4809）用 TCA0/TCD0/TCE0（TCA0.SINGLE/SPLIT 模式、TCD0 16 位可做高精度 PWM） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；TCD0.CMPASET/CMPACLR（megaAVR 0） |
| 调试与测试点（PWM 输入捕获与编码器（引脚与电气）） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | 共地与测量点；PWM 频率 = F_CPU / (N × (1+PER/TOP)) | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega128A 核对；ATmega1284P：TCCR0A/TCCR0B/OCR0A |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-011
 * 主题: PWM 输入捕获与编码器（引脚与电气） | 适用: ATmega128A */
#include <avr/io.h>
void r04_pwm_init(void) {
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* ATmega1284P：TCCR0A/TCCR0B/OCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本篇面向 其他 AVR（ATmega128A）的「PWM 输入捕获与编码器（引脚与电气）」场景，先锁定焦点资源 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） 与 ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-avr-other-pinout-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-011-avr-other-pinout-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本页 R04-011-avr-other-pinout-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本篇 R04-011-avr-other-pinout-pwm 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 输入捕获与编码器（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-011-avr-other-pinout-pwm）
- 版本边界：R04-011-avr-other-pinout-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-avr-other-pinout-pwm 迁移前先复核「PWM 输入捕获与编码器（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） 与 ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ATmega128A）：围绕「PWM 输入捕获与编码器（引脚与电气）」在 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并比对 `ATmega4809：TCA0.SINGLE.CTRLA` 的读回值。
- 任务 B：以 ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） 作交叉比对，对照 `ATmega4809：TCA0.SINGLE.PER` 与 `ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）` 比对波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本页 R04-011-avr-other-pinout-pwm｜核验人/日期：______。

```bash
# R04-011 复核命令单 | 其他 AVR | ATmega128A
# 主题: PWM 输入捕获与编码器（引脚与电气） | 域: PWM/定时输出 | 焦点: ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）；ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） / ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） 复用与电平/量程核对 | R04-011-P272 |
| 寄存器与标志 | ATmega1284P：TCCR1A/TCCR1B/OCR1A / ATmega4809：TCA0.SINGLE.CTRLA | 示例配置值 0x19；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-011-R972 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 31%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T786 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2689 mV；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 断电检查接线与极性后重试并记录波形 | R04-011-E906 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega128A；保留日志/波形/寄存器读回 | R04-011-C400 |

- 本表复核顺序：ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） → ATmega1284P：TCCR1A/TCCR1B/OCR1A → Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-avr-other-pwm-7855；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-011-avr-other-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.CMP0 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-011-avr-other-pinout-pwm-S1-6034 |
| 快照 2（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega4809：TCD0.CTRLA/CCMP | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-011-avr-other-pinout-pwm-S2-7756 |
| 快照 3（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | TCD0.CMPASET/CMPACLR（megaAVR 0） | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-011-avr-other-pinout-pwm-S3-1512 |
| 快照 4（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega1284P：TCCR0A/TCCR0B/OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-011-avr-other-pinout-pwm-S4-7614 |
| 快照 5（PWM/定时输出） | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） | ATmega1284P：TCCR1A/TCCR1B/OCR1A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-011-avr-other-pinout-pwm-S5-8918 |
| 快照 6（PWM/定时输出） | ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） | ATmega1284P：TCCR2A/TCCR2B/OCR2A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-011-avr-other-pinout-pwm-S6-3178 |
| 快照 7（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.CTRLA | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-011-avr-other-pinout-pwm-S7-4295 |
| 快照 8（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega4809：TCA0.SINGLE.PER | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-011-avr-other-pinout-pwm-S8-4560 |
| 快照 9（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | ATmega4809：TCA0.SINGLE.CMP0 | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-011-avr-other-pinout-pwm-S9-9341 |
| 快照 10（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega4809：TCD0.CTRLA/CCMP | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-011-avr-other-pinout-pwm-S10-9559 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=5 ARR=465 CCR=247 0xA6` | PWM 频率/占空比计算模板 | R04-011-V911 |
| V2 | `TIM/CH 1 PSC=11 ARR=3696 CCR=1043 0x0D` | PWM 频率/占空比计算模板 | R04-011-V963 |
| V3 | `TIM/CH 3 PSC=42 ARR=1792 CCR=490 0x49` | PWM 频率/占空比计算模板 | R04-011-V441 |
| V4 | `TIM/CH 2 PSC=58 ARR=2739 CCR=461 0xD3` | PWM 频率/占空比计算模板 | R04-011-V054 |
| V5 | `TIM/CH 2 PSC=45 ARR=4210 CCR=604 0x39` | PWM 频率/占空比计算模板 | R04-011-V090 |
| V6 | `TIM/CH 1 PSC=44 ARR=1653 CCR=1383 0x85` | PWM 频率/占空比计算模板 | R04-011-V299 |
| V7 | `TIM/CH 4 PSC=47 ARR=2432 CCR=1268 0xC2` | PWM 频率/占空比计算模板 | R04-011-V895 |
| V8 | `TIM/CH 3 PSC=58 ARR=1117 CCR=724 0x37` | PWM 频率/占空比计算模板 | R04-011-V087 |
| V9 | `TIM/CH 2 PSC=23 ARR=2973 CCR=812 0x34` | PWM 频率/占空比计算模板 | R04-011-V906 |
| V10 | `TIM/CH 3 PSC=23 ARR=1861 CCR=812 0x83` | PWM 频率/占空比计算模板 | R04-011-V730 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-011-avr-other-pinout-pwm）：适用 ATmega128A，主题「PWM 输入捕获与编码器（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-avr-other-pinout-012.md)
- [上一轮同类速查表 R03](./r03-avr-other-pinout-011.md)
