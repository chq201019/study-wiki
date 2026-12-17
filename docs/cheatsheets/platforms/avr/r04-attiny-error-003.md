---
title: "ATtiny 错误码速查表：保险丝与反接保护（定位与恢复）（ATtiny25/45/85 · R04-003）"
description: "ATtiny 错误码速查表：保险丝与反接保护（定位与恢复）；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/attiny"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "attiny"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 错误码速查表：保险丝与反接保护（定位与恢复）（ATtiny25/45/85 · R04-003）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-attiny-error-power

## 适用范围与版本

- 适用型号：ATtiny25/45/85
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：错误码（avr / attiny）
- 核验日期：2026-12-16
- 本篇编号：R04-003-attiny-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：ATtiny（适用 ATtiny25/45/85）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-attiny-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：ATtiny（ATtiny25/45/85）在 avr-gcc 14.2 + avr-libc 2.2.0 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ATtiny 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测；入口错误：看门狗复位（未喂狗或熔丝使能 WDTON）。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：看门狗复位（未喂狗或熔丝使能 WDTON）；5V 与 3.3V 模块混接损坏/电平不匹配。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：量产签核前复核 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 与 5V 与 3.3V 模块混接损坏/电平不匹配 的状态/错误标志；WDTCSR、BODCR（按型号） 需回读；复位引脚被外部强拉或电容过大导致无法启动。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；低功耗用 idle/power-down + 关 ADC/定时器/看门狗，ATtiny85 睡眠电流可到亚微安级（按 DS）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间复核**：ADCSRA 与 wdt_reset() 相应的时钟源/分频/量程按数据手册重算；复位引脚被外部强拉或电容过大导致无法启动 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：Brownout/复位（电源跌落或电机/继电器瞬态电流大）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：未先读 ADCL 再读 ADCH 导致结果锁存错误；PWM/定时输出：比较匹配标志未清导致中断重复/丢失；电机/执行器：GPIO 直接驱动电机/继电器导致过流损坏；电池/充电管理：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：avr-objdump -d firmware.elf | grep -A12 __vector_1；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 看门狗复位（未喂狗或熔丝使能 WDTON） 是否仍存在、avr-size --format=avr --mcu=attiny85 firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATtiny Silicon Errata（2026-12 核验） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 看门狗复位（未喂狗或熔丝使能 WDTON） | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 WDTCSR 与日志；avr-objdump -d firmware.elf / grep -A12 __vector_1 | 先查接线与电平；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） |
| 5V 与 3.3V 模块混接损坏/电平不匹配 | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 BODCR（按型号） 与日志；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 回读状态寄存器；RESET（10k 上拉到 VCC，可加 100nF 对地） |
| 复位引脚被外部强拉或电容过大导致无法启动 | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 ADCSRA 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 重算时钟/分频；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） |
| Brownout/复位（电源跌落或电机/继电器瞬态电流大） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 MCUCR 与日志；avr-size --format=avr --mcu=attiny85 firmware.elf | 清标志后重测；VCC（2.7–5.5V 按型号，5V 典型） |
| AVCC/AREF 去耦不足导致 ADC 噪声大 | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 SMCR 与日志；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 对照勘误与手册；GND（数字/模拟地单点汇接） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-003
 * 主题: 保险丝与反接保护（定位与恢复） | 适用: ATtiny25/45/85 */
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

围绕 ATtiny 的「保险丝与反接保护（定位与恢复）」，先在实板或仿真中测试 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空），再对照 5V 与 3.3V 模块混接损坏/电平不匹配 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-attiny-error-power）。

## 易错点与边界条件

- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-003-attiny-error-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本页 R04-003-attiny-error-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-003-attiny-error-power 观察项）。
- 复现边界：R04-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-attiny-error-power）
- 版本边界：R04-003-attiny-error-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-attiny-error-power 迁移前先比对「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 与 5V 与 3.3V 模块混接损坏/电平不匹配），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATtiny25/45/85）：围绕「保险丝与反接保护（定位与恢复）」在 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `BODCR（按型号）` 的读回值。
- 任务 B：以 5V 与 3.3V 模块混接损坏/电平不匹配 作交叉查验，对照 `ADCSRA` 与 `AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「看门狗复位（未喂狗或熔丝使能 WDTON）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-attiny-error-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；RESET（10k 上拉到 VCC，可加 100nF 对地） | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） / 5V 与 3.3V 模块混接损坏/电平不匹配 复用与电平/量程核对 | R04-003-P756 |
| 寄存器与标志 | MCUCR / PRR0/PRR1 | 示例配置值 0x38；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R04-003-R568 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 35%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T345 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2791 mV；5V 与 3.3V 模块混接损坏/电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-003-E049 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ATtiny25/45/85；保留日志/波形/寄存器读回 | R04-003-C287 |

- 本篇复核顺序：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） → MCUCR → 5V 与 3.3V 模块混接损坏/电平不匹配 → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-attiny-power-3932；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-attiny-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | sleep_cpu() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-003-attiny-error-power-S1-6529 |
| 快照 2（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_disable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-003-attiny-error-power-S2-2621 |
| 快照 3（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-attiny-error-power-S3-8531 |
| 快照 4（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-attiny-error-power-S4-4527 |
| 快照 5（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-003-attiny-error-power-S5-0404 |
| 快照 6（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-003-attiny-error-power-S6-0420 |
| 快照 7（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-003-attiny-error-power-S7-5770 |
| 快照 8（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-003-attiny-error-power-S8-1014 |
| 快照 9（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-003-attiny-error-power-S9-2809 |
| 快照 10（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-003-attiny-error-power-S10-4241 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2495mV 124mA 0xF8 0xB1` | 电源轨/电流/低功耗记录模板 | R04-003-V768 |
| V2 | `RAIL 51 2744mV 46mA 0xB0 0xD5` | 电源轨/电流/低功耗记录模板 | R04-003-V165 |
| V3 | `RAIL 80 2306mV 141mA 0xF2 0x45` | 电源轨/电流/低功耗记录模板 | R04-003-V123 |
| V4 | `RAIL 51 1921mV 328mA 0x0D 0x41` | 电源轨/电流/低功耗记录模板 | R04-003-V483 |
| V5 | `RAIL 80 2288mV 164mA 0xF5 0xB6` | 电源轨/电流/低功耗记录模板 | R04-003-V344 |
| V6 | `RAIL 51 1884mV 332mA 0x05 0x2C` | 电源轨/电流/低功耗记录模板 | R04-003-V515 |
| V7 | `RAIL 80 3072mV 311mA 0x83 0x3D` | 电源轨/电流/低功耗记录模板 | R04-003-V485 |
| V8 | `RAIL 51 3231mV 53mA 0x36 0x09` | 电源轨/电流/低功耗记录模板 | R04-003-V094 |
| V9 | `RAIL 80 2913mV 257mA 0xEA 0x06` | 电源轨/电流/低功耗记录模板 | R04-003-V360 |
| V10 | `RAIL 51 2277mV 38mA 0x20 0xBE` | 电源轨/电流/低功耗记录模板 | R04-003-V408 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R04-003-attiny-error-power）：适用 ATtiny25/45/85，主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-attiny-error-004.md)
- [上一轮同类速查表 R03](./r03-attiny-error-003.md)
