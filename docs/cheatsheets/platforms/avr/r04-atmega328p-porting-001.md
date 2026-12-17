---
title: "ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——复位与上电时序（迁移与回归）（STM32F1 → ATmega328P · R04-001）"
description: "ATmega328P 移植/验证速查表：复位与上电时序（迁移与回归）；适用 STM32F1 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / STM32F1 → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——复位与上电时序（迁移与回归）（STM32F1 → ATmega328P · R04-001）

> **适用型号/版本**：ATmega328P（代表：STM32F1 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-atmega328p-porting-power

## 适用范围与版本

- 适用型号：STM32F1 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：移植/测试（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-001-atmega328p-porting-power

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「复位与上电时序（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦比对**：源侧 3V3/5V/GND（板级供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 RCC_CSR；目标侧 ADCSRA；未用引脚设置为输入上拉或输出低电平以降低漏电。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_PWR_PVD_Config()；目标侧 sleep_enable()；ATmega328P（Arduino Uno）5V 单电源（2.7–5.5V 按型号），VCC/AVCC/AREF 去耦，16MHz 晶振，复位 10k 上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB2ENR 的参数按源时钟计算；目标侧按 MCUCR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 复位引脚被外部强拉或电容过大导致无法启动；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产排查**：VCC（2.7–5.5V 按型号，5V 典型）、SMCR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：3V3/5V/GND（板级供电与共地） | ATmega328P：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：RCC_CSR | ATmega328P：ADCSRA | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_PWR_PVD_Config() | ATmega328P：sleep_enable() | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | ATmega328P：复位引脚被外部强拉或电容过大导致无法启动 | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「复位与上电时序（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-001
 * 主题: 复位与上电时序（迁移与回归） | 适用: STM32F1 → ATmega328P */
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

处理 ATmega328P（STM32F1 → ATmega328P）的「复位与上电时序（迁移与回归）」时，把 RESET（10k 上拉到 VCC，可加 100nF 对地） 作为入口、MCUCR 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-atmega328p-porting-power）。

## 易错点与边界条件

- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-001-atmega328p-porting-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-001-atmega328p-porting-power 观察项）。
- AVCC/AREF 去耦不足导致 ADC 噪声大（本篇 R04-001-atmega328p-porting-power 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 RESET（10k 上拉到 VCC，可加 100nF 对地） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-atmega328p-porting-power）
- 版本边界：R04-001-atmega328p-porting-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RESET（10k 上拉到 VCC，可加 100nF 对地） 的目标引脚（R04-001-atmega328p-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_CSR 改写为目标侧 ADCSRA，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-001-atmega328p-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_PVD_Config() 改写为目标侧 sleep_enable()，按目标平台重写中断/DMA/触发与 复位引脚被外部强拉或电容过大导致无法启动 的错误恢复（R04-001-atmega328p-porting-power）。
- 步骤 4（工具链与实测）：按 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-atmega328p-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-001-atmega328p-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 → ATmega328P）：围绕「复位与上电时序（迁移与回归）」在 RESET（10k 上拉到 VCC，可加 100nF 对地） 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `MCUCR` 的读回值。
- 任务 B：以 MCUCR 作交叉查验，对照 `SMCR` 与 `RESET（10k 上拉到 VCC，可加 100nF 对地）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「复位引脚被外部强拉或电容过大导致无法启动」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-atmega328p-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATmega328P | STM32F1 → ATmega328P
# 主题: 复位与上电时序（迁移与回归） | 域: 电源/低功耗 | 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RESET（10k 上拉到 VCC，可加 100nF 对地）；VCC（2.7–5.5V 按型号，5V 典型） | RESET（10k 上拉到 VCC，可加 100nF 对地） / MCUCR 复用与电平/量程核对 | R04-001-P069 |
| 寄存器与标志 | PRR0/PRR1 / BODCR（按型号） | 示例配置值 0x48；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-001-R770 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 24%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T131 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3067 mV；Brownout/复位（电源跌落或电机/继电器瞬态电流大） | 断电检查接线与极性后重试并记录波形 | R04-001-E579 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | STM32F1 → ATmega328P；保留日志/波形/寄存器读回 | R04-001-C544 |

- 本表查验顺序：RESET（10k 上拉到 VCC，可加 100nF 对地） → PRR0/PRR1 → Brownout/复位（电源跌落或电机/继电器瞬态电流大） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-atmega328p-power-1491；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-atmega328p-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RESET（10k 上拉到 VCC，可加 100nF 对地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-atmega328p-porting-power-S1-2128 |
| 快照 2（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-atmega328p-porting-power-S2-8696 |
| 快照 3（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-atmega328p-porting-power-S3-8516 |
| 快照 4（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-001-atmega328p-porting-power-S4-7023 |
| 快照 5（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-001-atmega328p-porting-power-S5-4951 |
| 快照 6（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-atmega328p-porting-power-S6-4783 |
| 快照 7（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-atmega328p-porting-power-S7-1230 |
| 快照 8（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-atmega328p-porting-power-S8-0420 |
| 快照 9（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-atmega328p-porting-power-S9-0307 |
| 快照 10（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-001-atmega328p-porting-power-S10-8016 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2499mV 82mA 0x2C 0x98` | 电源轨/电流/低功耗记录模板 | R04-001-V521 |
| V2 | `RAIL 51 3182mV 241mA 0x6C 0x97` | 电源轨/电流/低功耗记录模板 | R04-001-V383 |
| V3 | `RAIL 80 3161mV 228mA 0xD0 0x44` | 电源轨/电流/低功耗记录模板 | R04-001-V509 |
| V4 | `RAIL 51 2848mV 346mA 0xE8 0xC5` | 电源轨/电流/低功耗记录模板 | R04-001-V972 |
| V5 | `RAIL 80 2786mV 57mA 0xAA 0x70` | 电源轨/电流/低功耗记录模板 | R04-001-V241 |
| V6 | `RAIL 51 2137mV 182mA 0x30 0x7F` | 电源轨/电流/低功耗记录模板 | R04-001-V832 |
| V7 | `RAIL 80 2382mV 411mA 0x4F 0x4D` | 电源轨/电流/低功耗记录模板 | R04-001-V643 |
| V8 | `RAIL 51 2431mV 263mA 0x86 0x20` | 电源轨/电流/低功耗记录模板 | R04-001-V089 |
| V9 | `RAIL 80 3003mV 332mA 0xF6 0xE6` | 电源轨/电流/低功耗记录模板 | R04-001-V600 |
| V10 | `RAIL 51 3012mV 163mA 0x5E 0x24` | 电源轨/电流/低功耗记录模板 | R04-001-V246 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-001-atmega328p-porting-power）：适用 STM32F1 → ATmega328P，主题「复位与上电时序（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-atmega328p-porting-002.md)
- [上一轮同类速查表 R03](./r03-atmega328p-porting-001.md)
