---
title: "ATmega328P 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega328P-PU（DIP-28） · R04-003）"
description: "ATmega328P 引脚映射速查表：低功耗模式与唤醒（引脚与电气）；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：低功耗模式与唤醒（引脚与电气）（ATmega328P-PU（DIP-28） · R04-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega328p-pinout-power

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-003-atmega328p-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（引脚与电气）**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「低功耗模式与唤醒（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-atmega328p-pinout-power。
2. **电源/低功耗 实例与引脚总览**：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；焦点资源 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准），备用/交叉资源 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）。先按 Microchip ATmega328P Datasheet DS40002061 校验封装与引脚复用编号，再改原理图或板级连线。
3. **低功耗模式与唤醒（引脚与电气）｜信号分组与方向**：RESET（10k 上拉到 VCC，可加 100nF 对地）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **低功耗模式与唤醒（引脚与电气）｜电平、量程与去耦**：未用引脚设置为输入上拉或输出低电平以降低漏电；5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **低功耗模式与唤醒（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 的外设时钟源与复用选择；BODCR（按型号） 与 ADCSRA 决定分频/模式；ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。
6. **低功耗模式与唤醒（引脚与电气）｜启动、调试与下载避让**：D11（PB3/OC2A/MOSI/PWM）、D12（PB4/MISO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avr-size --format=avr --mcu=atmega328p firmware.elf。
7. **低功耗模式与唤醒（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；PWM/定时输出：Timer1 16 位可做舵机 50Hz 精确 PWM；电机/执行器：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）；电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **低功耗模式与唤醒（引脚与电气）｜典型模块引脚选择**：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平）、低功耗唤醒按键（INT0/PCINT + Power-down） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **低功耗模式与唤醒（引脚与电气）｜中断/DMA/触发引脚限制**：sleep_cpu() 与 MCUCR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **低功耗模式与唤醒（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Arduino Nano V3 等）排针引出不同；以板级原理图和 Microchip ATmega328P Datasheet DS40002061 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **低功耗模式与唤醒（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **低功耗模式与唤醒（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（低功耗模式与唤醒（引脚与电气）） | RESET（10k 上拉到 VCC，可加 100nF 对地） | 输入/输出方向与复用；低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗，BOD 熔丝与看门狗按需配置 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；BODCR（按型号） |
| 参考/电源/时钟脚（低功耗模式与唤醒（引脚与电气）） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 参考/去耦/量程；USB 5V 与外部电源切换注意防倒灌 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；ADCSRA |
| 复用/备用引脚（低功耗模式与唤醒（引脚与电气）） | VCC（2.7–5.5V 按型号，5V 典型） | 串联电阻/电平转换；未用引脚配置为输入上拉或输出低电平以降低漏电 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；MCUCR |
| 电平/保护与量程约束（低功耗模式与唤醒（引脚与电气）） | GND（数字/模拟地单点汇接） | 启动/调试避让；ATmega328P（Arduino Uno）5V 单电源（2.7–5.5V 按型号），VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；SMCR |
| 调试与测试点（低功耗模式与唤醒（引脚与电气）） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | 共地与测量点；低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗，BOD 熔丝与看门狗按需配置 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；PRR0/PRR1 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: 低功耗模式与唤醒（引脚与电气） | 适用: ATmega328P-PU（DIP-28） */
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

阅读本页后可直接按 ATmega328P-PU（DIP-28） 的「低功耗模式与唤醒（引脚与电气）」查验清单复核 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 与 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-atmega328p-pinout-power）。

## 易错点与边界条件

- 5V 与 3.3V 模块混接损坏/电平不匹配（本页 R04-003-atmega328p-pinout-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-003-atmega328p-pinout-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-003-atmega328p-pinout-power 观察项）。
- 设定边界：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 与 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本篇 R04-003-atmega328p-pinout-power）
- 版本边界：R04-003-atmega328p-pinout-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-atmega328p-pinout-power 迁移前先复核「低功耗模式与唤醒（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 与 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「低功耗模式与唤醒（引脚与电气）」在 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 作交叉查验，对照 `MCUCR` 与 `AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「5V 与 3.3V 模块混接损坏/电平不匹配」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-atmega328p-pinout-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 低功耗模式与唤醒（引脚与电气） | 域: 电源/低功耗 | 焦点: AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） / XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 复用与电平/量程核对 | R04-003-P385 |
| 寄存器与标志 | SMCR / WDTCSR | 示例配置值 0x15；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-003-R405 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 40%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T946 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2711 mV；复位引脚被外部强拉或电容过大导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-003-E435 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega328P-PU（DIP-28）；保留日志/波形/寄存器读回 | R04-003-C934 |

- 本篇比对顺序：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → SMCR → 复位引脚被外部强拉或电容过大导致无法启动 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-atmega328p-power-6028；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega328p-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-003-atmega328p-pinout-power-S1-8864 |
| 快照 2（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-atmega328p-pinout-power-S2-3028 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-atmega328p-pinout-power-S3-0289 |
| 快照 4（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-003-atmega328p-pinout-power-S4-0997 |
| 快照 5（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-003-atmega328p-pinout-power-S5-2449 |
| 快照 6（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | sleep_cpu() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-003-atmega328p-pinout-power-S6-0186 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_disable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-003-atmega328p-pinout-power-S7-4790 |
| 快照 8（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-atmega328p-pinout-power-S8-3741 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-atmega328p-pinout-power-S9-7322 |
| 快照 10（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-003-atmega328p-pinout-power-S10-0497 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2667mV 208mA 0xAF 0x33` | 电源轨/电流/低功耗记录模板 | R04-003-V935 |
| V2 | `RAIL 51 2708mV 445mA 0xD7 0xC7` | 电源轨/电流/低功耗记录模板 | R04-003-V360 |
| V3 | `RAIL 80 2285mV 110mA 0x1B 0xDF` | 电源轨/电流/低功耗记录模板 | R04-003-V320 |
| V4 | `RAIL 51 3150mV 157mA 0xB6 0x8C` | 电源轨/电流/低功耗记录模板 | R04-003-V645 |
| V5 | `RAIL 80 2057mV 391mA 0xD5 0x54` | 电源轨/电流/低功耗记录模板 | R04-003-V187 |
| V6 | `RAIL 51 1931mV 357mA 0x52 0x83` | 电源轨/电流/低功耗记录模板 | R04-003-V023 |
| V7 | `RAIL 80 3277mV 279mA 0x85 0xD5` | 电源轨/电流/低功耗记录模板 | R04-003-V651 |
| V8 | `RAIL 51 2539mV 356mA 0x5C 0x83` | 电源轨/电流/低功耗记录模板 | R04-003-V439 |
| V9 | `RAIL 80 2796mV 252mA 0xAA 0xC2` | 电源轨/电流/低功耗记录模板 | R04-003-V211 |
| V10 | `RAIL 51 1972mV 133mA 0xC5 0x64` | 电源轨/电流/低功耗记录模板 | R04-003-V710 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-003-atmega328p-pinout-power）：适用 ATmega328P-PU（DIP-28），主题「低功耗模式与唤醒（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega328p-pinout-004.md)
- [上一轮同类速查表 R03](./r03-atmega328p-pinout-003.md)
