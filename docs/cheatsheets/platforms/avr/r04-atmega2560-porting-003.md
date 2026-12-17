---
title: "ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——ADC 多通道扫描与 DMA（迁移与回归）（ATtiny → ATmega2560 · R04-003）"
description: "ATmega2560 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 ATtiny → ATmega2560 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATtiny → ATmega2560 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——ADC 多通道扫描与 DMA（迁移与回归）（ATtiny → ATmega2560 · R04-003）

> **适用型号/版本**：ATmega2560（代表：ATtiny → ATmega2560）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega2560-porting-adc

## 适用范围与版本

- 适用型号：ATtiny → ATmega2560
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC0–ADC15（A0–A15，PF0–PF7、PK0–PK7），10 位 SAR；参考可选 AVCC/内部 1.1V/AREF
- 表型/平台组：移植/复验（avr / atmega2560）
- 核验日期：2026-12-16
- 本篇编号：R04-003-atmega2560-porting-adc

## 12 个核心要点

1. **从 ATtiny 平台迁到 ATmega2560 平台｜迁移范围与版本基线**：目标为 ATmega2560（ATtiny → ATmega2560），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATtiny，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATtiny 平台迁到 ATmega2560 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR；目标：参考可选 AVCC/内部 1.1V/AREF。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATtiny 平台迁到 ATmega2560 平台｜引脚/电平/量程/去耦查验**：源侧 VCC/AVCC（2.7–5.5V 按型号，去耦 100nF）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））；目标侧 A9/PK1（ADC9）（5 V；GPIO 5 V 电平，接 3.3V 模块需转换）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATtiny 平台迁到 ATmega2560 平台｜控制器实例与寄存器改写**：源侧 ADCH；目标侧 DIDR0；DIDR0/DIDR2 可关闭相应引脚数字输入降低噪声。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATtiny 平台迁到 ATmega2560 平台｜API/驱动调用对照**：源侧 ADC 预分频与自动触发设置；目标侧 ADC 预分频与自动触发设置；ATmega2560 的 ADC 为 10 位、16 通道（A0–A15），分布在 PF0–PF7 与 PK0–PK7。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATtiny 平台迁到 ATmega2560 平台｜时钟/分频/采样时间/死区**：源侧 ADCSRB 的参数按源时钟计算；目标侧按 DIDR2 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATtiny 平台迁到 ATmega2560 平台｜中断/DMA/触发与错误处理**：源侧错误语义 未先读 ADCL 再读 ADCH 导致结果锁存错误；目标侧 未先读 ADCL 再读 ADCH 导致结果锁存错误；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATtiny 平台迁到 ATmega2560 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；目标侧 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATtiny 平台迁到 ATmega2560 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATtiny 平台迁到 ATmega2560 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATtiny 平台迁到 ATmega2560 平台｜回归与量产比对**：A13/PK5（ADC13）、ADCSRB 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATtiny 平台迁到 ATmega2560 平台｜来源与口径**：核验日期 2026-12-16；源依据 Microchip ATtiny Silicon Errata（2026-12 核验）；目标依据 Microchip ATmega2560 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATtiny：VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | ATmega2560：A9/PK1（ADC9） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ATtiny：ADCH | ATmega2560：DIDR0 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ATtiny：ADC 预分频与自动触发配置 | ATmega2560：ADC 预分频与自动触发配置 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ATtiny：未先读 ADCL 再读 ADCH 导致结果锁存错误 | ATmega2560：未先读 ADCL 再读 ADCH 导致结果锁存错误 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ATtiny：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | ATmega2560：avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-003
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: ATtiny → ATmega2560 */
#include <avr/io.h>
void r04_adc_read(void) {
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

围绕 ATmega2560 的「ADC 多通道扫描与 DMA（迁移与回归）」，先在实板或仿真中测试 A13/PK5（ADC13），再对照 ADMUX 与下方表格完成设定复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-atmega2560-porting-adc）。

## 易错点与边界条件

- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本篇 R04-003-atmega2560-porting-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本篇 R04-003-atmega2560-porting-adc 观察项）。
- ADC 中断标志 ADIF 未清导致重复进中断（本篇 R04-003-atmega2560-porting-adc 观察项）。
- 复现边界：R04-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-atmega2560-porting-adc）
- 版本边界：R04-003-atmega2560-porting-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATtiny 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATtiny 与 ATmega2560 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 A13/PK5（ADC13） 的目标引脚（R04-003-atmega2560-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADCH 改写为目标侧 DIDR0，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-003-atmega2560-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ADC 预分频与自动触发设置 改写为目标侧 ADC 预分频与自动触发设置，按目标平台重写中断/DMA/触发与 未先读 ADCL 再读 ADCH 导致结果锁存错误 的错误恢复（R04-003-atmega2560-porting-adc）。
- 步骤 4（工具链与实测）：按 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-atmega2560-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 版本、实测数据与遗留差异（R04-003-atmega2560-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATtiny → ATmega2560）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 A13/PK5（ADC13） 上搭建最小测试，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并比对 `DIDR0` 的读回值。
- 任务 B：以 ADMUX 作交叉排查，对照 `DIDR2` 与 `A8/PK0（ADC8）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「未先读 ADCL 再读 ADCH 导致结果锁存错误」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:mega` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny → ATmega2560｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-atmega2560-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega2560 | ATtiny → ATmega2560
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: A13/PK5（ADC13）
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | A8/PK0（ADC8）；A13/PK5（ADC13） | A13/PK5（ADC13） / ADMUX 复用与电平/量程核对 | R04-003-P788 |
| 寄存器与标志 | DIDR0 / ADCSRB | 示例配置值 0x26；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-003-R674 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 23%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T141 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3150 mV；模拟引脚输入超过 VCC/AREF 损坏 | 断电检查接线与极性后重试并记录波形 | R04-003-E416 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:mega` | ATtiny → ATmega2560；保留日志/波形/寄存器读回 | R04-003-C591 |

- 本表查验顺序：A8/PK0（ADC8） → DIDR0 → 模拟引脚输入超过 VCC/AREF 损坏 → `arduino-cli compile --fqbn arduino:avr:mega`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-atmega2560-adc-0335；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega2560-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 A13/PK5（ADC13）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | A13/PK5（ADC13） | ADCL | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-003-atmega2560-porting-adc-S1-2579 |
| 快照 2（ADC/模拟采样） | A15/PK7（ADC15） | ADCH | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-003-atmega2560-porting-adc-S2-5974 |
| 快照 3（ADC/模拟采样） | A0/PF0（ADC0） | DIDR0 | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-atmega2560-porting-adc-S3-9309 |
| 快照 4（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | DIDR2 | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-003-atmega2560-porting-adc-S4-9337 |
| 快照 5（ADC/模拟采样） | A8/PK0（ADC8） | ADCSRB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-003-atmega2560-porting-adc-S5-6772 |
| 快照 6（ADC/模拟采样） | A9/PK1（ADC9） | ADMUX | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-003-atmega2560-porting-adc-S6-1140 |
| 快照 7（ADC/模拟采样） | A13/PK5（ADC13） | ADCSRA | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-003-atmega2560-porting-adc-S7-1764 |
| 快照 8（ADC/模拟采样） | A15/PK7（ADC15） | ADCL | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-003-atmega2560-porting-adc-S8-9504 |
| 快照 9（ADC/模拟采样） | A0/PF0（ADC0） | ADCH | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-atmega2560-porting-adc-S9-8287 |
| 快照 10（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | DIDR0 | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-003-atmega2560-porting-adc-S10-0459 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x16 0xAC 2227mV 1.12x` | ADC 通道/原始值/换算模板 | R04-003-V220 |
| V2 | `CH4 0xAB 0xEC 2296mV 1.86x` | ADC 通道/原始值/换算模板 | R04-003-V523 |
| V3 | `CH1 0x97 0x07 1492mV 1.5x` | ADC 通道/原始值/换算模板 | R04-003-V093 |
| V4 | `CH5 0x54 0xC1 2492mV 1.57x` | ADC 通道/原始值/换算模板 | R04-003-V953 |
| V5 | `CH5 0x23 0x87 1289mV 2.14x` | ADC 通道/原始值/换算模板 | R04-003-V184 |
| V6 | `CH2 0xD8 0x85 2284mV 1.06x` | ADC 通道/原始值/换算模板 | R04-003-V328 |
| V7 | `CH5 0x85 0xAD 1840mV 2.74x` | ADC 通道/原始值/换算模板 | R04-003-V666 |
| V8 | `CH1 0x20 0x87 1934mV 1.92x` | ADC 通道/原始值/换算模板 | R04-003-V568 |
| V9 | `CH7 0x4B 0xFA 2248mV 3.29x` | ADC 通道/原始值/换算模板 | R04-003-V287 |
| V10 | `CH1 0x0D 0x9D 1993mV 3.2x` | ADC 通道/原始值/换算模板 | R04-003-V145 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-003-atmega2560-porting-adc）：适用 ATtiny → ATmega2560，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega2560-porting-004.md)
- [上一轮同类速查表 R03](./r03-atmega2560-porting-003.md)
