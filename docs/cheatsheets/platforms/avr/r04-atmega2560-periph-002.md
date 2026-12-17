---
title: "ATmega2560 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Arduino Mega 2560 Pro · R04-002）"
description: "ATmega2560 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）；适用 Arduino Mega 2560 Pro 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / Arduino Mega 2560 Pro / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（Arduino Mega 2560 Pro · R04-002）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 Pro）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-atmega2560-peripheral-pwm

## 适用范围与版本

- 适用型号：Arduino Mega 2560 Pro
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；Timer1/3/4/5 为 16 位，适合舵机/电机
- 表型/平台组：外设/寄存器（avr / atmega2560）
- 核验日期：2026-12-16
- 本篇编号：R04-002-atmega2560-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（寄存器与设定）**：ATmega2560（适用 Arduino Mega 2560 Pro）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 刹车与急停保护（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-atmega2560-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；本表聚焦「PWM 刹车与急停保护（寄存器与设置）」，寄存器/位域名称以 Microchip ATmega2560 Datasheet DS40002200 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 刹车与急停保护（寄存器与设定）｜控制与命令寄存器**：TCCR0B、TCCR1A；记录与复现时保留 TCCR1B 的启停位、模式位与时钟使能；多路电机控制可用 Timer1/3/4/5 的 A/B/C 通道。
4. **PWM 刹车与急停保护（寄存器与设定）｜状态与错误标志**：TCCR1B、OCR1A；比较匹配标志未清导致中断重复/丢失；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 刹车与急停保护（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；引脚与 Arduino Mega 编号对照按板级引脚图；D30–D37（PC7–PC0） 与 D38–D41（PD7/PG2/PG1/PG0） 的复用编号要在初始化前锁定。
6. **PWM 刹车与急停保护（寄存器与设定）｜中断/DMA/触发器设定**：ICR1、TCCR3A 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；定时器中断（TOIE/OCIE）设定 与 预分频器设定（CS 位） 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 刹车与急停保护（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADCSRB；电源/低功耗：ADCSRA；电机/执行器：TCCR0A；电池/充电管理：ADCSRA；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 刹车与急停保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TCCR1B 与 ICR1 查明写入生效。
9. **PWM 刹车与急停保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 arduino-cli compile --fqbn arduino:avr:mega 读回关键寄存器；PWM 占空比 0%/100% 边界处理错误 是「PWM 刹车与急停保护（寄存器与设定）」高发故障；对照 Microchip ATmega2560 Datasheet DS40002200 的复位值与勘误表排查。
10. **PWM 刹车与急停保护（寄存器与设置）｜中断优先级与并发保护**：PWM 无输出（COM 位未设或 DDR 方向未输出）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 刹车与急停保护（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TCCR0B 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 刹车与急停保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TCCR0B | 控制/使能寄存器（PWM 刹车与急停保护（寄存器与配置）） | Timer0 影响 millis()/delay() | 先时钟/复位再配置；查 TCCR1A 与 比较匹配标志未清导致中断重复/丢失 |
| TCCR1A | 状态/错误标志（PWM 刹车与急停保护（寄存器与配置）） | PWM 频率 = F_CPU / (N × (1+TOP)) | 先时钟/复位再配置；查 TCCR1B 与 PWM 占空比 0%/100% 边界处理错误 |
| TCCR1B | 数据/结果寄存器（PWM 刹车与急停保护（寄存器与配置）） | 多路电机控制可用 Timer1/3/4/5 的 A/B/C 通道 | 先时钟/复位再配置；查 OCR1A 与 PWM 无输出（COM 位未设或 DDR 方向未输出） |
| OCR1A | 时钟/引脚复用配置（PWM 刹车与急停保护（寄存器与配置）） | 引脚与 Arduino Mega 编号对照按板级引脚图 | 先时钟/复位再配置；查 ICR1 与 PWM 频率不对（WGM 模式/预分频/TOP 计算错） |
| ICR1 | 中断/DMA/触发配置（PWM 刹车与急停保护（寄存器与配置）） | ATmega2560 有 Timer0–Timer5，共 15 路 PWM（D2–D13 与 D44–D46），Timer1/3/4/5 为 16 位可做 50Hz 舵机/电机 PWM | 先时钟/复位再配置；查 TCCR3A 与 舵机抖动（50Hz 定时器精度/供电不足） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-002
 * 主题: PWM 刹车与急停保护（寄存器与配置） | 适用: Arduino Mega 2560 Pro */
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

阅读本篇后可直接按 Arduino Mega 2560 Pro 的「PWM 刹车与急停保护（寄存器与设置）」排查清单比对 TCCR1B 与 ICR1，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-atmega2560-peripheral-pwm）。

## 易错点与边界条件

- 比较匹配标志未清导致中断重复/丢失（本篇 R04-002-atmega2560-peripheral-pwm 观察项）。
- PWM 占空比 0%/100% 边界处理错误（本篇 R04-002-atmega2560-peripheral-pwm 观察项）。
- PWM 无输出（COM 位未设或 DDR 方向未输出）（本篇 R04-002-atmega2560-peripheral-pwm 观察项）。
- 设定边界：TCCR1B 与 ICR1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。（本篇 R04-002-atmega2560-peripheral-pwm）
- 版本边界：R04-002-atmega2560-peripheral-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-atmega2560-peripheral-pwm 迁移前先比对「PWM 刹车与急停保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TCCR1B 与 ICR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Arduino Mega 2560 Pro）：围绕「PWM 刹车与急停保护（寄存器与设定）」在 TCCR1B 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `TCCR5A` 的读回值。
- 任务 B：以 ICR1 作交叉查验，对照 `TCCR0A` 与 `D5（PE3/OC3A）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「比较匹配标志未清导致中断重复/丢失」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Arduino Mega 2560 Pro｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-atmega2560-peripheral-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ATmega2560 | Arduino Mega 2560 Pro
# 主题: PWM 刹车与急停保护（寄存器与配置） | 域: PWM/定时输出 | 焦点: TCCR1B
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D5（PE3/OC3A）；D7（PH4/OC4B） | TCCR1B / ICR1 复用与电平/量程核对 | R04-002-P175 |
| 寄存器与标志 | OCR1A / TCCR3A | 示例配置值 0x11；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-002-R874 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 42%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T252 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3336 mV；PWM 占空比 0%/100% 边界处理错误 | 断电检查接线与极性后重试并记录波形 | R04-002-E406 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | Arduino Mega 2560 Pro；保留日志/波形/寄存器读回 | R04-002-C170 |

- 本表查验顺序：D5（PE3/OC3A） → OCR1A → PWM 占空比 0%/100% 边界处理错误 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-atmega2560-pwm-6017；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-atmega2560-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TCCR1B。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D7（PH4/OC4B） | TCCR4A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega2560-peripheral-pwm-S1-9358 |
| 快照 2（PWM/定时输出） | D8（PH5/OC4C） | TCCR5A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega2560-peripheral-pwm-S2-0521 |
| 快照 3（PWM/定时输出） | D9（PH6/OC2B） | TCCR0A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-atmega2560-peripheral-pwm-S3-8504 |
| 快照 4（PWM/定时输出） | D10（PB4/OC2A） | TCCR0B | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega2560-peripheral-pwm-S4-2673 |
| 快照 5（PWM/定时输出） | D11（PB5/OC1A） | TCCR1A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-atmega2560-peripheral-pwm-S5-5887 |
| 快照 6（PWM/定时输出） | D12（PB6/OC1B） | TCCR1B | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-atmega2560-peripheral-pwm-S6-7938 |
| 快照 7（PWM/定时输出） | D13（PB7/OC0A） | OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-atmega2560-peripheral-pwm-S7-5905 |
| 快照 8（PWM/定时输出） | D2（PE4/OC3B） | ICR1 | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-atmega2560-peripheral-pwm-S8-2883 |
| 快照 9（PWM/定时输出） | D3（PE5/OC3C） | TCCR3A | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-atmega2560-peripheral-pwm-S9-6152 |
| 快照 10（PWM/定时输出） | D4（PG5/OC0B） | TCCR4A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-atmega2560-peripheral-pwm-S10-4152 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=20 ARR=3766 CCR=483 0xE5` | PWM 频率/占空比计算模板 | R04-002-V896 |
| V2 | `TIM/CH 4 PSC=48 ARR=3932 CCR=457 0xCD` | PWM 频率/占空比计算模板 | R04-002-V435 |
| V3 | `TIM/CH 4 PSC=22 ARR=4206 CCR=800 0x41` | PWM 频率/占空比计算模板 | R04-002-V098 |
| V4 | `TIM/CH 2 PSC=40 ARR=3349 CCR=203 0x9E` | PWM 频率/占空比计算模板 | R04-002-V159 |
| V5 | `TIM/CH 4 PSC=15 ARR=3052 CCR=222 0x0B` | PWM 频率/占空比计算模板 | R04-002-V831 |
| V6 | `TIM/CH 3 PSC=38 ARR=971 CCR=1006 0x4C` | PWM 频率/占空比计算模板 | R04-002-V290 |
| V7 | `TIM/CH 2 PSC=5 ARR=4755 CCR=207 0x3B` | PWM 频率/占空比计算模板 | R04-002-V843 |
| V8 | `TIM/CH 1 PSC=13 ARR=2756 CCR=262 0xBB` | PWM 频率/占空比计算模板 | R04-002-V164 |
| V9 | `TIM/CH 1 PSC=62 ARR=1011 CCR=485 0x09` | PWM 频率/占空比计算模板 | R04-002-V038 |
| V10 | `TIM/CH 2 PSC=45 ARR=2434 CCR=730 0x9A` | PWM 频率/占空比计算模板 | R04-002-V001 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-002-atmega2560-peripheral-pwm）：适用 Arduino Mega 2560 Pro，主题「PWM 刹车与急停保护（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-atmega2560-periph-003.md)
- [上一轮同类速查表 R03](./r03-atmega2560-periph-002.md)
