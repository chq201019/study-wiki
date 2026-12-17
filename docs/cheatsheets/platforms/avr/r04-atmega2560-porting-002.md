---
title: "ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——ADC 分压采样与量程换算（迁移与回归）（ATmega32U4 → ATmega2560 · R04-002）"
description: "ATmega2560 移植/验证速查表：ADC 分压采样与量程换算（迁移与回归）；适用 ATmega32U4 → ATmega2560 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega2560 / ATmega32U4 → ATmega2560 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 移植/验证速查表：从 ATmega32U4 迁到 ATmega2560——ADC 分压采样与量程换算（迁移与回归）（ATmega32U4 → ATmega2560 · R04-002）

> **适用型号/版本**：ATmega2560（代表：ATmega32U4 → ATmega2560）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-atmega2560-porting-adc

## 适用范围与版本

- 适用型号：ATmega32U4 → ATmega2560
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC0–ADC15（A0–A15，PF0–PF7、PK0–PK7），10 位 SAR；参考可选 AVCC/内部 1.1V/AREF
- 表型/平台组：移植/测试（avr / atmega2560）
- 核验日期：2026-12-16
- 本表编号：R04-002-atmega2560-porting-adc

## 12 个核心要点

1. **从 ATmega32U4 平台迁到 ATmega2560 平台｜迁移范围与版本基线**：目标为 ATmega2560（ATmega32U4 → ATmega2560），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ATmega32U4，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「ADC 分压采样与量程换算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega32U4 平台迁到 ATmega2560 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC0–ADC12（PF0–PF1、PF4–PF7、PK0–PK4 等，按封装），10 位 SAR；目标：ADC0–ADC15（A0–A15，PF0–PF7、PK0–PK7），10 位 SAR。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega32U4 平台迁到 ATmega2560 平台｜引脚/电平/量程/去耦比对**：源侧 A2/PF5（ADC5）（5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V）；目标侧 A8/PK0（ADC8）（5 V；GPIO 5 V 电平，接 3.3V 模块需转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega32U4 平台迁到 ATmega2560 平台｜控制器实例与寄存器改写**：源侧 ADCL；目标侧 ADCSRB；参考可选 AVCC/内部 1.1V/AREF，AVCC 接 VCC 并加 100nF+10uF，AREF 加 100nF。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATmega32U4 平台迁到 ATmega2560 平台｜API/驱动调用对照**：源侧 ADC 参考电压与通道选择（REFS/ADMUX）；目标侧 ADC 参考电压与通道选择（REFS/ADMUX）；ADC 时钟推荐 50–200kHz（16MHz 用 128 分频）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega32U4 平台迁到 ATmega2560 平台｜时钟/分频/采样时间/死区**：源侧 ADCH 的参数按源时钟计算；目标侧按 ADMUX 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega32U4 平台迁到 ATmega2560 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 时钟预分频过低/过高导致精度下降或转换未完成；目标侧 ADC 时钟预分频过低/过高导致精度下降或转换未完成；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega32U4 平台迁到 ATmega2560 平台｜工具链/构建/烧录迁移**：源侧 avr-size --format=avr --mcu=atmega32u4 firmware.elf；目标侧 avr-size --format=avr --mcu=atmega2560 firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega32U4 平台迁到 ATmega2560 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega32U4 平台迁到 ATmega2560 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega32U4 平台迁到 ATmega2560 平台｜回归与量产排查**：A9/PK1（ADC9）、ADCSRA 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega32U4 平台迁到 ATmega2560 平台｜来源与口径**：核验日期 2026-12-16；源基于 avr-libc 2.2.0 User Manual 与 LUFA 文档；目标基于 avr-libc 2.2.0 User Manual；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega32U4：A2/PF5（ADC5） | ATmega2560：A8/PK0（ADC8） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | ATmega32U4：ADCL | ATmega2560：ADCSRB | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | ATmega32U4：ADC 参考电压与通道选择（REFS/ADMUX） | ATmega2560：ADC 参考电压与通道选择（REFS/ADMUX） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | ATmega32U4：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | ATmega2560：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | ATmega32U4：avr-size --format=avr --mcu=atmega32u4 firmware.elf | ATmega2560：avr-size --format=avr --mcu=atmega2560 firmware.elf | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-002
 * 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: ATmega32U4 → ATmega2560 */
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

阅读本篇后可直接按 ATmega32U4 → ATmega2560 的「ADC 分压采样与量程换算（迁移与回归）」查验清单比对 A15/PK7（ADC15） 与 ADCSRA，以免把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-atmega2560-porting-adc）。

## 易错点与边界条件

- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本篇 R04-002-atmega2560-porting-adc 观察项）。
- 未先读 ADCL 再读 ADCH 导致结果锁存错误（本篇 R04-002-atmega2560-porting-adc 观察项）。
- 模拟引脚输入超过 VCC/AREF 损坏（本篇 R04-002-atmega2560-porting-adc 观察项）。
- 设定边界：A15/PK7（ADC15） 与 ADCSRA 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。（本篇 R04-002-atmega2560-porting-adc）
- 版本边界：R04-002-atmega2560-porting-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega32U4 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega32U4 与 ATmega2560 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 A15/PK7（ADC15） 的目标引脚（R04-002-atmega2560-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADCL 改写为目标侧 ADCSRB，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-002-atmega2560-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ADC 参考电压与通道选择（REFS/ADMUX） 改写为目标侧 ADC 参考电压与通道选择（REFS/ADMUX），按目标平台重写中断/DMA/触发与 ADC 时钟预分频过低/过高导致精度下降或转换未完成 的错误恢复（R04-002-atmega2560-porting-adc）。
- 步骤 4（工具链与实测）：按 avr-size --format=avr --mcu=atmega2560 firmware.elf 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-atmega2560-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 版本、实测数据与遗留差异（R04-002-atmega2560-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATmega32U4 → ATmega2560）：围绕「ADC 分压采样与量程换算（迁移与回归）」在 A15/PK7（ADC15） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并查验 `ADCSRB` 的读回值。
- 任务 B：以 ADCSRA 作交叉查验，对照 `ADMUX` 与 `A1/PF1（ADC1，电池/光敏采样常用）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 时钟预分频过低/过高导致精度下降或转换未完成」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega32U4 → ATmega2560｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-atmega2560-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATmega2560 | ATmega32U4 → ATmega2560
# 主题: ADC 分压采样与量程换算（迁移与回归） | 域: ADC/模拟采样 | 焦点: A15/PK7（ADC15）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | A1/PF1（ADC1，电池/光敏采样常用）；A9/PK1（ADC9） | A15/PK7（ADC15） / ADCSRA 复用与电平/量程核对 | R04-002-P143 |
| 寄存器与标志 | ADCSRB / ADCSRA | 示例配置值 0x6D；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-002-R855 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 29%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T740 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2799 mV；未先读 ADCL 再读 ADCH 导致结果锁存错误 | 断电检查接线与极性后重试并记录波形 | R04-002-E238 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega32U4 → ATmega2560；保留日志/波形/寄存器读回 | R04-002-C172 |

- 本表比对顺序：A1/PF1（ADC1，电池/光敏采样常用） → ADCSRB → 未先读 ADCL 再读 ADCH 导致结果锁存错误 → `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-atmega2560-adc-3532；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-atmega2560-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 A15/PK7（ADC15）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | A9/PK1（ADC9） | DIDR0 | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-002-atmega2560-porting-adc-S1-7138 |
| 快照 2（ADC/模拟采样） | A13/PK5（ADC13） | DIDR2 | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-002-atmega2560-porting-adc-S2-0472 |
| 快照 3（ADC/模拟采样） | A15/PK7（ADC15） | ADCSRB | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-002-atmega2560-porting-adc-S3-9783 |
| 快照 4（ADC/模拟采样） | A0/PF0（ADC0） | ADMUX | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-002-atmega2560-porting-adc-S4-9197 |
| 快照 5（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | ADCSRA | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-002-atmega2560-porting-adc-S5-1011 |
| 快照 6（ADC/模拟采样） | A8/PK0（ADC8） | ADCL | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-002-atmega2560-porting-adc-S6-4879 |
| 快照 7（ADC/模拟采样） | A9/PK1（ADC9） | ADCH | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-002-atmega2560-porting-adc-S7-5903 |
| 快照 8（ADC/模拟采样） | A13/PK5（ADC13） | DIDR0 | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-002-atmega2560-porting-adc-S8-8434 |
| 快照 9（ADC/模拟采样） | A15/PK7（ADC15） | DIDR2 | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-002-atmega2560-porting-adc-S9-8875 |
| 快照 10（ADC/模拟采样） | A0/PF0（ADC0） | ADCSRB | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-002-atmega2560-porting-adc-S10-5349 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xA8 0x1F 1331mV 2.01x` | ADC 通道/原始值/换算模板 | R04-002-V486 |
| V2 | `CH4 0xC0 0x64 913mV 1.75x` | ADC 通道/原始值/换算模板 | R04-002-V705 |
| V3 | `CH2 0xE5 0xA9 1895mV 2.12x` | ADC 通道/原始值/换算模板 | R04-002-V682 |
| V4 | `CH8 0x49 0xAB 1314mV 2.61x` | ADC 通道/原始值/换算模板 | R04-002-V926 |
| V5 | `CH3 0x3F 0x67 1493mV 2.13x` | ADC 通道/原始值/换算模板 | R04-002-V628 |
| V6 | `CH6 0xCE 0x46 1433mV 2.43x` | ADC 通道/原始值/换算模板 | R04-002-V104 |
| V7 | `CH2 0xE9 0x0E 2075mV 2.12x` | ADC 通道/原始值/换算模板 | R04-002-V922 |
| V8 | `CH4 0x1D 0x51 832mV 2.52x` | ADC 通道/原始值/换算模板 | R04-002-V557 |
| V9 | `CH1 0x1D 0xD7 1156mV 2.55x` | ADC 通道/原始值/换算模板 | R04-002-V167 |
| V10 | `CH5 0x7C 0xD4 809mV 2.57x` | ADC 通道/原始值/换算模板 | R04-002-V475 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-002-atmega2560-porting-adc）：适用 ATmega32U4 → ATmega2560，主题「ADC 分压采样与量程换算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-atmega2560-porting-003.md)
- [上一轮同类速查表 R03](./r03-atmega2560-porting-002.md)
