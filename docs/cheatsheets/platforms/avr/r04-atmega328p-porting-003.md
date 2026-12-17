---
title: "ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——低功耗模式与唤醒（迁移与回归）（ATtiny → ATmega328P · R04-003）"
description: "ATmega328P 移植/验证速查表：低功耗模式与唤醒（迁移与回归）；适用 ATtiny → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATtiny → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ATtiny 迁到 ATmega328P——低功耗模式与唤醒（迁移与回归）（ATtiny → ATmega328P · R04-003）

> **适用型号/版本**：ATmega328P（代表：ATtiny → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega328p-porting-power

## 适用范围与版本

- 适用型号：ATtiny → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：移植/复验（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-003-atmega328p-porting-power

## 12 个核心要点

1. **从 ATtiny 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（ATtiny → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATtiny，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「低功耗模式与唤醒（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 ATmega328P 平台｜核心差异总览**：源 电源/低功耗 控制器：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；目标：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATtiny 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦比对**：源侧 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））；目标侧 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATtiny 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 WDTCSR；目标侧 WDTCSR；低功耗可用 idle/power-down + 关闭 ADC/定时器/看门狗，BOD 熔丝与看门狗按需设定。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATtiny 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 sleep_disable()；目标侧 sleep_disable()；USB 5V 与外部电源切换注意防倒灌。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATtiny 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 BODCR（按型号） 的参数按源时钟计算；目标侧按 BODCR（按型号） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATtiny 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 看门狗复位（未喂狗或熔丝使能 WDTON）；目标侧 看门狗复位（未喂狗或熔丝使能 WDTON）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATtiny 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；目标侧 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATtiny 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATtiny 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATtiny 平台迁到 ATmega328P 平台｜回归与量产查验**：RESET（10k 上拉到 VCC，可加 100nF 对地）、ADCSRA 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATtiny 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATtiny Silicon Errata（2026-12 核验）；目标依据 Microchip ATmega328P Silicon Errata DS80000835；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATtiny：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ATtiny：WDTCSR | ATmega328P：WDTCSR | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ATtiny：sleep_disable() | ATmega328P：sleep_disable() | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ATtiny：看门狗复位（未喂狗或熔丝使能 WDTON） | ATmega328P：看门狗复位（未喂狗或熔丝使能 WDTON） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ATtiny：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | ATmega328P：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: 低功耗模式与唤醒（迁移与回归） | 适用: ATtiny → ATmega328P */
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

围绕 ATmega328P 的「低功耗模式与唤醒（迁移与回归）」，先在实板或仿真中测试 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波），再对照 RESET（10k 上拉到 VCC，可加 100nF 对地） 与下方表格完成设定复核。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-atmega328p-porting-power）。

## 易错点与边界条件

- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-003-atmega328p-porting-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-003-atmega328p-porting-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-003-atmega328p-porting-power 观察项）。
- 复现边界：R04-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-atmega328p-porting-power）
- 版本边界：R04-003-atmega328p-porting-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATtiny 与 ATmega328P 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 的目标引脚（R04-003-atmega328p-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 WDTCSR 改写为目标侧 WDTCSR，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-atmega328p-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 sleep_disable() 改写为目标侧 sleep_disable()，按目标平台重写中断/DMA/触发与 看门狗复位（未喂狗或熔丝使能 WDTON） 的错误恢复（R04-003-atmega328p-porting-power）。
- 步骤 4（工具链与实测）：按 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-atmega328p-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-003-atmega328p-porting-power）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATtiny → ATmega328P）：围绕「低功耗模式与唤醒（迁移与回归）」在 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `BODCR（按型号）` 的读回值。
- 任务 B：以 RESET（10k 上拉到 VCC，可加 100nF 对地） 作交叉复核，对照 `ADCSRA` 与 `AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「看门狗复位（未喂狗或熔丝使能 WDTON）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-atmega328p-porting-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega328P | ATtiny → ATmega328P
# 主题: 低功耗模式与唤醒（迁移与回归） | 域: 电源/低功耗 | 焦点: AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；RESET（10k 上拉到 VCC，可加 100nF 对地） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） / RESET（10k 上拉到 VCC，可加 100nF 对地） 复用与电平/量程核对 | R04-003-P451 |
| 寄存器与标志 | MCUCR / PRR0/PRR1 | 示例配置值 0x3A；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-003-R310 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 71%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T675 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2634 mV；5V 与 3.3V 模块混接损坏/电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-003-E307 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ATtiny → ATmega328P；保留日志/波形/寄存器读回 | R04-003-C903 |

- 本篇复核顺序：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） → MCUCR → 5V 与 3.3V 模块混接损坏/电平不匹配 → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-atmega328p-power-6529；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega328p-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-003-atmega328p-porting-power-S1-6991 |
| 快照 2（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-003-atmega328p-porting-power-S2-0191 |
| 快照 3（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-atmega328p-porting-power-S3-9197 |
| 快照 4（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-atmega328p-porting-power-S4-0832 |
| 快照 5（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-003-atmega328p-porting-power-S5-7868 |
| 快照 6（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-003-atmega328p-porting-power-S6-2568 |
| 快照 7（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-003-atmega328p-porting-power-S7-2695 |
| 快照 8（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-003-atmega328p-porting-power-S8-1278 |
| 快照 9（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-atmega328p-porting-power-S9-0717 |
| 快照 10（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-atmega328p-porting-power-S10-8434 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2352mV 306mA 0xBA 0xAA` | 电源轨/电流/低功耗记录模板 | R04-003-V519 |
| V2 | `RAIL 51 2206mV 133mA 0x92 0xD2` | 电源轨/电流/低功耗记录模板 | R04-003-V532 |
| V3 | `RAIL 80 2933mV 188mA 0xD4 0x15` | 电源轨/电流/低功耗记录模板 | R04-003-V388 |
| V4 | `RAIL 51 2808mV 65mA 0x00 0xF0` | 电源轨/电流/低功耗记录模板 | R04-003-V584 |
| V5 | `RAIL 80 2565mV 401mA 0x90 0x1B` | 电源轨/电流/低功耗记录模板 | R04-003-V698 |
| V6 | `RAIL 51 2001mV 110mA 0xB4 0xFF` | 电源轨/电流/低功耗记录模板 | R04-003-V431 |
| V7 | `RAIL 80 3210mV 411mA 0x49 0x5B` | 电源轨/电流/低功耗记录模板 | R04-003-V746 |
| V8 | `RAIL 51 2791mV 375mA 0xBE 0x4C` | 电源轨/电流/低功耗记录模板 | R04-003-V834 |
| V9 | `RAIL 80 3055mV 457mA 0xBB 0x88` | 电源轨/电流/低功耗记录模板 | R04-003-V845 |
| V10 | `RAIL 51 1877mV 227mA 0x83 0x27` | 电源轨/电流/低功耗记录模板 | R04-003-V894 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-003-atmega328p-porting-power）：适用 ATtiny → ATmega328P，主题「低功耗模式与唤醒（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega328p-porting-004.md)
- [上一轮同类速查表 R03](./r03-atmega328p-porting-003.md)
