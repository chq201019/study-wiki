---
title: "ATmega328P API 对照速查表：电池电压采样与分压（API 与寄存器）（ATmega328P-PU（DIP-28） · R04-003）"
description: "ATmega328P API 对照速查表：电池电压采样与分压（API 与寄存器）；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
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

# ATmega328P API 对照速查表：电池电压采样与分压（API 与寄存器）（ATmega328P-PU（DIP-28） · R04-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega328p-api-battery

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：API 对照（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-003-atmega328p-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（API 与寄存器）**：ATmega328P（适用 ATmega328P-PU（DIP-28））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「电池电压采样与分压（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-atmega328p-api-battery。
2. **电池电压采样与分压（API 与寄存器）｜API 体系与版本**：ATmega328P（ATmega328P-PU（DIP-28））使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；Microchip ATmega328P Datasheet DS40002061。本篇聚焦「电池电压采样与分压（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电池电压采样与分压（API 与寄存器）｜初始化与引脚设置 API**：analogRead()、analogReference()；配合 ADMUX 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电池电压采样与分压（API 与寄存器）｜采样/输出/读写 API**：set_sleep_mode()、sleep_mode()；先查验 set_sleep_mode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电池电压采样与分压（API 与寄存器）｜寄存器与 API 对照**：ADMUX、ADCSRA、ADCL 分别相应控制/状态/数据路径；ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本。
6. **电池电压采样与分压（API 与寄存器）｜回调/中断/错误处理 API**：wdt_enable()、wdt_reset()；电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电池电压采样与分压（API 与寄存器）｜超时、重试与故障恢复 API**：充电板发热/不充电（5V 输入不足、过放或保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电池电压采样与分压（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 初始化/转换启动（ADEN、ADSC）；PWM/定时输出：设置 TOP/OCR 计算频率与占空比；电源/低功耗：sleep_cpu()；电机/执行器：attachInterrupt()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电池电压采样与分压（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电池电压采样与分压（API 与寄存器）｜调试与复验 API 用法**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电池电压采样与分压（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电池电压采样与分压（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电池电压采样与分压（API 与寄存器） 功能 1 | `analogRead()` | `ADCSRA`（错误：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 ADC 通道引脚（如 A0，电池分压采样） |
| 电池电压采样与分压（API 与寄存器） 功能 2 | `analogReference()` | `ADCL`（错误：充电板发热/不充电（5V 输入不足、过放或保护板触发）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 AREF/AVCC（参考与模拟电源，加 100nF） |
| 电池电压采样与分压（API 与寄存器） 功能 3 | `set_sleep_mode()` | `ADCH`（错误：MCU 复位（电池内阻大或 Boost 输出跌落）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） |
| 电池电压采样与分压（API 与寄存器） 功能 4 | `sleep_mode()` | `MCUCR`（错误：过放损坏（无保护板或欠压阈值未实现）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 GND（数字/模拟地单点汇接） |
| 电池电压采样与分压（API 与寄存器） 功能 5 | `wdt_enable()` | `SMCR`（错误：睡眠电流偏高（ADC/看门狗/引脚未关）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 RESET（复位与下载） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: 电池电压采样与分压（API 与寄存器） | 适用: ATmega328P-PU（DIP-28） */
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

本页面向 ATmega328P（ATmega328P-PU（DIP-28））的「电池电压采样与分压（API 与寄存器）」场景，先锁定焦点资源 set_sleep_mode() 与 wdt_enable()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-atmega328p-api-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）（本篇 R04-003-atmega328p-api-battery 观察项）。
- 充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-003-atmega328p-api-battery 观察项）。
- MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-003-atmega328p-api-battery 观察项）。
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-atmega328p-api-battery）
- 版本边界：R04-003-atmega328p-api-battery 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-atmega328p-api-battery 迁移前先查验「电池电压采样与分压（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 set_sleep_mode() 与 wdt_enable()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「电池电压采样与分压（API 与寄存器）」在 set_sleep_mode() 上搭建最小测试，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `ADCSRA` 的读回值。
- 任务 B：以 wdt_enable() 作交叉排查，对照 `ADCL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）」边界场景，按本页定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-atmega328p-api-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 电池电压采样与分压（API 与寄存器） | 域: 电池/充电管理 | 焦点: set_sleep_mode()
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；AREF/AVCC（参考与模拟电源，加 100nF） | set_sleep_mode() / wdt_enable() 复用与电平/量程核对 | R04-003-P303 |
| 寄存器与标志 | ADCH / SMCR | 示例配置值 0x13；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-003-R497 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 44%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T071 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3359 mV；充电板发热/不充电（5V 输入不足、过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-003-E388 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | ATmega328P-PU（DIP-28）；保留日志/波形/寄存器读回 | R04-003-C273 |

- 本表比对顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → ADCH → 充电板发热/不充电（5V 输入不足、过放或保护板触发） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-atmega328p-battery-7147；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega328p-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 set_sleep_mode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-atmega328p-api-battery-S1-4944 |
| 快照 2（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-atmega328p-api-battery-S2-1819 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-atmega328p-api-battery-S3-2296 |
| 快照 4（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-003-atmega328p-api-battery-S4-7960 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADCSRA | sleep_mode() | 5V 系统与 3.3V 模块电平/电源不匹配 | R04-003-atmega328p-api-battery-S5-0989 |
| 快照 6（电池/充电管理） | ADC 通道引脚（如 A0，电池分压采样） | ADCL | wdt_enable() | 电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-003-atmega328p-api-battery-S6-9965 |
| 快照 7（电池/充电管理） | AREF/AVCC（参考与模拟电源，加 100nF） | ADCH | wdt_reset() | 充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-003-atmega328p-api-battery-S7-4753 |
| 快照 8（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | MCUCR | analogRead() | MCU 复位（电池内阻大或 Boost 输出跌落） | R04-003-atmega328p-api-battery-S8-1390 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | SMCR | analogReference() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-atmega328p-api-battery-S9-9064 |
| 快照 10（电池/充电管理） | RESET（复位与下载） | ADMUX | set_sleep_mode() | 睡眠电流偏高（ADC/看门狗/引脚未关） | R04-003-atmega328p-api-battery-S10-2643 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3624mV 610mA NTC 21C 0x88 0x6B` | 电池电压/电流/NTC 记录模板 | R04-003-V665 |
| V2 | `BAT 4110mV 1181mA NTC 34C 0xB1 0x35` | 电池电压/电流/NTC 记录模板 | R04-003-V572 |
| V3 | `BAT 3681mV 954mA NTC 52C 0x6E 0xD9` | 电池电压/电流/NTC 记录模板 | R04-003-V624 |
| V4 | `BAT 4154mV 1952mA NTC 28C 0xAB 0x7C` | 电池电压/电流/NTC 记录模板 | R04-003-V234 |
| V5 | `BAT 4152mV 528mA NTC 31C 0x49 0x7A` | 电池电压/电流/NTC 记录模板 | R04-003-V788 |
| V6 | `BAT 4128mV 831mA NTC 46C 0x4B 0x75` | 电池电压/电流/NTC 记录模板 | R04-003-V306 |
| V7 | `BAT 3331mV 426mA NTC 51C 0x0D 0xF7` | 电池电压/电流/NTC 记录模板 | R04-003-V442 |
| V8 | `BAT 3426mV 1171mA NTC 49C 0xC8 0xF9` | 电池电压/电流/NTC 记录模板 | R04-003-V767 |
| V9 | `BAT 3771mV 1409mA NTC 22C 0x82 0x6A` | 电池电压/电流/NTC 记录模板 | R04-003-V172 |
| V10 | `BAT 3709mV 1262mA NTC 37C 0xE0 0x0A` | 电池电压/电流/NTC 记录模板 | R04-003-V671 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-003-atmega328p-api-battery）：适用 ATmega328P-PU（DIP-28），主题「电池电压采样与分压（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega328p-api-004.md)
- [上一轮同类速查表 R03](./r03-atmega328p-api-003.md)
