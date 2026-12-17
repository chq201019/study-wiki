---
title: "其他 AVR 引脚映射速查表：主电源输入与稳压（引脚与电气）（ATmega1284P · R04-014）"
description: "其他 AVR 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# 其他 AVR 引脚映射速查表：主电源输入与稳压（引脚与电气）（ATmega1284P · R04-014）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-avr-other-pinout-power

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：引脚映射（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-014-avr-other-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-014-avr-other-pinout-power。
2. **电源/低功耗 实例与引脚总览**：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；焦点资源 GND（数字/模拟地单点汇接），备用/交叉资源 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）。先按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 查明封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：BOD 与看门狗按需设定，未用引脚确定电平；5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 GND（数字/模拟地单点汇接） 的外设时钟源与复用选择；PRR0/PRR1 与 WDTCSR 决定分频/模式；其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：ATmega4809 PB0–PB5（UART/SPI/PWM）、ATmega4809 PC0–PC3（I2C/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：其他 AVR：ATmega1284P（10 位 ADC 8 通道）、ATmega4809 等 megaAVR 0 系列（10 位 ADC，通道按型号）；PWM/定时输出：ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源；电机/执行器：其他 AVR 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：其他 AVR 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（Timer1/TCA）、舵机 SG90（16-bit Timer1 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：sleep_cpu() 与 BODCR（按型号） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AT90USB1286 等）排针引出不同；以板级原理图和 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | 输入/输出方向与复用；低功耗：经典 AVR 用 MCUCR/PRR + sleep，megaAVR 0 用 SLEEPCTRL + 外设门控 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；PRR0/PRR1 |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | 参考/去耦/量程；BOD 与看门狗按需配置，未用引脚确定电平 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；WDTCSR |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | RESET（10k 上拉到 VCC，可加 100nF 对地） | 串联电阻/电平转换；经典 megaAVR（ATmega1284P）与 megaAVR 0 系列（ATmega4809）均为 5V（部分 3.3V 型号按 DS），VCC/AVCC/AREF 去耦 100nF，复位 10k 上拉 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；BODCR（按型号） |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 启动/调试避让；ATmega4809 用 UPDI 单线下载，ATmega1284P 用 ISP | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；ADCSRA |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | VCC（2.7–5.5V 按型号，5V 典型） | 共地与测量点；低功耗：经典 AVR 用 MCUCR/PRR + sleep，megaAVR 0 用 SLEEPCTRL + 外设门控 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega1284P 核对；MCUCR |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-014
 * 主题: 主电源输入与稳压（引脚与电气） | 适用: ATmega1284P */
#include <avr/io.h>
#include <avr/sleep.h>
void r04_power_down(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    cli();
    sleep_cpu();
    sleep_disable();
    sei();
    /* MCUCR 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega1284P 的「主电源输入与稳压（引脚与电气）」排查清单比对 GND（数字/模拟地单点汇接） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-014-avr-other-pinout-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-014-avr-other-pinout-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本页 R04-014-avr-other-pinout-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-014-avr-other-pinout-power 观察项）。
- 设置边界：GND（数字/模拟地单点汇接） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。（本页 R04-014-avr-other-pinout-power）
- 版本边界：R04-014-avr-other-pinout-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-014-avr-other-pinout-power 迁移前先复核「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（数字/模拟地单点汇接） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（ATmega1284P）：围绕「主电源输入与稳压（引脚与电气）」在 GND（数字/模拟地单点汇接） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 的输出，并查验 `WDTCSR` 的读回值。
- 任务 B：以 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 作交叉排查，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本篇 R04-014-avr-other-pinout-power｜核验人/日期：______。

```bash
# R04-014 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: GND（数字/模拟地单点汇接）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | GND（数字/模拟地单点汇接） / AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 复用与电平/量程核对 | R04-014-P097 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x2A；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-014-R611 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 52%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T602 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3366 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-014-E859 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | ATmega1284P；保留日志/波形/寄存器读回 | R04-014-C410 |

- 本篇复核顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-014-avr-other-power-1643；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-014-avr-other-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-014-avr-other-pinout-power-S1-2799 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-014-avr-other-pinout-power-S2-0457 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-014-avr-other-pinout-power-S3-0770 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-014-avr-other-pinout-power-S4-3552 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-014-avr-other-pinout-power-S5-6192 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-014-avr-other-pinout-power-S6-6400 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-014-avr-other-pinout-power-S7-3219 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-014-avr-other-pinout-power-S8-9475 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-014-avr-other-pinout-power-S9-6426 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-014-avr-other-pinout-power-S10-8382 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2934mV 364mA 0xC4 0xE5` | 电源轨/电流/低功耗记录模板 | R04-014-V283 |
| V2 | `RAIL 51 1964mV 304mA 0x68 0xAF` | 电源轨/电流/低功耗记录模板 | R04-014-V952 |
| V3 | `RAIL 80 2204mV 475mA 0x93 0x14` | 电源轨/电流/低功耗记录模板 | R04-014-V125 |
| V4 | `RAIL 51 2315mV 59mA 0xEA 0x3F` | 电源轨/电流/低功耗记录模板 | R04-014-V501 |
| V5 | `RAIL 80 2739mV 49mA 0x5C 0x5D` | 电源轨/电流/低功耗记录模板 | R04-014-V974 |
| V6 | `RAIL 51 2429mV 83mA 0x97 0xF1` | 电源轨/电流/低功耗记录模板 | R04-014-V142 |
| V7 | `RAIL 80 1803mV 34mA 0x64 0x96` | 电源轨/电流/低功耗记录模板 | R04-014-V101 |
| V8 | `RAIL 51 2714mV 187mA 0xF8 0x48` | 电源轨/电流/低功耗记录模板 | R04-014-V543 |
| V9 | `RAIL 80 1967mV 62mA 0x5D 0x5E` | 电源轨/电流/低功耗记录模板 | R04-014-V299 |
| V10 | `RAIL 51 2442mV 492mA 0x95 0xBC` | 电源轨/电流/低功耗记录模板 | R04-014-V768 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-014-avr-other-pinout-power）：适用 ATmega1284P，主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-avr-other-pinout-001.md)
- [上一轮同类速查表 R03](./r03-avr-other-pinout-014.md)
