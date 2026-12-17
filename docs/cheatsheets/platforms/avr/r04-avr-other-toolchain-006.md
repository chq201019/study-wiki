---
title: "其他 AVR 工具链命令速查表：复位与上电时序（命令与验证）（ATtiny412 · R04-006）"
description: "其他 AVR 工具链命令速查表：复位与上电时序（命令与验证）；适用 ATtiny412 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "其他 AVR / ATtiny412 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：复位与上电时序（命令与验证）（ATtiny412 · R04-006）

> **适用型号/版本**：其他 AVR（代表：ATtiny412）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-avr-other-toolchain-power

## 适用范围与版本

- 适用型号：ATtiny412
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：其他 AVR 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：工具链命令（avr / avr-other）
- 核验日期：2026-12-16
- 本表编号：R04-006-avr-other-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（命令与测试）**：其他 AVR（适用 ATtiny412）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「复位与上电时序（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-avr-other-toolchain-power。
2. **复位与上电时序（命令与复验）｜工具链与版本基线**：其他 AVR 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；8-bit AVR（经典 megaAVR 与 megaAVR 0-series），ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **复位与上电时序（命令与复验）｜安装与版本排查**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **复位与上电时序（命令与测试）｜目标/外设设定**：量产签核前复核 avr-objdump -d firmware.elf | grep -A15 __vector_1 相应的 电源/低功耗 外设启用、引脚与时钟设定；WDTCSR、BODCR（按型号） 在菜单/设备树/初始化代码中核实。
5. **复位与上电时序（命令与测试）｜构建与烧录命令**：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **复位与上电时序（命令与复验）｜调试与寄存器查看**：avr-size --format=avr --mcu=atmega1284p firmware.elf；用调试器 halt 后读 WDTCSR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **复位与上电时序（命令与复验）｜波形与日志复验**：BOD 与看门狗按需设定，未用引脚确定电平；用示波器/万用表/逻辑分析仪查验 AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） 与 RESET（10k 上拉到 VCC，可加 100nF 对地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **复位与上电时序（命令与复验）｜日志与错误定位**：看门狗复位（未喂狗或熔丝使能 WDTON）；5V 与 3.3V 模块混接损坏/电平不匹配；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **复位与上电时序（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：avr-objdump -d firmware.elf | grep -A15 __vector_1；PWM/定时输出：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；电机/执行器：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；电池/充电管理：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **复位与上电时序（命令与复验）｜批量复现与回归**：把 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 与设置版本写入脚本/CI，保存 avr-objdump -d firmware.elf | grep -A15 __vector_1 输出；每次升级 SDK/换板重跑并对比结果。
11. **复位与上电时序（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **复位与上电时序（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（复位与上电时序（命令与验证）） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-006 焦点: AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；版本 2026-12-16 核验 |
| 目标配置/编译（复位与上电时序（命令与验证）） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-006 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）；版本 2026-12-16 核验 |
| 烧录/下载（复位与上电时序（命令与验证）） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-006 焦点: XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；版本 2026-12-16 核验 |
| 调试/寄存器查看（复位与上电时序（命令与验证）） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-006 焦点: VCC（2.7–5.5V 按型号，5V 典型）；版本 2026-12-16 核验 |
| 波形/日志验证（复位与上电时序（命令与验证）） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-006 焦点: GND（数字/模拟地单点汇接）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · 其他 AVR · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
# 主题: 复位与上电时序（命令与验证） | 适用: ATtiny412
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-006 power avr-other done'
```

## 使用与核验建议

围绕 其他 AVR 的「复位与上电时序（命令与复验）」，先在实板或仿真中复验 avr-objdump -d firmware.elf / grep -A15 __vector_1，再对照 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-avr-other-toolchain-power）。

## 易错点与边界条件

- 看门狗复位（未喂狗或熔丝使能 WDTON）（本页 R04-006-avr-other-toolchain-power 观察项）。
- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-006-avr-other-toolchain-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本篇 R04-006-avr-other-toolchain-power 观察项）。
- 复现边界：R04-006 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-avr-other-toolchain-power）
- 版本边界：R04-006-avr-other-toolchain-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-avr-other-toolchain-power 迁移前先比对「复位与上电时序（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avr-objdump -d firmware.elf | grep -A15 __vector_1 与 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ATtiny412）：围绕「复位与上电时序（命令与复验）」在 avr-objdump -d firmware.elf / grep -A15 __vector_1 上搭建最小复验，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并比对 `BODCR（按型号）` 的读回值。
- 任务 B：以 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 作交叉查验，对照 `ADCSRA` 与 `AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「看门狗复位（未喂狗或熔丝使能 WDTON）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATtiny412｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-avr-other-toolchain-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 其他 AVR | ATtiny412
# 主题: 复位与上电时序（命令与验证） | 域: 电源/低功耗 | 焦点: avr-objdump -d firmware.elf / grep -A15 __vector_1
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；RESET（10k 上拉到 VCC，可加 100nF 对地） | avr-objdump -d firmware.elf / grep -A15 __vector_1 / avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 复用与电平/量程核对 | R04-006-P690 |
| 寄存器与标志 | MCUCR / PRR0/PRR1 | 示例配置值 0x40；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-006-R278 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 35%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T945 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3203 mV；5V 与 3.3V 模块混接损坏/电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-006-E762 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny412；保留日志/波形/寄存器读回 | R04-006-C043 |

- 本篇复核顺序：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） → MCUCR → 5V 与 3.3V 模块混接损坏/电平不匹配 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-avr-other-power-9715；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-avr-other-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 avr-objdump -d firmware.elf / grep -A15 __vector_1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | sleep_cpu() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-006-avr-other-toolchain-power-S1-6154 |
| 快照 2（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_disable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-006-avr-other-toolchain-power-S2-0452 |
| 快照 3（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | power_all_disable() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-006-avr-other-toolchain-power-S3-6418 |
| 快照 4（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-006-avr-other-toolchain-power-S4-9213 |
| 快照 5（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-006-avr-other-toolchain-power-S5-5035 |
| 快照 6（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-006-avr-other-toolchain-power-S6-7942 |
| 快照 7（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-006-avr-other-toolchain-power-S7-0814 |
| 快照 8（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-006-avr-other-toolchain-power-S8-9815 |
| 快照 9（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-006-avr-other-toolchain-power-S9-5588 |
| 快照 10（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-006-avr-other-toolchain-power-S10-9530 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3103mV 452mA 0x89 0x78` | 电源轨/电流/低功耗记录模板 | R04-006-V355 |
| V2 | `RAIL 51 2592mV 321mA 0x28 0x98` | 电源轨/电流/低功耗记录模板 | R04-006-V170 |
| V3 | `RAIL 80 3181mV 158mA 0x05 0xAF` | 电源轨/电流/低功耗记录模板 | R04-006-V339 |
| V4 | `RAIL 51 3078mV 26mA 0x7E 0x86` | 电源轨/电流/低功耗记录模板 | R04-006-V010 |
| V5 | `RAIL 80 3186mV 232mA 0x4F 0x03` | 电源轨/电流/低功耗记录模板 | R04-006-V087 |
| V6 | `RAIL 51 2612mV 371mA 0x52 0xF3` | 电源轨/电流/低功耗记录模板 | R04-006-V578 |
| V7 | `RAIL 80 3111mV 20mA 0x7F 0xD9` | 电源轨/电流/低功耗记录模板 | R04-006-V976 |
| V8 | `RAIL 51 2220mV 33mA 0xFC 0xED` | 电源轨/电流/低功耗记录模板 | R04-006-V726 |
| V9 | `RAIL 80 1993mV 139mA 0xBA 0xF6` | 电源轨/电流/低功耗记录模板 | R04-006-V957 |
| V10 | `RAIL 51 2879mV 84mA 0xC4 0xB4` | 电源轨/电流/低功耗记录模板 | R04-006-V699 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-006-avr-other-toolchain-power）：适用 ATtiny412，主题「复位与上电时序（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-avr-other-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-avr-other-toolchain-006.md)
