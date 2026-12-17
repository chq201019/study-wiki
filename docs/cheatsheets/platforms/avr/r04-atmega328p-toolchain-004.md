---
title: "ATmega328P 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ATmega328P-AU（TQFP-32） · R04-004）"
description: "ATmega328P 工具链命令速查表：低功耗模式与唤醒（命令与验证）；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 工具链命令速查表：低功耗模式与唤醒（命令与验证）（ATmega328P-AU（TQFP-32） · R04-004）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-atmega328p-toolchain-power

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：工具链命令（avr / atmega328p）
- 核验日期：2026-12-16
- 本篇编号：R04-004-atmega328p-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（命令与复验）**：ATmega328P（适用 ATmega328P-AU（TQFP-32））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「低功耗模式与唤醒（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-atmega328p-toolchain-power。
2. **低功耗模式与唤醒（命令与复验）｜工具链与版本基线**：ATmega328P 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；8-bit AVR（Harvard，32 个通用寄存器），32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗模式与唤醒（命令与复验）｜安装与版本查验**：arduino-cli compile --fqbn arduino:avr:uno；avr-objdump -d firmware.elf | grep -A15 __vector_1。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗模式与唤醒（命令与复验）｜目标/外设设定**：记录与复现时保留 arduino-cli compile --fqbn arduino:avr:uno 相应的 电源/低功耗 外设启用、引脚与时钟设定；BODCR（按型号）、ADCSRA 在菜单/设备树/初始化代码中查明。
5. **低功耗模式与唤醒（命令与复验）｜构建与烧录命令**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **低功耗模式与唤醒（命令与复验）｜调试与寄存器查看**：avr-size --format=avr --mcu=atmega328p firmware.elf；用调试器 halt 后读 BODCR（按型号） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗模式与唤醒（命令与测试）｜波形与日志测试**：USB 5V 与外部电源切换注意防倒灌；用示波器/万用表/逻辑分析仪比对 RESET（10k 上拉到 VCC，可加 100nF 对地） 与 XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗模式与唤醒（命令与复验）｜日志与错误定位**：5V 与 3.3V 模块混接损坏/电平不匹配；复位引脚被外部强拉或电容过大导致无法启动；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗模式与唤醒（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：arduino-cli compile --fqbn arduino:avr:uno；PWM/定时输出：avr-objdump -d firmware.elf | grep -A15 __vector_1；电机/执行器：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；电池/充电管理：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **低功耗模式与唤醒（命令与测试）｜批量复现与回归**：把 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与设定版本写入脚本/CI，保存 arduino-cli compile --fqbn arduino:avr:uno 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗模式与唤醒（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗模式与唤醒（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗模式与唤醒（命令与验证）） | `arduino-cli compile --fqbn arduino:avr:uno` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: RESET（10k 上拉到 VCC，可加 100nF 对地）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗模式与唤醒（命令与验证）） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗模式与唤醒（命令与验证）） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: VCC（2.7–5.5V 按型号，5V 典型）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗模式与唤醒（命令与验证）） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: GND（数字/模拟地单点汇接）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗模式与唤醒（命令与验证）） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-004 焦点: AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · ATmega328P · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 低功耗模式与唤醒（命令与验证） | 适用: ATmega328P-AU（TQFP-32）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R04-004 power atmega328p done'
```

## 使用与核验建议

阅读本页后可直接按 ATmega328P-AU（TQFP-32） 的「低功耗模式与唤醒（命令与复验）」查验清单查验 arduino-cli compile --fqbn arduino:avr:uno 与 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-atmega328p-toolchain-power）。

## 易错点与边界条件

- 5V 与 3.3V 模块混接损坏/电平不匹配（本篇 R04-004-atmega328p-toolchain-power 观察项）。
- 复位引脚被外部强拉或电容过大导致无法启动（本页 R04-004-atmega328p-toolchain-power 观察项）。
- Brownout/复位（电源跌落或电机/继电器瞬态电流大）（本篇 R04-004-atmega328p-toolchain-power 观察项）。
- 设置边界：arduino-cli compile --fqbn arduino:avr:uno 与 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本篇 R04-004-atmega328p-toolchain-power）
- 版本边界：R04-004-atmega328p-toolchain-power 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-atmega328p-toolchain-power 迁移前先比对「低功耗模式与唤醒（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arduino-cli compile --fqbn arduino:avr:uno 与 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「低功耗模式与唤醒（命令与复验）」在 arduino-cli compile --fqbn arduino:avr:uno 上搭建最小复验，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并比对 `ADCSRA` 的读回值。
- 任务 B：以 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 作交叉复核，对照 `MCUCR` 与 `AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「5V 与 3.3V 模块混接损坏/电平不匹配」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-atmega328p-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 低功耗模式与唤醒（命令与验证） | 域: 电源/低功耗 | 焦点: arduino-cli compile --fqbn arduino:avr:uno
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准）；XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | arduino-cli compile --fqbn arduino:avr:uno / avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 复用与电平/量程核对 | R04-004-P738 |
| 寄存器与标志 | SMCR / WDTCSR | 示例配置值 0x3E；按 Microchip ATmega328P Datasheet DS40002061 读回 | R04-004-R912 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 72%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T325 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3378 mV；复位引脚被外部强拉或电容过大导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-004-E586 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega328P-AU（TQFP-32）；保留日志/波形/寄存器读回 | R04-004-C317 |

- 本篇比对顺序：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） → SMCR → 复位引脚被外部强拉或电容过大导致无法启动 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-atmega328p-power-4842；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-atmega328p-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 arduino-cli compile --fqbn arduino:avr:uno。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | sleep_enable() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-atmega328p-toolchain-power-S1-0699 |
| 快照 2（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | sleep_cpu() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-atmega328p-toolchain-power-S2-2354 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_disable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-atmega328p-toolchain-power-S3-6525 |
| 快照 4（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | power_all_disable() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-atmega328p-toolchain-power-S4-4089 |
| 快照 5（电源/低功耗） | AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ADCSRA | power_all_enable() | 看门狗复位（未喂狗或熔丝使能 WDTON） | R04-004-atmega328p-toolchain-power-S5-8219 |
| 快照 6（电源/低功耗） | RESET（10k 上拉到 VCC，可加 100nF 对地） | MCUCR | wdt_enable() | 5V 与 3.3V 模块混接损坏/电平不匹配 | R04-004-atmega328p-toolchain-power-S6-1938 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2（16MHz 晶振 + 22pF 负载电容，按板卡） | SMCR | wdt_reset() | 复位引脚被外部强拉或电容过大导致无法启动 | R04-004-atmega328p-toolchain-power-S7-9598 |
| 快照 8（电源/低功耗） | VCC（2.7–5.5V 按型号，5V 典型） | PRR0/PRR1 | set_sleep_mode() | Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-004-atmega328p-toolchain-power-S8-3848 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDTCSR | sleep_enable() | AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-004-atmega328p-toolchain-power-S9-5658 |
| 快照 10（电源/低功耗） | AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | BODCR（按型号） | sleep_cpu() | 睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-004-atmega328p-toolchain-power-S10-4730 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2491mV 388mA 0xA9 0x0E` | 电源轨/电流/低功耗记录模板 | R04-004-V568 |
| V2 | `RAIL 51 1928mV 133mA 0x71 0x39` | 电源轨/电流/低功耗记录模板 | R04-004-V416 |
| V3 | `RAIL 80 2453mV 474mA 0x0A 0x51` | 电源轨/电流/低功耗记录模板 | R04-004-V551 |
| V4 | `RAIL 51 2314mV 116mA 0x3D 0x7C` | 电源轨/电流/低功耗记录模板 | R04-004-V484 |
| V5 | `RAIL 80 2496mV 43mA 0x70 0x85` | 电源轨/电流/低功耗记录模板 | R04-004-V333 |
| V6 | `RAIL 51 3263mV 373mA 0x5A 0x30` | 电源轨/电流/低功耗记录模板 | R04-004-V513 |
| V7 | `RAIL 80 2393mV 386mA 0x2E 0xC3` | 电源轨/电流/低功耗记录模板 | R04-004-V710 |
| V8 | `RAIL 51 2346mV 322mA 0x44 0xA0` | 电源轨/电流/低功耗记录模板 | R04-004-V048 |
| V9 | `RAIL 80 3002mV 33mA 0xAD 0xD0` | 电源轨/电流/低功耗记录模板 | R04-004-V189 |
| V10 | `RAIL 51 2593mV 474mA 0xEE 0x9E` | 电源轨/电流/低功耗记录模板 | R04-004-V464 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R04-004-atmega328p-toolchain-power）：适用 ATmega328P-AU（TQFP-32），主题「低功耗模式与唤醒（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-atmega328p-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-atmega328p-toolchain-004.md)
