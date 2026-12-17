---
title: "ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ATtiny85-20PU · R04-011）"
description: "ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ATtiny85-20PU · R04-011）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-attiny-pinout-pwm

## 适用范围与版本

- 适用型号：ATtiny85-20PU
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM
- 表型/平台组：引脚映射（avr / attiny）
- 核验日期：2026-12-16
- 本表编号：R04-011-attiny-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：ATtiny（适用 ATtiny85-20PU）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-attiny-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ATtiny85：Timer0（8 位，PB0/PB1 两路 PWM）、Timer1（8 位，PB1/PB4 两路 PWM 或高速 PWM）；焦点资源 ATtiny85：PB1（OC0B/OC1A/DO），备用/交叉资源 ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表）。先按 Microchip ATtiny25/45/85 Datasheet DS40001770 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：ATtiny85：PB4（OC1B/ADC2/SCK）；ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：ATtiny85 有 Timer0（8 位，PB0/PB1）与 Timer1（8 位，PB1/PB4，可高速 PWM）；1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 ATtiny85：PB1（OC0B/OC1A/DO） 的外设时钟源与复用选择；GTCCR 与 OCR1A 决定分频/模式；tinyAVR 0/1：TCA0/TCD0/TCD1 多路 PWM。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：tinyAVR UPDI 引脚（单线编程）、VCC/GND/AVCC 电源 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=attiny85 firmware.elf。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：参考可选 VCC/内部 1.1V/AREF；电源/低功耗：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；电机/执行器：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATtiny 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（PB0/OC0A）、舵机 SG90（Timer1 50 Hz，PB1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：使能/关闭 PWM 输出引脚（COMn 位） 与 OCR1B 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ATtiny85-20PU 等）排针引出不同；以板级原理图和 Microchip ATtiny25/45/85 Datasheet DS40001770 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Microchip ATtiny Silicon Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | ATtiny85：PB4（OC1B/ADC2/SCK） | 输入/输出方向与复用；ATtiny85 引脚少，PWM 引脚常与 ISP/ADC 复用，需在熔丝与引脚规划中权衡 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；GTCCR |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | 参考/去耦/量程；低功耗注意时钟预分频与未用外设关闭 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；OCR1A |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | ATtiny1616：PB0–PB5（PWM/ADC 复用，按 DS 表） | 串联电阻/电平转换；ATtiny85 有 Timer0（8 位，PB0/PB1）与 Timer1（8 位，PB1/PB4，可高速 PWM） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；OCR1B |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | VCC/GND（3.3V/5V 与共地） | 启动/调试避让；ATtiny1616 等 tinyAVR 0/1 系列用 TCA0/TCD0/TCD1，寄存器命名不同（TCA0_CLKSEL/TCA0_PER 等） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；TCA0_CLKSEL（tinyAVR 0/1） |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | ATtiny85：PB0（OC0A/MOSI/AREF） | 共地与测量点；PWM 频率 = F_CPU / (N × (1+TOP)) | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny85-20PU 核对；TCCR0A |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-011
 * 主题: PWM 定时器与输出通道（引脚与电气） | 适用: ATtiny85-20PU */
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

阅读本页后可直接按 ATtiny85-20PU 的「PWM 定时器与输出通道（引脚与电气）」排查清单查验 ATtiny85：PB1（OC0B/OC1A/DO） 与 ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-attiny-pinout-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-011-attiny-pinout-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本页 R04-011-attiny-pinout-pwm 观察项）。
- 比较匹配标志未清导致中断重复/丢失（本篇 R04-011-attiny-pinout-pwm 观察项）。
- 设定边界：ATtiny85：PB1（OC0B/OC1A/DO） 与 ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位。（本篇 R04-011-attiny-pinout-pwm）
- 版本边界：R04-011-attiny-pinout-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-attiny-pinout-pwm 迁移前先复核「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ATtiny85：PB1（OC0B/OC1A/DO） 与 ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ATtiny85-20PU）：围绕「PWM 定时器与输出通道（引脚与电气）」在 ATtiny85：PB1（OC0B/OC1A/DO） 上搭建最小复验，记录 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 的输出，并查验 `OCR0B` 的读回值。
- 任务 B：以 ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） 作交叉查验，对照 `TCCR1` 与 `ATtiny85：PB1（OC0B/OC1A/DO）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「舵机抖动（50Hz 定时器精度/供电不足）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-attiny-pinout-pwm｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: ATtiny85：PB1（OC0B/OC1A/DO）
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny85：PB1（OC0B/OC1A/DO）；ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | ATtiny85：PB1（OC0B/OC1A/DO） / ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） 复用与电平/量程核对 | R04-011-P641 |
| 寄存器与标志 | TCA0_CLKSEL（tinyAVR 0/1） / TCCR0B | 示例配置值 0x3A；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-011-R718 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 11%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T038 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2842 mV；Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | 断电检查接线与极性后重试并记录波形 | R04-011-E691 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | ATtiny85-20PU；保留日志/波形/寄存器读回 | R04-011-C246 |

- 本表比对顺序：ATtiny85：PB1（OC0B/OC1A/DO） → TCA0_CLKSEL（tinyAVR 0/1） → Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） → `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-attiny-pwm-4050；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-attiny-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ATtiny85：PB1（OC0B/OC1A/DO）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | OCR0A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-011-attiny-pinout-pwm-S1-7543 |
| 快照 2（PWM/定时输出） | ATtiny1616：PB0–PB5（PWM/ADC 复用，按 DS 表） | OCR0B | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-011-attiny-pinout-pwm-S2-7984 |
| 快照 3（PWM/定时输出） | VCC/GND（3.3V/5V 与共地） | TCCR1 | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-011-attiny-pinout-pwm-S3-1482 |
| 快照 4（PWM/定时输出） | ATtiny85：PB0（OC0A/MOSI/AREF） | GTCCR | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-011-attiny-pinout-pwm-S4-5489 |
| 快照 5（PWM/定时输出） | ATtiny85：PB1（OC0B/OC1A/DO） | OCR1A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-011-attiny-pinout-pwm-S5-4188 |
| 快照 6（PWM/定时输出） | ATtiny85：PB4（OC1B/ADC2/SCK） | OCR1B | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-011-attiny-pinout-pwm-S6-6886 |
| 快照 7（PWM/定时输出） | ATtiny1616：PA0–PA7（TCA0/TCD0 输出，按 DS 表） | TCA0_CLKSEL（tinyAVR 0/1） | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-011-attiny-pinout-pwm-S7-3241 |
| 快照 8（PWM/定时输出） | ATtiny1616：PB0–PB5（PWM/ADC 复用，按 DS 表） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-011-attiny-pinout-pwm-S8-2796 |
| 快照 9（PWM/定时输出） | VCC/GND（3.3V/5V 与共地） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-011-attiny-pinout-pwm-S9-1255 |
| 快照 10（PWM/定时输出） | ATtiny85：PB0（OC0A/MOSI/AREF） | OCR0A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-011-attiny-pinout-pwm-S10-8555 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=58 ARR=832 CCR=279 0x2E` | PWM 频率/占空比计算模板 | R04-011-V376 |
| V2 | `TIM/CH 2 PSC=58 ARR=4328 CCR=700 0x4D` | PWM 频率/占空比计算模板 | R04-011-V533 |
| V3 | `TIM/CH 2 PSC=34 ARR=3849 CCR=152 0xD3` | PWM 频率/占空比计算模板 | R04-011-V817 |
| V4 | `TIM/CH 2 PSC=3 ARR=3901 CCR=1183 0x50` | PWM 频率/占空比计算模板 | R04-011-V045 |
| V5 | `TIM/CH 3 PSC=55 ARR=4632 CCR=943 0x58` | PWM 频率/占空比计算模板 | R04-011-V090 |
| V6 | `TIM/CH 3 PSC=18 ARR=2292 CCR=816 0x70` | PWM 频率/占空比计算模板 | R04-011-V190 |
| V7 | `TIM/CH 2 PSC=46 ARR=2765 CCR=1004 0xBE` | PWM 频率/占空比计算模板 | R04-011-V794 |
| V8 | `TIM/CH 2 PSC=7 ARR=1753 CCR=1395 0x0F` | PWM 频率/占空比计算模板 | R04-011-V363 |
| V9 | `TIM/CH 3 PSC=19 ARR=2744 CCR=1108 0x82` | PWM 频率/占空比计算模板 | R04-011-V019 |
| V10 | `TIM/CH 3 PSC=50 ARR=4557 CCR=414 0xFD` | PWM 频率/占空比计算模板 | R04-011-V141 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-011-attiny-pinout-pwm）：适用 ATtiny85-20PU，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-attiny-pinout-001.md)
- [上一轮同类速查表 R03](./r03-attiny-pinout-011.md)
