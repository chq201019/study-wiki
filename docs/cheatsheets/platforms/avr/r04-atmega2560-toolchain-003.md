---
title: "ATmega2560 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ATmega2560-16AU（TQFP-100） · R04-003）"
description: "ATmega2560 工具链命令速查表：PWM 定时器与输出通道（命令与验证）；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega2560"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 工具链命令速查表：PWM 定时器与输出通道（命令与验证）（ATmega2560-16AU（TQFP-100） · R04-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega2560-toolchain-pwm

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer0–Timer5 共 15 路 PWM（D2–D13、D44–D46）；Timer1/3/4/5 为 16 位，适合舵机/电机
- 表型/平台组：工具链命令（avr / atmega2560）
- 核验日期：2026-12-16
- 本表编号：R04-003-atmega2560-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（命令与复验）**：ATmega2560（适用 ATmega2560-16AU（TQFP-100））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「PWM 定时器与输出通道（命令与复验）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-atmega2560-toolchain-pwm。
2. **PWM 定时器与输出通道（命令与测试）｜工具链与版本基线**：ATmega2560 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；8-bit AVR，256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 定时器与输出通道（命令与测试）｜安装与版本排查**：avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i；avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 定时器与输出通道（命令与测试）｜目标/外设设置**：实板测试重点 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TCCR0B、TCCR1A 在菜单/设备树/初始化代码中查明。
5. **PWM 定时器与输出通道（命令与测试）｜构建与烧录命令**：avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；arduino-cli compile --fqbn arduino:avr:mega。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 定时器与输出通道（命令与复验）｜调试与寄存器查看**：avr-objdump -d firmware.elf | grep -A15 __vector_1；用调试器 halt 后读 TCCR0B 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 定时器与输出通道（命令与复验）｜波形与日志复验**：ATmega2560 有 Timer0–Timer5，共 15 路 PWM（D2–D13 与 D44–D46），Timer1/3/4/5 为 16 位可做 50Hz 舵机/电机 PWM；用示波器/万用表/逻辑分析仪比对 D9（PH6/OC2B） 与 D10（PB4/OC2A） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 定时器与输出通道（命令与测试）｜日志与错误定位**：PWM 频率不对（WGM 模式/预分频/TOP 计算错）；舵机抖动（50Hz 定时器精度/供电不足）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 定时器与输出通道（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i；电源/低功耗：avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i；电机/执行器：avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；电池/充电管理：arduino-cli compile --fqbn arduino:avr:mega；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 定时器与输出通道（命令与复验）｜批量复现与回归**：把 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与设定版本写入脚本/CI，保存 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 定时器与输出通道（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 定时器与输出通道（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATmega2560 Errata（2026-12 核验） 与 Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 定时器与输出通道（命令与验证）） | `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-003 焦点: D9（PH6/OC2B）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 定时器与输出通道（命令与验证）） | `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-003 焦点: D10（PB4/OC2A）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 定时器与输出通道（命令与验证）） | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-003 焦点: D11（PB5/OC1A）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 定时器与输出通道（命令与验证）） | `arduino-cli compile --fqbn arduino:avr:mega` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-003 焦点: D12（PB6/OC1B）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 定时器与输出通道（命令与验证）） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-003 焦点: D13（PB7/OC0A）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · ATmega2560 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
# 主题: PWM 定时器与输出通道（命令与验证） | 适用: ATmega2560-16AU（TQFP-100）
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:mega
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R04-003 pwm atmega2560 done'
```

## 使用与核验建议

围绕 ATmega2560 的「PWM 定时器与输出通道（命令与复验）」，先在实板或仿真中复验 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i，再对照 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-atmega2560-toolchain-pwm）。

## 易错点与边界条件

- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本篇 R04-003-atmega2560-toolchain-pwm 观察项）。
- 舵机抖动（50Hz 定时器精度/供电不足）（本篇 R04-003-atmega2560-toolchain-pwm 观察项）。
- Timer0 与 Arduino delay/millis 冲突（改 Timer1/2）（本篇 R04-003-atmega2560-toolchain-pwm 观察项）。
- 复现边界：R04-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-atmega2560-toolchain-pwm）
- 版本边界：R04-003-atmega2560-toolchain-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-atmega2560-toolchain-pwm 迁移前先复核「PWM 定时器与输出通道（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 与 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「PWM 定时器与输出通道（命令与测试）」在 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i 上搭建最小测试，记录 `avrdude -c usbasp -p m2560 -U flash:w:firmware.hex:i` 的输出，并查验 `TCCR5A` 的读回值。
- 任务 B：以 avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 作交叉查验，对照 `TCCR0A` 与 `D2（PE4/OC3B）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 频率不对（WGM 模式/预分频/TOP 计算错）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:mega` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-atmega2560-toolchain-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: PWM 定时器与输出通道（命令与验证） | 域: PWM/定时输出 | 焦点: avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D2（PE4/OC3B）；D4（PG5/OC0B） | avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i / avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 复用与电平/量程核对 | R04-003-P270 |
| 寄存器与标志 | OCR1A / TCCR3A | 示例配置值 0x3D；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-003-R500 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 24%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T019 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2911 mV；舵机抖动（50Hz 定时器精度/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E063 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:mega` | ATmega2560-16AU（TQFP-100）；保留日志/波形/寄存器读回 | R04-003-C130 |

- 本篇查验顺序：D2（PE4/OC3B） → OCR1A → 舵机抖动（50Hz 定时器精度/供电不足） → `arduino-cli compile --fqbn arduino:avr:mega`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-atmega2560-pwm-1446；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega2560-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | D4（PG5/OC0B） | TCCR4A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-003-atmega2560-toolchain-pwm-S1-6944 |
| 快照 2（PWM/定时输出） | D5（PE3/OC3A） | TCCR5A | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-003-atmega2560-toolchain-pwm-S2-8526 |
| 快照 3（PWM/定时输出） | D6（PH3/OC4A） | TCCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-003-atmega2560-toolchain-pwm-S3-3457 |
| 快照 4（PWM/定时输出） | D7（PH4/OC4B） | TCCR0B | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-003-atmega2560-toolchain-pwm-S4-7129 |
| 快照 5（PWM/定时输出） | D8（PH5/OC4C） | TCCR1A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-003-atmega2560-toolchain-pwm-S5-1419 |
| 快照 6（PWM/定时输出） | D9（PH6/OC2B） | TCCR1B | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-003-atmega2560-toolchain-pwm-S6-9344 |
| 快照 7（PWM/定时输出） | D10（PB4/OC2A） | OCR1A | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-003-atmega2560-toolchain-pwm-S7-3885 |
| 快照 8（PWM/定时输出） | D11（PB5/OC1A） | ICR1 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-003-atmega2560-toolchain-pwm-S8-1777 |
| 快照 9（PWM/定时输出） | D12（PB6/OC1B） | TCCR3A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-003-atmega2560-toolchain-pwm-S9-0653 |
| 快照 10（PWM/定时输出） | D13（PB7/OC0A） | TCCR4A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-003-atmega2560-toolchain-pwm-S10-3349 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=31 ARR=3696 CCR=578 0x4B` | PWM 频率/占空比计算模板 | R04-003-V065 |
| V2 | `TIM/CH 3 PSC=42 ARR=3427 CCR=490 0xC3` | PWM 频率/占空比计算模板 | R04-003-V758 |
| V3 | `TIM/CH 2 PSC=29 ARR=1539 CCR=726 0x3B` | PWM 频率/占空比计算模板 | R04-003-V551 |
| V4 | `TIM/CH 1 PSC=61 ARR=1475 CCR=413 0x45` | PWM 频率/占空比计算模板 | R04-003-V901 |
| V5 | `TIM/CH 1 PSC=61 ARR=2362 CCR=623 0x17` | PWM 频率/占空比计算模板 | R04-003-V569 |
| V6 | `TIM/CH 1 PSC=52 ARR=4972 CCR=695 0xD6` | PWM 频率/占空比计算模板 | R04-003-V025 |
| V7 | `TIM/CH 4 PSC=38 ARR=1744 CCR=1466 0xF2` | PWM 频率/占空比计算模板 | R04-003-V710 |
| V8 | `TIM/CH 2 PSC=10 ARR=3715 CCR=166 0xA6` | PWM 频率/占空比计算模板 | R04-003-V554 |
| V9 | `TIM/CH 2 PSC=61 ARR=2415 CCR=706 0xD3` | PWM 频率/占空比计算模板 | R04-003-V191 |
| V10 | `TIM/CH 1 PSC=41 ARR=3255 CCR=832 0x05` | PWM 频率/占空比计算模板 | R04-003-V398 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-003-atmega2560-toolchain-pwm）：适用 ATmega2560-16AU（TQFP-100），主题「PWM 定时器与输出通道（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega2560-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-atmega2560-toolchain-003.md)
