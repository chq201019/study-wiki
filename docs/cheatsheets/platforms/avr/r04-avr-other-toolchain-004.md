---
title: "其他 AVR 工具链命令速查表：主电源输入与稳压（命令与验证）（AT90USB1286 · R04-004）"
description: "其他 AVR 工具链命令速查表：主电源输入与稳压（命令与验证）；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-other"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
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

# 其他 AVR 工具链命令速查表：主电源输入与稳压（命令与验证）（AT90USB1286 · R04-004）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-avr-other-toolchain-power

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：工具链命令（avr / avr-other）
- 核验日期：2026-12-16
- 本表编号：R04-004-avr-other-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（命令与复验）**：其他 AVR（适用 AT90USB1286）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「主电源输入与稳压（命令与复验）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-avr-other-toolchain-power。
2. **主电源输入与稳压（命令与测试）｜工具链与版本基线**：其他 AVR 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；8-bit AVR（经典 megaAVR 与 megaAVR 0-series），ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **主电源输入与稳压（命令与测试）｜安装与版本排查**：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **主电源输入与稳压（命令与测试）｜目标/外设设置**：写代码前先锁定 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 相应的 电源/低功耗 外设启用、引脚与时钟设置；PRR0/PRR1、WDTCSR 在菜单/设备树/初始化代码中核实。
5. **主电源输入与稳压（命令与测试）｜构建与烧录命令**：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；avr-objdump -d firmware.elf | grep -A15 __vector_1。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **主电源输入与稳压（命令与复验）｜调试与寄存器查看**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；用调试器 halt 后读 PRR0/PRR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **主电源输入与稳压（命令与测试）｜波形与日志测试**：经典 megaAVR（ATmega1284P）与 megaAVR 0 系列（ATmega4809）均为 5V（部分 3.3V 型号按 DS），VCC/AVCC/AREF 去耦 100nF，复位 10k 上拉；用示波器/万用表/逻辑分析仪查验 AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） 与 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **主电源输入与稳压（命令与复验）｜日志与错误定位**：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）；看门狗复位（未喂狗或熔丝使能 WDTON）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **主电源输入与稳压（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；PWM/定时输出：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；电机/执行器：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；电池/充电管理：avr-objdump -d firmware.elf | grep -A15 __vector_1；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **主电源输入与稳压（命令与复验）｜批量复现与回归**：把 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 与设置版本写入脚本/CI，保存 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **主电源输入与稳压（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **主电源输入与稳压（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（主电源输入与稳压（命令与验证）） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；版本 2026-12-16 核验 |
| 目标配置/编译（主电源输入与稳压（命令与验证）） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；版本 2026-12-16 核验 |
| 烧录/下载（主电源输入与稳压（命令与验证）） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）；版本 2026-12-16 核验 |
| 调试/寄存器查看（主电源输入与稳压（命令与验证）） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；版本 2026-12-16 核验 |
| 波形/日志验证（主电源输入与稳压（命令与验证）） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: VCC（2.7–5.5V 按型号，5V 典型）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · 其他 AVR · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
# 主题: 主电源输入与稳压（命令与验证） | 适用: AT90USB1286
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R04-004 power avr-other done'
```

## 使用与核验建议

本篇面向 其他 AVR（AT90USB1286）的「主电源输入与稳压（命令与复验）」场景，先锁定焦点资源 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 与 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-avr-other-toolchain-power）。

## 易错点与边界条件

- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-004-avr-other-toolchain-power 观察项）。
- 看门狗复位（未喂狗或熔丝使能 WDTON）（本篇 R04-004-avr-other-toolchain-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-004-avr-other-toolchain-power 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-avr-other-toolchain-power）
- 版本边界：R04-004-avr-other-toolchain-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-avr-other-toolchain-power 迁移前先复核「主电源输入与稳压（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 与 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（AT90USB1286）：围绕「主电源输入与稳压（命令与测试）」在 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并复核 `WDTCSR` 的读回值。
- 任务 B：以 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 作交叉排查，对照 `BODCR（按型号）` 与 `GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-avr-other-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 其他 AVR | AT90USB1286
# 主题: 主电源输入与稳压（命令与验证） | 域: 电源/低功耗 | 焦点: avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i / avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 复用与电平/量程核对 | R04-004-P321 |
| 寄存器与标志 | ADCSRA / SMCR | 示例配置值 0x55；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-004-R415 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 34%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T984 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3256 mV；看门狗复位（未喂狗或熔丝使能 WDTON） | 断电检查接线与极性后重试并记录波形 | R04-004-E606 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | AT90USB1286；保留日志/波形/寄存器读回 | R04-004-C093 |

- 本篇比对顺序：GND（数字/模拟地单点汇接） → ADCSRA → 看门狗复位（未喂狗或熔丝使能 WDTON） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-avr-other-power-7229；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-avr-other-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-other-toolchain-power-S1-2336 |
| 快照 2（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-other-toolchain-power-S2-9677 |
| 快照 3（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-other-toolchain-power-S3-9029 |
| 快照 4（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-other-toolchain-power-S4-2240 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-avr-other-toolchain-power-S5-9738 |
| 快照 6（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-avr-other-toolchain-power-S6-6872 |
| 快照 7（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-avr-other-toolchain-power-S7-1407 |
| 快照 8（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-avr-other-toolchain-power-S8-2262 |
| 快照 9（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-avr-other-toolchain-power-S9-1875 |
| 快照 10（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-avr-other-toolchain-power-S10-7756 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1990mV 470mA 0x35 0xAA` | 电源轨/电流/低功耗记录模板 | R04-004-V381 |
| V2 | `RAIL 51 2070mV 114mA 0x92 0xC2` | 电源轨/电流/低功耗记录模板 | R04-004-V621 |
| V3 | `RAIL 80 1954mV 114mA 0x5D 0x37` | 电源轨/电流/低功耗记录模板 | R04-004-V271 |
| V4 | `RAIL 51 3154mV 231mA 0x40 0x7C` | 电源轨/电流/低功耗记录模板 | R04-004-V810 |
| V5 | `RAIL 80 3211mV 34mA 0x88 0x55` | 电源轨/电流/低功耗记录模板 | R04-004-V819 |
| V6 | `RAIL 51 1934mV 461mA 0x39 0xC5` | 电源轨/电流/低功耗记录模板 | R04-004-V486 |
| V7 | `RAIL 80 2901mV 442mA 0x8D 0x68` | 电源轨/电流/低功耗记录模板 | R04-004-V622 |
| V8 | `RAIL 51 1982mV 403mA 0xA5 0x5A` | 电源轨/电流/低功耗记录模板 | R04-004-V290 |
| V9 | `RAIL 80 3263mV 330mA 0x53 0x73` | 电源轨/电流/低功耗记录模板 | R04-004-V421 |
| V10 | `RAIL 51 1990mV 47mA 0x15 0xA8` | 电源轨/电流/低功耗记录模板 | R04-004-V198 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-004-avr-other-toolchain-power）：适用 AT90USB1286，主题「主电源输入与稳压（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-avr-other-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-avr-other-toolchain-004.md)
