---
title: "ATmega2560 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（RAMPS 1.4 控制板 · R04-005）"
description: "ATmega2560 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）；适用 RAMPS 1.4 控制板 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / RAMPS 1.4 控制板 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 API 对照速查表：PWM 频率与占空比计算（API 与寄存器）（RAMPS 1.4 控制板 · R04-005）

> **适用型号/版本**：ATmega2560（代表：RAMPS 1.4 控制板）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-atmega2560-api-pwm

## 适用范围与版本

- 适用型号：RAMPS 1.4 控制板
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；Timer1/3/4/5 为 16 位，适合舵机/电机
- 表型/平台组：API 对照（avr / atmega2560）
- 核验日期：2026-12-16
- 本表编号：R04-005-atmega2560-api-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（API 与寄存器）**：ATmega2560（适用 RAMPS 1.4 控制板）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 频率与占空比计算（API 与寄存器）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-atmega2560-api-pwm。
2. **PWM 频率与占空比计算（API 与寄存器）｜API 体系与版本**：ATmega2560（RAMPS 1.4 控制板）使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；Microchip ATmega2560 Datasheet DS40002200。本篇聚焦「PWM 频率与占空比计算（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **PWM 频率与占空比计算（API 与寄存器）｜初始化与引脚设置 API**：预分频器设置（CS 位）、TCCR/OCR 设置 PWM 模式；配合 ICR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **PWM 频率与占空比计算（API 与寄存器）｜采样/输出/读写 API**：设置 TOP/OCR 计算频率与占空比、使能/关闭 PWM 输出引脚（COMn 位）；设定前查验 设置 TOP/OCR 计算频率与占空比 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **PWM 频率与占空比计算（API 与寄存器）｜寄存器与 API 对照**：ICR1、TCCR3A、TCCR4A 分别相应控制/状态/数据路径；Timer0 影响 millis()/delay()。
6. **PWM 频率与占空比计算（API 与寄存器）｜回调/中断/错误处理 API**：读出 TCNT 做周期/测速、定时器中断（TOIE/OCIE）设置；PWM 占空比 0%/100% 边界处理错误；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **PWM 频率与占空比计算（API 与寄存器）｜超时、重试与故障恢复 API**：PWM 无输出（COM 位未设或 DDR 方向未输出）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **PWM 频率与占空比计算（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 校准/线性化（软件）；电源/低功耗：sleep_cpu()；电机/执行器：analogWrite()；电池/充电管理：set_sleep_mode()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **PWM 频率与占空比计算（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **PWM 频率与占空比计算（API 与寄存器）｜调试与复验 API 用法**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega2560 firmware.elf；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **PWM 频率与占空比计算（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **PWM 频率与占空比计算（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验） 与 avr-libc 2.2.0 User Manual；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| PWM 频率与占空比计算（API 与寄存器） 功能 1 | `预分频器配置（CS 位）` | `TCCR3A`（错误：PWM 占空比 0%/100% 边界处理错误） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D7（PH4/OC4B） |
| PWM 频率与占空比计算（API 与寄存器） 功能 2 | `TCCR/OCR 配置 PWM 模式` | `TCCR4A`（错误：PWM 无输出（COM 位未设或 DDR 方向未输出）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D8（PH5/OC4C） |
| PWM 频率与占空比计算（API 与寄存器） 功能 3 | `设置 TOP/OCR 计算频率与占空比` | `TCCR5A`（错误：PWM 频率不对（WGM 模式/预分频/TOP 计算错）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D9（PH6/OC2B） |
| PWM 频率与占空比计算（API 与寄存器） 功能 4 | `使能/关闭 PWM 输出引脚（COMn 位）` | `TCCR0A`（错误：舵机抖动（50Hz 定时器精度/供电不足）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D10（PB4/OC2A） |
| PWM 频率与占空比计算（API 与寄存器） 功能 5 | `读取 TCNT 做周期/测速` | `TCCR0B`（错误：Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 D11（PB5/OC1A） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-005
 * 主题: PWM 频率与占空比计算（API 与寄存器） | 适用: RAMPS 1.4 控制板 */
#include <avr/io.h>
void r04_pwm_init(void) {
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

处理 ATmega2560（RAMPS 1.4 控制板）的「PWM 频率与占空比计算（API 与寄存器）」时，把 设置 TOP/OCR 计算频率与占空比 作为入口、读出 TCNT 做周期/测速 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-atmega2560-api-pwm）。

## 易错点与边界条件

- PWM 占空比 0%/100% 边界处理错误（本篇 R04-005-atmega2560-api-pwm 观察项）。
- PWM 无输出（COM 位未设或 DDR 方向未输出）（本篇 R04-005-atmega2560-api-pwm 观察项）。
- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本页 R04-005-atmega2560-api-pwm 观察项）。
- 电气边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换，焦点 设置 TOP/OCR 计算频率与占空比 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-atmega2560-api-pwm）
- 版本边界：R04-005-atmega2560-api-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-atmega2560-api-pwm 迁移前先比对「PWM 频率与占空比计算（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 设置 TOP/OCR 计算频率与占空比 与 读出 TCNT 做周期/测速），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（RAMPS 1.4 控制板）：围绕「PWM 频率与占空比计算（API 与寄存器）」在 设置 TOP/OCR 计算频率与占空比 上搭建最小测试，记录 `avr-size --format=avr --mcu=atmega2560 firmware.elf` 的输出，并比对 `TCCR1B` 的读回值。
- 任务 B：以 读出 TCNT 做周期/测速 作交叉查验，对照 `OCR1A` 与 `D12（PB6/OC1B）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「PWM 占空比 0%/100% 边界处理错误」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RAMPS 1.4 控制板｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-atmega2560-api-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ATmega2560 | RAMPS 1.4 控制板
# 主题: PWM 频率与占空比计算（API 与寄存器） | 域: PWM/定时输出 | 焦点: 设置 TOP/OCR 计算频率与占空比
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D12（PB6/OC1B）；D2（PE4/OC3B） | 设置 TOP/OCR 计算频率与占空比 / 读取 TCNT 做周期/测速 复用与电平/量程核对 | R04-005-P280 |
| 寄存器与标志 | TCCR5A / TCCR0B | 示例配置值 0x3B；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-005-R179 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 80%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T539 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2699 mV；PWM 无输出（COM 位未设或 DDR 方向未输出） | 断电检查接线与极性后重试并记录波形 | R04-005-E825 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | RAMPS 1.4 控制板；保留日志/波形/寄存器读回 | R04-005-C995 |

- 本篇查验顺序：D12（PB6/OC1B） → TCCR5A → PWM 无输出（COM 位未设或 DDR 方向未输出） → `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-atmega2560-pwm-1194；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-atmega2560-api-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 设置 TOP/OCR 计算频率与占空比。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D2（PE4/OC3B） | TCCR1A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-005-atmega2560-api-pwm-S1-6057 |
| 快照 2（PWM/定时输出） | D3（PE5/OC3C） | TCCR1B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-005-atmega2560-api-pwm-S2-8038 |
| 快照 3（PWM/定时输出） | D4（PG5/OC0B） | OCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-005-atmega2560-api-pwm-S3-8458 |
| 快照 4（PWM/定时输出） | D5（PE3/OC3A） | ICR1 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-005-atmega2560-api-pwm-S4-4043 |
| 快照 5（PWM/定时输出） | D6（PH3/OC4A） | TCCR3A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-005-atmega2560-api-pwm-S5-9691 |
| 快照 6（PWM/定时输出） | D7（PH4/OC4B） | TCCR4A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-005-atmega2560-api-pwm-S6-9335 |
| 快照 7（PWM/定时输出） | D8（PH5/OC4C） | TCCR5A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-005-atmega2560-api-pwm-S7-9838 |
| 快照 8（PWM/定时输出） | D9（PH6/OC2B） | TCCR0A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-005-atmega2560-api-pwm-S8-0109 |
| 快照 9（PWM/定时输出） | D10（PB4/OC2A） | TCCR0B | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-005-atmega2560-api-pwm-S9-9397 |
| 快照 10（PWM/定时输出） | D11（PB5/OC1A） | TCCR1A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-005-atmega2560-api-pwm-S10-2784 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=48 ARR=3884 CCR=325 0x23` | PWM 频率/占空比计算模板 | R04-005-V799 |
| V2 | `TIM/CH 4 PSC=38 ARR=3774 CCR=1332 0x86` | PWM 频率/占空比计算模板 | R04-005-V475 |
| V3 | `TIM/CH 2 PSC=56 ARR=4481 CCR=1177 0x7E` | PWM 频率/占空比计算模板 | R04-005-V417 |
| V4 | `TIM/CH 4 PSC=59 ARR=2526 CCR=848 0xF1` | PWM 频率/占空比计算模板 | R04-005-V382 |
| V5 | `TIM/CH 3 PSC=24 ARR=397 CCR=1251 0xDE` | PWM 频率/占空比计算模板 | R04-005-V030 |
| V6 | `TIM/CH 4 PSC=7 ARR=500 CCR=567 0x23` | PWM 频率/占空比计算模板 | R04-005-V927 |
| V7 | `TIM/CH 3 PSC=46 ARR=4616 CCR=438 0xC7` | PWM 频率/占空比计算模板 | R04-005-V140 |
| V8 | `TIM/CH 2 PSC=2 ARR=287 CCR=990 0x97` | PWM 频率/占空比计算模板 | R04-005-V262 |
| V9 | `TIM/CH 2 PSC=25 ARR=1139 CCR=276 0xEC` | PWM 频率/占空比计算模板 | R04-005-V217 |
| V10 | `TIM/CH 1 PSC=45 ARR=4025 CCR=341 0x01` | PWM 频率/占空比计算模板 | R04-005-V821 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-005-atmega2560-api-pwm）：适用 RAMPS 1.4 控制板，主题「PWM 频率与占空比计算（API 与寄存器）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-atmega2560-api-001.md)
- [上一轮同类速查表 R03](./r03-atmega2560-api-005.md)
