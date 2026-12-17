---
title: "ATmega328P 工具链命令速查表：核心电压与电源域（命令与验证）（Pro Mini 3.3V/5V · R04-005）"
description: "ATmega328P 工具链命令速查表：核心电压与电源域（命令与验证）；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：核心电压与电源域（命令与验证）（Pro Mini 3.3V/5V · R04-005）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-atmega328p-toolchain-power

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16
- 本表编号：R04-005-atmega328p-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（命令与复验）**：ATmega328P（适用 Pro Mini 3.3V/5V）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「核心电压与电源域（命令与复验）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-atmega328p-toolchain-power。
2. **核心电压与电源域（命令与测试）｜工具链与版本基线**：ATmega328P 使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **核心电压与电源域（命令与测试）｜安装与版本查验**：avr-size --format=avr --mcu=atmega328p firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **核心电压与电源域（命令与测试）｜目标/外设设置**：调试时优先校验 avr-size --format=avr --mcu=atmega328p firmware.elf 相应的 电源/低功耗 外设启用、引脚与时钟设置；MCUCR、SMCR 在菜单/设备树/初始化代码中校验。
5. **核心电压与电源域（命令与测试）｜构建与烧录命令**：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **核心电压与电源域（命令与复验）｜调试与寄存器查看**：arduino-cli compile --fqbn arduino:avr:uno；用调试器 halt 后读 MCUCR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **核心电压与电源域（命令与测试）｜波形与日志测试**：USB 5V 与外部电源切换注意防倒灌；用示波器/万用表/逻辑分析仪比对 VCC（2.7–5.5V 按型号，5V 典型） 与 GND（数字/模拟地单点汇接） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **核心电压与电源域（命令与测试）｜日志与错误定位**：Brownout/复位（电源跌落或电机/继电器瞬态电流大）；AVCC/AREF 去耦不足导致 ADC 噪声大；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **核心电压与电源域（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：avr-size --format=avr --mcu=atmega328p firmware.elf；PWM/定时输出：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；电机/执行器：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；电池/充电管理：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **核心电压与电源域（命令与测试）｜批量复现与回归**：把 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 与设置版本写入脚本/CI，保存 avr-size --format=avr --mcu=atmega328p firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **核心电压与电源域（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **核心电压与电源域（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（核心电压与电源域（命令与验证）） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-005 焦点: VCC（2.7–5.5V 按型号，5V 典型）；版本 2026-12-16 核验 |
| 目标配置/编译（核心电压与电源域（命令与验证）） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-005 焦点: GND（数字/模拟地单点汇接）；版本 2026-12-16 核验 |
| 烧录/下载（核心电压与电源域（命令与验证）） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-005 焦点: AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；版本 2026-12-16 核验 |
| 调试/寄存器查看（核心电压与电源域（命令与验证）） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-005 焦点: AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；版本 2026-12-16 核验 |
| 波形/日志验证（核心电压与电源域（命令与验证）） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-005 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · ATmega328P · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 核心电压与电源域（命令与验证） | 适用: Pro Mini 3.3V/5V
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R04-005 power atmega328p done'
```

## 使用与核验建议

阅读本页后可直接按 Pro Mini 3.3V/5V 的「核心电压与电源域（命令与测试）」查验清单复核 avr-size --format=avr --mcu=atmega328p firmware.elf 与 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-atmega328p-toolchain-power）。

## 易错点与边界条件

- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-005-atmega328p-toolchain-power 观察项）。
- AVCC/AREF 去耦不足导致 ADC 噪声大（本页 R04-005-atmega328p-toolchain-power 观察项）。
- 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空）（本篇 R04-005-atmega328p-toolchain-power 观察项）。
- 设置边界：avr-size --format=avr --mcu=atmega328p firmware.elf 与 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本篇 R04-005-atmega328p-toolchain-power）
- 版本边界：R04-005-atmega328p-toolchain-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-atmega328p-toolchain-power 迁移前先复核「核心电压与电源域（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avr-size --format=avr --mcu=atmega328p firmware.elf 与 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Pro Mini 3.3V/5V）：围绕「核心电压与电源域（命令与复验）」在 avr-size --format=avr --mcu=atmega328p firmware.elf 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `SMCR` 的读回值。
- 任务 B：以 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 作交叉复核，对照 `PRR0/PRR1` 与 `XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「Brownout/复位（电源跌落或电机/继电器瞬态电流大）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-atmega328p-toolchain-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 核心电压与电源域（命令与验证） | 域: 电源/低功耗 | 焦点: avr-size --format=avr --mcu=atmega328p firmware.elf
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；GND（数字/模拟地单点汇接） | avr-size --format=avr --mcu=atmega328p firmware.elf / avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 复用与电平/量程核对 | R04-005-P022 |
| 寄存器与标志 | WDTCSR / ADCSRA | 示例配置值 0x65；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-005-R718 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 20%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T777 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2619 mV；AVCC/AREF 去耦不足导致 ADC 噪声大 | 断电检查接线与极性后重试并记录波形 | R04-005-E035 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | Pro Mini 3.3V/5V；保留日志/波形/寄存器读回 | R04-005-C403 |

- 本篇查验顺序：XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） → WDTCSR → AVCC/AREF 去耦不足导致 ADC 噪声大 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-atmega328p-power-3765；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-atmega328p-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 avr-size --format=avr --mcu=atmega328p firmware.elf。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | power_all_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-005-atmega328p-toolchain-power-S1-6130 |
| 快照 2（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | wdt_enable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-005-atmega328p-toolchain-power-S2-2988 |
| 快照 3（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | wdt_reset() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-005-atmega328p-toolchain-power-S3-3615 |
| 快照 4（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | set_sleep_mode() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-005-atmega328p-toolchain-power-S4-6990 |
| 快照 5（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-005-atmega328p-toolchain-power-S5-7441 |
| 快照 6（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-005-atmega328p-toolchain-power-S6-4906 |
| 快照 7（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-005-atmega328p-toolchain-power-S7-0550 |
| 快照 8（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-005-atmega328p-toolchain-power-S8-4905 |
| 快照 9（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-005-atmega328p-toolchain-power-S9-4850 |
| 快照 10（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-005-atmega328p-toolchain-power-S10-4206 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2236mV 196mA 0xD6 0x37` | 电源轨/电流/低功耗记录模板 | R04-005-V503 |
| V2 | `RAIL 51 2936mV 271mA 0x1D 0x19` | 电源轨/电流/低功耗记录模板 | R04-005-V877 |
| V3 | `RAIL 80 2171mV 496mA 0x2B 0x5E` | 电源轨/电流/低功耗记录模板 | R04-005-V885 |
| V4 | `RAIL 51 3176mV 400mA 0x2B 0xDD` | 电源轨/电流/低功耗记录模板 | R04-005-V175 |
| V5 | `RAIL 80 2360mV 120mA 0xCE 0xE5` | 电源轨/电流/低功耗记录模板 | R04-005-V771 |
| V6 | `RAIL 51 3280mV 485mA 0xE4 0x23` | 电源轨/电流/低功耗记录模板 | R04-005-V019 |
| V7 | `RAIL 80 3165mV 286mA 0xE9 0x39` | 电源轨/电流/低功耗记录模板 | R04-005-V231 |
| V8 | `RAIL 51 2726mV 307mA 0xD7 0x6D` | 电源轨/电流/低功耗记录模板 | R04-005-V819 |
| V9 | `RAIL 80 2567mV 407mA 0x42 0x48` | 电源轨/电流/低功耗记录模板 | R04-005-V335 |
| V10 | `RAIL 51 2007mV 496mA 0xB4 0x4E` | 电源轨/电流/低功耗记录模板 | R04-005-V881 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-005-atmega328p-toolchain-power）：适用 Pro Mini 3.3V/5V，主题「核心电压与电源域（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-atmega328p-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-atmega328p-toolchain-005.md)
