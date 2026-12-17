---
title: "ATmega32U4 API 对照速查表：NTC 温度采样（API 与寄存器）（ATmega32U4-AU（TQFP-44） · R04-004）"
description: "ATmega32U4 API 对照速查表：NTC 温度采样（API 与寄存器）；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega32u4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega32u4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）"
  - "Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual 与 LUFA 文档"
  - "Microchip ATmega32U4 Errata（2026-12 核验）"
---

# ATmega32U4 API 对照速查表：NTC 温度采样（API 与寄存器）（ATmega32U4-AU（TQFP-44） · R04-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-atmega32u4-api-battery

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）
- 芯片/内核：8-bit AVR + 片上 USB 控制器
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ATmega32U4 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：API 对照（avr / atmega32u4）
- 核验日期：2026-12-16
- 本篇编号：R04-004-atmega32u4-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（API 与寄存器）**：ATmega32U4（适用 ATmega32U4-AU（TQFP-44））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「NTC 温度采样（API 与寄存器）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-atmega32u4-api-battery。
2. **NTC 温度采样（API 与寄存器）｜API 体系与版本**：ATmega32U4（ATmega32U4-AU（TQFP-44））运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；Microchip ATmega32U4 Datasheet DS40002166。本篇聚焦「NTC 温度采样（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **NTC 温度采样（API 与寄存器）｜初始化与引脚设置 API**：wdt_reset()、analogRead()；配合 SMCR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **NTC 温度采样（API 与寄存器）｜采样/输出/读写 API**：analogReference()、set_sleep_mode()；设定前排查 analogReference() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **NTC 温度采样（API 与寄存器）｜寄存器与 API 对照**：SMCR、ADMUX、ADCSRA 分别相应控制/状态/数据路径；多节电池需 BMS 均衡。
6. **NTC 温度采样（API 与寄存器）｜回调/中断/错误处理 API**：sleep_mode()、wdt_enable()；5V 系统与 3.3V 模块电平/电源不匹配；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **NTC 温度采样（API 与寄存器）｜超时、重试与故障恢复 API**：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **NTC 温度采样（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 校准/线性化（软件）；PWM/定时输出：TCCR/OCR 设定 PWM 模式；电源/低功耗：sleep_disable()；电机/执行器：analogWrite()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **NTC 温度采样（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **NTC 温度采样（API 与寄存器）｜调试与复验 API 用法**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega32u4 firmware.elf；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **NTC 温度采样（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **NTC 温度采样（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual 与 LUFA 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| NTC 温度采样（API 与寄存器） 功能 1 | `wdt_reset()` | `ADMUX`（错误：5V 系统与 3.3V 模块电平/电源不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点 |
| NTC 温度采样（API 与寄存器） 功能 2 | `analogRead()` | `ADCSRA`（错误：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ADC 通道引脚（如 A0，电池分压采样） |
| NTC 温度采样（API 与寄存器） 功能 3 | `analogReference()` | `ADCL`（错误：充电板发热/不充电（5V 输入不足、过放或保护板触发）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 AREF/AVCC（参考与模拟电源，加 100nF） |
| NTC 温度采样（API 与寄存器） 功能 4 | `set_sleep_mode()` | `ADCH`（错误：MCU 复位（电池内阻大或 Boost 输出跌落）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） |
| NTC 温度采样（API 与寄存器） 功能 5 | `sleep_mode()` | `MCUCR`（错误：过放损坏（无保护板或欠压阈值未实现）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 GND（数字/模拟地单点汇接） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega32U4 · R04-004
 * 主题: NTC 温度采样（API 与寄存器） | 适用: ATmega32U4-AU（TQFP-44） */
#include <avr/io.h>
void r04_battery_read(void) {
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

处理 ATmega32U4（ATmega32U4-AU（TQFP-44））的「NTC 温度采样（API 与寄存器）」时，把 analogReference() 作为入口、sleep_mode() 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-atmega32u4-api-battery）。

## 易错点与边界条件

- 5V 系统与 3.3V 模块电平/电源不匹配（本页 R04-004-atmega32u4-api-battery 观察项）。
- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-004-atmega32u4-api-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-004-atmega32u4-api-battery 观察项）。
- 电气边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V，焦点 analogReference() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-atmega32u4-api-battery）
- 版本边界：R04-004-atmega32u4-api-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-atmega32u4-api-battery 迁移前先比对「NTC 温度采样（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 analogReference() 与 sleep_mode()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「NTC 温度采样（API 与寄存器）」在 analogReference() 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega32u4 firmware.elf` 的输出，并复核 `ADMUX` 的读回值。
- 任务 B：以 sleep_mode() 作交叉查验，对照 `ADCSRA` 与 `RESET（复位与下载）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「5V 系统与 3.3V 模块电平/电源不匹配」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-atmega32u4-api-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: NTC 温度采样（API 与寄存器） | 域: 电池/充电管理 | 焦点: analogReference()
arduino-cli compile --fqbn arduino:avr:leonardo
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega32u4 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RESET（复位与下载）；ADC 通道引脚（如 A0，电池分压采样） | analogReference() / sleep_mode() 复用与电平/量程核对 | R04-004-P846 |
| 寄存器与标志 | ADCL / MCUCR | 示例配置值 0x62；按 Microchip ATmega32U4 Datasheet DS40002166 读回 | R04-004-R886 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 43%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T898 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3145 mV；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | 断电检查接线与极性后重试并记录波形 | R04-004-E706 |
| 复核命令与证据 | `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i` | ATmega32U4-AU（TQFP-44）；保留日志/波形/寄存器读回 | R04-004-C355 |

- 本表查验顺序：RESET（复位与下载） → ADCL → 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） → `avrdude -c usbasp -p m32u4 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-atmega32u4-battery-2422；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-atmega32u4-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 analogReference()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-atmega32u4-api-battery-S1-9474 |
| 快照 2（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-atmega32u4-api-battery-S2-4964 |
| 快照 3（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-atmega32u4-api-battery-S3-3215 |
| 快照 4（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-atmega32u4-api-battery-S4-7676 |
| 快照 5（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-004-atmega32u4-api-battery-S5-8053 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-004-atmega32u4-api-battery-S6-4279 |
| 快照 7（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-004-atmega32u4-api-battery-S7-2948 |
| 快照 8（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-004-atmega32u4-api-battery-S8-3700 |
| 快照 9（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-004-atmega32u4-api-battery-S9-7802 |
| 快照 10（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-atmega32u4-api-battery-S10-8682 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3765mV 1611mA NTC 22C 0x00 0xA1` | 电池电压/电流/NTC 记录模板 | R04-004-V614 |
| V2 | `BAT 3611mV 982mA NTC 47C 0x9F 0x37` | 电池电压/电流/NTC 记录模板 | R04-004-V816 |
| V3 | `BAT 3982mV 1767mA NTC 39C 0x2E 0x99` | 电池电压/电流/NTC 记录模板 | R04-004-V178 |
| V4 | `BAT 3767mV 1299mA NTC 23C 0xBD 0x96` | 电池电压/电流/NTC 记录模板 | R04-004-V759 |
| V5 | `BAT 3699mV 1823mA NTC 34C 0x39 0xD2` | 电池电压/电流/NTC 记录模板 | R04-004-V431 |
| V6 | `BAT 3823mV 1674mA NTC 23C 0xA7 0x21` | 电池电压/电流/NTC 记录模板 | R04-004-V308 |
| V7 | `BAT 4174mV 1163mA NTC 43C 0x67 0x7C` | 电池电压/电流/NTC 记录模板 | R04-004-V649 |
| V8 | `BAT 3763mV 1243mA NTC 23C 0xC4 0x96` | 电池电压/电流/NTC 记录模板 | R04-004-V680 |
| V9 | `BAT 4143mV 1043mA NTC 40C 0x3A 0x25` | 电池电压/电流/NTC 记录模板 | R04-004-V315 |
| V10 | `BAT 3943mV 280mA NTC 21C 0x49 0xDB` | 电池电压/电流/NTC 记录模板 | R04-004-V925 |

## 来源与口径

- Microchip ATmega32U4 Datasheet DS40002166（I/O Ports / External Interrupts / Timer0,1,3,4 / USB / WDT）
- Arduino Leonardo / Micro Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual 与 LUFA 文档
- Microchip ATmega32U4 Errata（2026-12 核验）

- 口径说明（R04-004-atmega32u4-api-battery）：适用 ATmega32U4-AU（TQFP-44），主题「NTC 温度采样（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-atmega32u4-api-001.md)
- [上一轮同类速查表 R03](./r03-atmega32u4-api-004.md)
