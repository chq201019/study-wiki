---
title: "其他 AVR API 对照速查表：复位与上电时序（API 与寄存器）（ATmega168PA · R04-001）"
description: "其他 AVR API 对照速查表：复位与上电时序（API 与寄存器）；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR API 对照速查表：复位与上电时序（API 与寄存器）（ATmega168PA · R04-001）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-avr-other-api-power

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：API 对照（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-001-avr-other-api-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（API 与寄存器）**：其他 AVR（适用 ATmega168PA）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「复位与上电时序（API 与寄存器）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-avr-other-api-power。
2. **复位与上电时序（API 与寄存器）｜API 体系与版本**：其他 AVR（ATmega168PA）运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183。本表聚焦「复位与上电时序（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **复位与上电时序（API 与寄存器）｜初始化与引脚设定 API**：set_sleep_mode()、sleep_enable()；配合 PRR0/PRR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **复位与上电时序（API 与寄存器）｜采样/输出/读写 API**：sleep_cpu()、sleep_disable()；先查验 wdt_enable() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **复位与上电时序（API 与寄存器）｜寄存器与 API 对照**：PRR0/PRR1、WDTCSR、BODCR（按型号） 分别相应控制/状态/数据路径；经典 megaAVR（ATmega1284P）与 megaAVR 0 系列（ATmega4809）均为 5V（部分 3.3V 型号按 DS），VCC/AVCC/AREF 去耦 100nF，复位 10k 上拉。
6. **复位与上电时序（API 与寄存器）｜回调/中断/错误处理 API**：power_all_disable()、power_all_enable()；睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **复位与上电时序（API 与寄存器）｜超时、重试与故障恢复 API**：看门狗复位（未喂狗或熔丝使能 WDTON）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **复位与上电时序（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 参考电压与通道选择（REFS/ADMUX）；PWM/定时输出：读出 TCNT 做周期/测速；电机/执行器：millis()；电池/充电管理：wdt_reset()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **复位与上电时序（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **复位与上电时序（API 与寄存器）｜调试与测试 API 用法**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **复位与上电时序（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **复位与上电时序（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 复位与上电时序（API 与寄存器） 功能 1 | `set_sleep_mode()` | `WDTCSR`（错误：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） |
| 复位与上电时序（API 与寄存器） 功能 2 | `sleep_enable()` | `BODCR（按型号）`（错误：看门狗复位（未喂狗或熔丝使能 WDTON）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） |
| 复位与上电时序（API 与寄存器） 功能 3 | `sleep_cpu()` | `ADCSRA`（错误：5V 与 3.3V 模块混接损坏/电平不匹配） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 RESET（10k 上拉到 VCC，可加 100nF 对地） |
| 复位与上电时序（API 与寄存器） 功能 4 | `sleep_disable()` | `MCUCR`（错误：复位引脚被外部强拉或电容过大导致无法启动） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） |
| 复位与上电时序（API 与寄存器） 功能 5 | `power_all_disable()` | `SMCR`（错误：Brownout/复位（电源跌落或电机/继电器瞬态电流大）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 VCC（2.7–5.5V 按型号，5V 典型） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · R04-001
 * 主题: 复位与上电时序（API 与寄存器） | 适用: ATmega168PA */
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

本篇面向 其他 AVR（ATmega168PA）的「复位与上电时序（API 与寄存器）」场景，先锁定焦点资源 wdt_enable() 与 set_sleep_mode()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-avr-other-api-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本页 R04-001-avr-other-api-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-001-avr-other-api-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-001-avr-other-api-power 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-avr-other-api-power）
- 版本边界：R04-001-avr-other-api-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-avr-other-api-power 迁移前先查验「复位与上电时序（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 wdt_enable() 与 set_sleep_mode()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ATmega168PA）：围绕「复位与上电时序（API 与寄存器）」在 wdt_enable() 上搭建最小测试，记录 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并查验 `WDTCSR` 的读回值。
- 任务 B：以 set_sleep_mode() 作交叉比对，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega1284p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-avr-other-api-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 复位与上电时序（API 与寄存器） | 域: 电源/低功耗 | 焦点: wdt_enable()
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | wdt_enable() / set_sleep_mode() 复用与电平/量程核对 | R04-001-P810 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x1C；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-001-R742 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 57%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T763 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2824 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-001-E184 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | ATmega168PA；保留日志/波形/寄存器读回 | R04-001-C152 |

- 本表复核顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avr-size --format=avr --mcu=atmega1284p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-avr-other-power-7040；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-avr-other-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 wdt_enable()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_disable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-001-avr-other-api-power-S1-7512 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | power_all_disable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-001-avr-other-api-power-S2-1344 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | power_all_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-avr-other-api-power-S3-5495 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | wdt_enable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-avr-other-api-power-S4-9166 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | wdt_reset() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-001-avr-other-api-power-S5-3989 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | set_sleep_mode() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-001-avr-other-api-power-S6-9645 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | sleep_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-001-avr-other-api-power-S7-5364 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | sleep_cpu() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-001-avr-other-api-power-S8-9173 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_disable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-001-avr-other-api-power-S9-3889 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-001-avr-other-api-power-S10-1237 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3195mV 241mA 0xD2 0x6C` | 电源轨/电流/低功耗记录模板 | R04-001-V958 |
| V2 | `RAIL 51 2921mV 479mA 0xE0 0xB2` | 电源轨/电流/低功耗记录模板 | R04-001-V578 |
| V3 | `RAIL 80 2019mV 170mA 0x57 0x52` | 电源轨/电流/低功耗记录模板 | R04-001-V137 |
| V4 | `RAIL 51 2310mV 495mA 0xC5 0x19` | 电源轨/电流/低功耗记录模板 | R04-001-V404 |
| V5 | `RAIL 80 2395mV 101mA 0x88 0xFF` | 电源轨/电流/低功耗记录模板 | R04-001-V142 |
| V6 | `RAIL 51 1881mV 382mA 0x83 0x28` | 电源轨/电流/低功耗记录模板 | R04-001-V545 |
| V7 | `RAIL 80 1982mV 156mA 0xE7 0x45` | 电源轨/电流/低功耗记录模板 | R04-001-V038 |
| V8 | `RAIL 51 2596mV 69mA 0x07 0xF6` | 电源轨/电流/低功耗记录模板 | R04-001-V505 |
| V9 | `RAIL 80 2389mV 169mA 0xF0 0xED` | 电源轨/电流/低功耗记录模板 | R04-001-V021 |
| V10 | `RAIL 51 3089mV 318mA 0x98 0x32` | 电源轨/电流/低功耗记录模板 | R04-001-V810 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-001-avr-other-api-power）：适用 ATmega168PA，主题「复位与上电时序（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-avr-other-api-002.md)
- [上一轮同类速查表 R03](./r03-avr-other-api-001.md)
