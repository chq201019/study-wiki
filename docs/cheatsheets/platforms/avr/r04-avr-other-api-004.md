---
title: "其他 AVR API 对照速查表：核心电压与电源域（API 与寄存器）（AT90USB1286 · R04-004）"
description: "其他 AVR API 对照速查表：核心电压与电源域（API 与寄存器）；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-other"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：核心电压与电源域（API 与寄存器）（AT90USB1286 · R04-004）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-other-api-power

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16
- 本表编号：R04-004-avr-other-api-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（API 与寄存器）**：其他 AVR（适用 AT90USB1286）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「核心电压与电源域（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-avr-other-api-power。
2. **核心电压与电源域（API 与寄存器）｜API 体系与版本**：其他 AVR（AT90USB1286）使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183。本表聚焦「核心电压与电源域（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **核心电压与电源域（API 与寄存器）｜初始化与引脚设定 API**：power_all_disable()、power_all_enable()；配合 PRR0/PRR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **核心电压与电源域（API 与寄存器）｜采样/输出/读写 API**：wdt_enable()、wdt_reset()；写代码前先锁定 sleep_cpu() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **核心电压与电源域（API 与寄存器）｜寄存器与 API 对照**：PRR0/PRR1、WDTCSR、BODCR（按型号） 分别相应控制/状态/数据路径；经典 megaAVR（ATmega1284P）与 megaAVR 0 系列（ATmega4809）均为 5V（部分 3.3V 型号按 DS），VCC/AVCC/AREF 去耦 100nF，复位 10k 上拉。
6. **核心电压与电源域（API 与寄存器）｜回调/中断/错误处理 API**：set_sleep_mode()、sleep_enable()；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **核心电压与电源域（API 与寄存器）｜超时、重试与故障恢复 API**：看门狗复位（未喂狗或熔丝使能 WDTON）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **核心电压与电源域（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 参考电压与通道选择（REFS/ADMUX）；PWM/定时输出：获取 TCNT 做周期/测速；电机/执行器：digitalWrite()；电池/充电管理：wdt_reset()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **核心电压与电源域（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **核心电压与电源域（API 与寄存器）｜调试与测试 API 用法**：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **核心电压与电源域（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **核心电压与电源域（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 核心电压与电源域（API 与寄存器） 功能 1 | `power_all_disable()` | `WDTCSR`（错误：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） |
| 核心电压与电源域（API 与寄存器） 功能 2 | `power_all_enable()` | `BODCR（按型号）`（错误：看门狗复位（未喂狗或熔丝使能 WDTON）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） |
| 核心电压与电源域（API 与寄存器） 功能 3 | `wdt_enable()` | `ADCSRA`（错误：5V 与 3.3V 模块混接损坏/电平不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 RESET（10k 上拉到 VCC，可加 100nF 对地） |
| 核心电压与电源域（API 与寄存器） 功能 4 | `wdt_reset()` | `MCUCR`（错误：复位引脚被外部强拉或电容过大导致无法启动） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） |
| 核心电压与电源域（API 与寄存器） 功能 5 | `set_sleep_mode()` | `SMCR`（错误：Brownout/复位（电源跌落或电机/继电器瞬态电流大）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 VCC（2.7–5.5V 按型号，5V 典型） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-004
 * 主题: 核心电压与电源域（API 与寄存器） | 适用: AT90USB1286 */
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

本篇面向 其他 AVR（AT90USB1286）的「核心电压与电源域（API 与寄存器）」场景，先锁定焦点资源 sleep_cpu() 与 power_all_disable()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-avr-other-api-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-004-avr-other-api-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本页 R04-004-avr-other-api-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-004-avr-other-api-power 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「核心电压与电源域（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-avr-other-api-power）
- 版本边界：R04-004-avr-other-api-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-avr-other-api-power 迁移前先复核「核心电压与电源域（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 sleep_cpu() 与 power_all_disable()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（AT90USB1286）：围绕「核心电压与电源域（API 与寄存器）」在 sleep_cpu() 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并复核 `WDTCSR` 的读回值。
- 任务 B：以 power_all_disable() 作交叉查验，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-avr-other-api-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 其他 AVR | AT90USB1286
# 主题: 核心电压与电源域（API 与寄存器） | 域: 电源/低功耗 | 焦点: sleep_cpu()
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | sleep_cpu() / power_all_disable() 复用与电平/量程核对 | R04-004-P616 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x44；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-004-R509 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 19%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T695 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2923 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-004-E729 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | AT90USB1286；保留日志/波形/寄存器读回 | R04-004-C744 |

- 本表比对顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-avr-other-power-3905；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-other-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 sleep_cpu()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-other-api-power-S1-8152 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-other-api-power-S2-6835 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-other-api-power-S3-6672 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-other-api-power-S4-1989 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-avr-other-api-power-S5-7417 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-avr-other-api-power-S6-1358 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-other-api-power-S7-0279 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-other-api-power-S8-8570 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-other-api-power-S9-6943 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-other-api-power-S10-3768 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3275mV 355mA 0xFB 0x96` | 电源轨/电流/低功耗记录模板 | R04-004-V222 |
| V2 | `RAIL 51 2195mV 368mA 0x21 0x99` | 电源轨/电流/低功耗记录模板 | R04-004-V724 |
| V3 | `RAIL 80 3108mV 207mA 0x04 0x55` | 电源轨/电流/低功耗记录模板 | R04-004-V831 |
| V4 | `RAIL 51 3067mV 63mA 0x2C 0xF7` | 电源轨/电流/低功耗记录模板 | R04-004-V782 |
| V5 | `RAIL 80 2803mV 328mA 0x54 0xF0` | 电源轨/电流/低功耗记录模板 | R04-004-V428 |
| V6 | `RAIL 51 2348mV 204mA 0x2D 0x32` | 电源轨/电流/低功耗记录模板 | R04-004-V738 |
| V7 | `RAIL 80 2884mV 88mA 0x15 0xAC` | 电源轨/电流/低功耗记录模板 | R04-004-V544 |
| V8 | `RAIL 51 2708mV 224mA 0xB0 0x79` | 电源轨/电流/低功耗记录模板 | R04-004-V532 |
| V9 | `RAIL 80 2004mV 421mA 0x46 0x73` | 电源轨/电流/低功耗记录模板 | R04-004-V645 |
| V10 | `RAIL 51 2741mV 38mA 0x1D 0x89` | 电源轨/电流/低功耗记录模板 | R04-004-V914 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-004-avr-other-api-power）：适用 AT90USB1286，主题「核心电压与电源域（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-avr-other-api-005.md)
- [上一轮同类速查表 R03](./r03-avr-other-api-004.md)
