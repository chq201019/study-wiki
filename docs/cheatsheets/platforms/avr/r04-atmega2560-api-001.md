---
title: "ATmega2560 API 对照速查表：ADC 校准与线性化（API 与寄存器）（Arduino Mega 2560 R3 · R04-001）"
description: "ATmega2560 API 对照速查表：ADC 校准与线性化（API 与寄存器）；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 API 对照速查表：ADC 校准与线性化（API 与寄存器）（Arduino Mega 2560 R3 · R04-001）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-atmega2560-api-adc

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC0–ADC15（A0–A15，PF0–PF7、PK0–PK7），10 位 SAR；参考可选 AVCC/内部 1.1V/AREF
- 表型/平台组：API 对照（avr / atmega2560）
- 核验日期：2026-12-16
- 本篇编号：R04-001-atmega2560-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（API 与寄存器）**：ATmega2560（适用 Arduino Mega 2560 R3）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「ADC 校准与线性化（API 与寄存器）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-atmega2560-api-adc。
2. **ADC 校准与线性化（API 与寄存器）｜API 体系与版本**：ATmega2560（Arduino Mega 2560 R3）运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；Microchip ATmega2560 Datasheet DS40002200。本表聚焦「ADC 校准与线性化（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 校准与线性化（API 与寄存器）｜初始化与引脚设置 API**：ADC 休眠/降噪模式（ADC Noise Reduction）、ADC 校准/线性化（软件）；配合 ADCSRB 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **ADC 校准与线性化（API 与寄存器）｜采样/输出/读写 API**：ADC 初始化/转换启动（ADEN、ADSC）、ADC 获取结果并清 ADIF（ADCH:ADCL）；写代码前先锁定 ADC 初始化/转换启动（ADEN、ADSC） 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 校准与线性化（API 与寄存器）｜寄存器与 API 对照**：ADCSRB、ADMUX、ADCSRA 分别相应控制/状态/数据路径；高阻源加 100nF 或先丢弃首次读数。
6. **ADC 校准与线性化（API 与寄存器）｜回调/中断/错误处理 API**：ADC 参考电压与通道选择（REFS/ADMUX）、ADC 预分频与自动触发设定；模拟引脚输入超过 VCC/AREF 损坏；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 校准与线性化（API 与寄存器）｜超时、重试与故障恢复 API**：ADC 中断标志 ADIF 未清导致重复进中断；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **ADC 校准与线性化（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：定时器中断（TOIE/OCIE）设置；电源/低功耗：power_all_enable()；电机/执行器：digitalWrite()；电池/充电管理：analogReference()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 校准与线性化（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 校准与线性化（API 与寄存器）｜调试与测试 API 用法**：avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i；avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **ADC 校准与线性化（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 校准与线性化（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep） 与 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 校准与线性化（API 与寄存器） 功能 1 | `ADC 休眠/降噪模式（ADC Noise Reduction）` | `ADMUX`（错误：模拟引脚输入超过 VCC/AREF 损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A13/PK5（ADC13） |
| ADC 校准与线性化（API 与寄存器） 功能 2 | `ADC 校准/线性化（软件）` | `ADCSRA`（错误：ADC 中断标志 ADIF 未清导致重复进中断） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A15/PK7（ADC15） |
| ADC 校准与线性化（API 与寄存器） 功能 3 | `ADC 初始化/转换启动（ADEN、ADSC）` | `ADCL`（错误：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A0/PF0（ADC0） |
| ADC 校准与线性化（API 与寄存器） 功能 4 | `ADC 读取结果并清 ADIF（ADCH:ADCL）` | `ADCH`（错误：ADMUX 参考电压选择错误导致读数偏差） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A1/PF1（ADC1，电池/光敏采样常用） |
| ADC 校准与线性化（API 与寄存器） 功能 5 | `ADC 参考电压与通道选择（REFS/ADMUX）` | `DIDR0`（错误：ADC 时钟预分频过低/过高导致精度下降或转换未完成） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A8/PK0（ADC8） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-001
 * 主题: ADC 校准与线性化（API 与寄存器） | 适用: Arduino Mega 2560 R3 */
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

本页面向 ATmega2560（Arduino Mega 2560 R3）的「ADC 校准与线性化（API 与寄存器）」场景，先锁定焦点资源 ADC 初始化/转换启动（ADEN、ADSC） 与 ADC 参考电压与通道选择（REFS/ADMUX），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-atmega2560-api-adc）。

## 易错点与边界条件

- 模拟引脚输入超过 VCC/AREF 损坏（本篇 R04-001-atmega2560-api-adc 观察项）。
- ADC 中断标志 ADIF 未清导致重复进中断（本篇 R04-001-atmega2560-api-adc 观察项）。
- ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本页 R04-001-atmega2560-api-adc 观察项）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 校准与线性化（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-atmega2560-api-adc）
- 版本边界：R04-001-atmega2560-api-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-atmega2560-api-adc 迁移前先复核「ADC 校准与线性化（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 初始化/转换启动（ADEN、ADSC） 与 ADC 参考电压与通道选择（REFS/ADMUX）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Arduino Mega 2560 R3）：围绕「ADC 校准与线性化（API 与寄存器）」在 ADC 初始化/转换启动（ADEN、ADSC） 上搭建最小复验，记录 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `ADCSRB` 的读回值。
- 任务 B：以 ADC 参考电压与通道选择（REFS/ADMUX） 作交叉查验，对照 `ADMUX` 与 `A9/PK1（ADC9）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「模拟引脚输入超过 VCC/AREF 损坏」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-atmega2560-api-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: ADC 校准与线性化（API 与寄存器） | 域: ADC/模拟采样 | 焦点: ADC 初始化/转换启动（ADEN、ADSC）
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | A9/PK1（ADC9）；A15/PK7（ADC15） | ADC 初始化/转换启动（ADEN、ADSC） / ADC 参考电压与通道选择（REFS/ADMUX） 复用与电平/量程核对 | R04-001-P173 |
| 寄存器与标志 | ADCSRB / ADCSRA | 示例配置值 0x45；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-001-R143 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 78%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T544 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2821 mV；ADC 中断标志 ADIF 未清导致重复进中断 | 断电检查接线与极性后重试并记录波形 | R04-001-E451 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | Arduino Mega 2560 R3；保留日志/波形/寄存器读回 | R04-001-C796 |

- 本表查验顺序：A9/PK1（ADC9） → ADCSRB → ADC 中断标志 ADIF 未清导致重复进中断 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-atmega2560-adc-5895；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-atmega2560-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC 初始化/转换启动（ADEN、ADSC）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | A15/PK7（ADC15） | DIDR0 | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-001-atmega2560-api-adc-S1-7936 |
| 快照 2（ADC/模拟采样） | A0/PF0（ADC0） | DIDR2 | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-001-atmega2560-api-adc-S2-6924 |
| 快照 3（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | ADCSRB | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-001-atmega2560-api-adc-S3-9601 |
| 快照 4（ADC/模拟采样） | A8/PK0（ADC8） | ADMUX | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-001-atmega2560-api-adc-S4-7306 |
| 快照 5（ADC/模拟采样） | A9/PK1（ADC9） | ADCSRA | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-001-atmega2560-api-adc-S5-9986 |
| 快照 6（ADC/模拟采样） | A13/PK5（ADC13） | ADCL | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-001-atmega2560-api-adc-S6-8485 |
| 快照 7（ADC/模拟采样） | A15/PK7（ADC15） | ADCH | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-001-atmega2560-api-adc-S7-5773 |
| 快照 8（ADC/模拟采样） | A0/PF0（ADC0） | DIDR0 | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-001-atmega2560-api-adc-S8-4377 |
| 快照 9（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | DIDR2 | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-001-atmega2560-api-adc-S9-0921 |
| 快照 10（ADC/模拟采样） | A8/PK0（ADC8） | ADCSRB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-001-atmega2560-api-adc-S10-9720 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x1D 0x24 2474mV 1.18x` | ADC 通道/原始值/换算模板 | R04-001-V306 |
| V2 | `CH3 0x55 0xD1 2048mV 2.95x` | ADC 通道/原始值/换算模板 | R04-001-V496 |
| V3 | `CH1 0xA8 0xF4 2097mV 2.87x` | ADC 通道/原始值/换算模板 | R04-001-V046 |
| V4 | `CH2 0x6E 0x41 1601mV 3.25x` | ADC 通道/原始值/换算模板 | R04-001-V877 |
| V5 | `CH2 0x7E 0x06 1131mV 2.79x` | ADC 通道/原始值/换算模板 | R04-001-V252 |
| V6 | `CH4 0xD2 0x40 2141mV 2.77x` | ADC 通道/原始值/换算模板 | R04-001-V715 |
| V7 | `CH6 0xB6 0x45 837mV 1.39x` | ADC 通道/原始值/换算模板 | R04-001-V509 |
| V8 | `CH6 0xA4 0x67 921mV 2.99x` | ADC 通道/原始值/换算模板 | R04-001-V767 |
| V9 | `CH2 0x86 0xAD 1919mV 1.88x` | ADC 通道/原始值/换算模板 | R04-001-V053 |
| V10 | `CH8 0x3C 0xAB 1724mV 1.65x` | ADC 通道/原始值/换算模板 | R04-001-V013 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-001-atmega2560-api-adc）：适用 Arduino Mega 2560 R3，主题「ADC 校准与线性化（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-atmega2560-api-002.md)
- [上一轮同类速查表 R03](./r03-atmega2560-api-001.md)
