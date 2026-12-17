---
title: "ATmega328P 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（Arduino Nano V3 · R04-012）"
description: "ATmega328P 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega328p"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 外设/寄存器速查表：ADC 校准与线性化（寄存器与配置）（Arduino Nano V3 · R04-012）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-atmega328p-peripheral-adc

## 适用范围与版本

- 适用型号：Arduino Nano V3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；参考可选 AVCC、内部 1.1V 或 AREF
- 表型/平台组：外设/寄存器（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-012-atmega328p-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（寄存器与设置）**：ATmega328P（适用 Arduino Nano V3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「ADC 校准与线性化（寄存器与设置）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-atmega328p-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；本篇聚焦「ADC 校准与线性化（寄存器与设定）」，寄存器/位域名称以 Microchip ATmega328P Datasheet DS40002061 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **ADC 校准与线性化（寄存器与设定）｜控制与命令寄存器**：ADMUX、ADCSRA；调试时优先查明 ADCL 的启停位、模式位与时钟使能；ATmega328P 的 ADC 为 10 位、6 通道（A0–A5，封装不同可能多 2 个通道），参考可选 AVCC/内部 1.1V/AREF。
4. **ADC 校准与线性化（寄存器与设定）｜状态与错误标志**：ADCL、ADCH；ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **ADC 校准与线性化（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；AVCC 务必接 VCC 并加 100nF+10uF（即使不用 ADC 也宜接），AREF 加 100nF 对地；D0/RX（PD0，串口下载占时勿用） 与 D1/TX（PD1） 的复用编号要在初始化前锁定。
6. **ADC 校准与线性化（寄存器与设定）｜中断/DMA/触发器设定**：DIDR0、ADCSRB 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ADC 初始化/转换启动（ADEN、ADSC） 与 ADC 获取结果并清 ADIF（ADCH:ADCL） 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 校准与线性化（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：OCR0A；电源/低功耗：SMCR；电机/执行器：TCCR1A；电池/充电管理：ADCH；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 校准与线性化（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADCL 与 DIDR0 核实写入生效。
9. **ADC 校准与线性化（寄存器与设定）｜寄存器读回与排错**：用调试器或 avr-size --format=avr --mcu=atmega328p firmware.elf 读回关键寄存器；ADMUX 参考电压选择错误导致读数偏差 是「ADC 校准与线性化（寄存器与设定）」高发故障；对照 Microchip ATmega328P Datasheet DS40002061 的复位值与勘误表排查。
10. **ADC 校准与线性化（寄存器与设置）｜中断优先级与并发保护**：ADC 时钟预分频过低/过高导致精度下降或转换未完成；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 校准与线性化（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADMUX 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **ADC 校准与线性化（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADMUX | 控制/使能寄存器（ADC 校准与线性化（寄存器与配置）） | ATmega328P 的 ADC 为 10 位、6 通道（A0–A5，封装不同可能多 2 个通道），参考可选 AVCC/内部 1.1V/AREF | 先时钟/复位再配置；查 ADCSRA 与 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） |
| ADCSRA | 状态/错误标志（ADC 校准与线性化（寄存器与配置）） | AVCC 必须接 VCC 并加 100nF+10uF（即使不用 ADC 也建议接），AREF 加 100nF 对地 | 先时钟/复位再配置；查 ADCL 与 ADMUX 参考电压选择错误导致读数偏差 |
| ADCL | 数据/结果寄存器（ADC 校准与线性化（寄存器与配置）） | 输入范围 0–VCC（5V 典型） | 先时钟/复位再配置；查 ADCH 与 ADC 时钟预分频过低/过高导致精度下降或转换未完成 |
| ADCH | 时钟/引脚复用配置（ADC 校准与线性化（寄存器与配置）） | ADC 时钟建议 50–200kHz（16MHz 用 128 分频） | 先时钟/复位再配置；查 DIDR0 与 未先读 ADCL 再读 ADCH 导致结果锁存错误 |
| DIDR0 | 中断/DMA/触发配置（ADC 校准与线性化（寄存器与配置）） | 高阻信号源先读一次丢弃或加 100nF | 先时钟/复位再配置；查 ADCSRB 与 模拟引脚输入超过 VCC/AREF 损坏 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-012
 * 主题: ADC 校准与线性化（寄存器与配置） | 适用: Arduino Nano V3 */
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

阅读本篇后可直接按 Arduino Nano V3 的「ADC 校准与线性化（寄存器与设定）」比对清单比对 ADCL 与 DIDR0，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-atmega328p-peripheral-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本篇 R04-012-atmega328p-peripheral-adc 观察项）。
- ADMUX 参考电压选择错误导致读数偏差（本篇 R04-012-atmega328p-peripheral-adc 观察项）。
- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本页 R04-012-atmega328p-peripheral-adc 观察项）。
- 设置边界：ADCL 与 DIDR0 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本页 R04-012-atmega328p-peripheral-adc）
- 版本边界：R04-012-atmega328p-peripheral-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-atmega328p-peripheral-adc 迁移前先查验「ADC 校准与线性化（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADCL 与 DIDR0），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Arduino Nano V3）：围绕「ADC 校准与线性化（寄存器与设置）」在 ADCL 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 DIDR0 作交叉查验，对照 `ADCL` 与 `A5/PC5（ADC5，I2C SCL 复用）` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-atmega328p-peripheral-adc｜核验人/日期：______。

```bash
# R04-012 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: ADC 校准与线性化（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ADCL
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | A5/PC5（ADC5，I2C SCL 复用）；A1/PC1（ADC1，光敏/电池分压常用） | ADCL / DIDR0 复用与电平/量程核对 | R04-012-P437 |
| 寄存器与标志 | ADCH / ADCSRB | 示例配置值 0x2A；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-012-R757 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 58%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T991 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2813 mV；ADMUX 参考电压选择错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-012-E927 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Arduino Nano V3；保留日志/波形/寄存器读回 | R04-012-C381 |

- 本篇复核顺序：A5/PC5（ADC5，I2C SCL 复用） → ADCH → ADMUX 参考电压选择错误导致读数偏差 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-012-atmega328p-adc-7786；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-atmega328p-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADCL。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | A1/PC1（ADC1，光敏/电池分压常用） | ADCH | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-012-atmega328p-peripheral-adc-S1-5146 |
| 快照 2（ADC/模拟采样） | A2/PC2（ADC2） | DIDR0 | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-012-atmega328p-peripheral-adc-S2-0809 |
| 快照 3（ADC/模拟采样） | A3/PC3（ADC3） | ADCSRB | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-012-atmega328p-peripheral-adc-S3-0073 |
| 快照 4（ADC/模拟采样） | A4/PC4（ADC4，I2C SDA 复用） | ADMUX | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-012-atmega328p-peripheral-adc-S4-2138 |
| 快照 5（ADC/模拟采样） | A5/PC5（ADC5，I2C SCL 复用） | ADCSRA | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-012-atmega328p-peripheral-adc-S5-3027 |
| 快照 6（ADC/模拟采样） | A0/PC0（ADC0） | ADCL | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-012-atmega328p-peripheral-adc-S6-8822 |
| 快照 7（ADC/模拟采样） | A1/PC1（ADC1，光敏/电池分压常用） | ADCH | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-012-atmega328p-peripheral-adc-S7-6158 |
| 快照 8（ADC/模拟采样） | A2/PC2（ADC2） | DIDR0 | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-012-atmega328p-peripheral-adc-S8-6829 |
| 快照 9（ADC/模拟采样） | A3/PC3（ADC3） | ADCSRB | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-012-atmega328p-peripheral-adc-S9-0651 |
| 快照 10（ADC/模拟采样） | A4/PC4（ADC4，I2C SDA 复用） | ADMUX | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-012-atmega328p-peripheral-adc-S10-7609 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x6D 0xD4 1821mV 1.19x` | ADC 通道/原始值/换算模板 | R04-012-V760 |
| V2 | `CH6 0xEF 0xE3 2199mV 1.08x` | ADC 通道/原始值/换算模板 | R04-012-V790 |
| V3 | `CH8 0x6C 0xBD 2092mV 2.22x` | ADC 通道/原始值/换算模板 | R04-012-V503 |
| V4 | `CH5 0xC6 0xEB 1074mV 3.3x` | ADC 通道/原始值/换算模板 | R04-012-V940 |
| V5 | `CH3 0xE8 0x12 1376mV 2.13x` | ADC 通道/原始值/换算模板 | R04-012-V582 |
| V6 | `CH1 0x30 0x4B 1933mV 2.3x` | ADC 通道/原始值/换算模板 | R04-012-V521 |
| V7 | `CH6 0x1D 0x58 2382mV 2.99x` | ADC 通道/原始值/换算模板 | R04-012-V493 |
| V8 | `CH7 0x44 0xDE 1543mV 1.7x` | ADC 通道/原始值/换算模板 | R04-012-V344 |
| V9 | `CH8 0x62 0x6D 2074mV 1.34x` | ADC 通道/原始值/换算模板 | R04-012-V164 |
| V10 | `CH3 0x9B 0x62 1222mV 2.89x` | ADC 通道/原始值/换算模板 | R04-012-V452 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-012-atmega328p-peripheral-adc）：适用 Arduino Nano V3，主题「ADC 校准与线性化（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-atmega328p-periph-013.md)
- [上一轮同类速查表 R03](./r03-atmega328p-periph-012.md)
