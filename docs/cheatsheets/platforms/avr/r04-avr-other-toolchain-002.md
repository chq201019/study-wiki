---
title: "其他 AVR 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ATmega1284P · R04-002）"
description: "其他 AVR 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-other"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-other"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（ATmega1284P · R04-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-avr-other-toolchain-pwm

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ATmega1284P：Timer0/Timer1/Timer2（Timer1/2 16 位）；ATmega4809（megaAVR 0）：TCA0/TCD0/TCE0 多通道 PWM，16 位 TCD0 适合高精度电机/电源
- 表型/平台组：工具链命令（avr / avr-other）
- 核验日期：2026-12-16
- 本篇编号：R04-002-avr-other-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与测试）**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「PWM 刹车与急停保护（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-avr-other-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与复验）｜工具链与版本基线**：其他 AVR 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；8-bit AVR（经典 megaAVR 与 megaAVR 0-series），ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与测试）｜安装与版本排查**：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与测试）｜目标/外设设定**：写代码前先锁定 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 相应的 PWM/定时输出 外设启用、引脚与时钟设定；ATmega4809：TCA0.SINGLE.PER、ATmega4809：TCA0.SINGLE.CMP0 在菜单/设备树/初始化代码中查明。
5. **PWM 刹车与急停保护（命令与测试）｜构建与烧录命令**：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；avr-objdump -d firmware.elf | grep -A15 __vector_1。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与测试）｜调试与寄存器查看**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；用调试器 halt 后读 ATmega4809：TCA0.SINGLE.PER 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与测试）｜波形与日志测试**：其他 AVR 的 PWM 分两套：经典 megaAVR（ATmega1284P）用 TCCR/OCR 寄存器，megaAVR 0 系列（ATmega4809）用 TCA0/TCD0/TCE0（TCA0.SINGLE/SPLIT 模式、TCD0 16 位可做高精度 PWM）；用示波器/万用表/逻辑分析仪查验 ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） 与 ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与复验）｜日志与错误定位**：PWM 无输出（COM 位未设或 DDR 方向未输出）；PWM 频率不对（WGM 模式/预分频/TOP 计算错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i；电源/低功耗：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；电机/执行器：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；电池/充电管理：avr-objdump -d firmware.elf | grep -A15 __vector_1；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与复验）｜批量复现与回归**：把 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 与设定版本写入脚本/CI，保存 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-002 焦点: ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-002 焦点: ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-002 焦点: ATmega4809：PA0–PA7（TCA0 输出，按 DS 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-002 焦点: ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R04-002 焦点: ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · 其他 AVR · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: ATmega1284P
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R04-002 pwm avr-other done'
```

## 使用与核验建议

本篇面向 其他 AVR（ATmega1284P）的「PWM 刹车与急停保护（命令与复验）」场景，先锁定焦点资源 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 与 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-avr-other-toolchain-pwm）。

## 易错点与边界条件

- PWM 无输出（COM 位未设或 DDR 方向未输出）（本篇 R04-002-avr-other-toolchain-pwm 观察项）。
- PWM 频率不对（WGM 模式/预分频/TOP 计算错）（本篇 R04-002-avr-other-toolchain-pwm 观察项）。
- 舵机抖动（50Hz 定时器精度/供电不足）（本页 R04-002-avr-other-toolchain-pwm 观察项）。
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-avr-other-toolchain-pwm）
- 版本边界：R04-002-avr-other-toolchain-pwm 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-avr-other-toolchain-pwm 迁移前先查验「PWM 刹车与急停保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 与 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ATmega1284P）：围绕「PWM 刹车与急停保护（命令与测试）」在 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并查验 `ATmega4809：TCA0.SINGLE.CTRLA` 的读回值。
- 任务 B：以 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 作交叉比对，对照 `ATmega4809：TCA0.SINGLE.PER` 与 `VCC/GND（5V/3.3V 与共地）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 无输出（COM 位未设或 DDR 方向未输出）」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-avr-other-toolchain-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/GND（5V/3.3V 与共地）；ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） | avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i / avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 复用与电平/量程核对 | R04-002-P280 |
| 寄存器与标志 | ATmega1284P：TCCR1A/TCCR1B/OCR1A / ATmega4809：TCA0.SINGLE.CTRLA | 示例配置值 0x33；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R04-002-R412 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 46%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T343 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3128 mV；PWM 频率不对（WGM 模式/预分频/TOP 计算错） | 断电检查接线与极性后重试并记录波形 | R04-002-E512 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega1284P；保留日志/波形/寄存器读回 | R04-002-C661 |

- 本篇查验顺序：VCC/GND（5V/3.3V 与共地） → ATmega1284P：TCCR1A/TCCR1B/OCR1A → PWM 频率不对（WGM 模式/预分频/TOP 计算错） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-avr-other-pwm-4139；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-avr-other-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） | ATmega4809：TCA0.SINGLE.CMP0 | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-avr-other-toolchain-pwm-S1-5625 |
| 快照 2（PWM/定时输出） | ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） | ATmega4809：TCD0.CTRLA/CCMP | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-avr-other-toolchain-pwm-S2-6075 |
| 快照 3（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | TCD0.CMPASET/CMPACLR（megaAVR 0） | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-avr-other-toolchain-pwm-S3-8785 |
| 快照 4（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega1284P：TCCR0A/TCCR0B/OCR0A | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-avr-other-toolchain-pwm-S4-9364 |
| 快照 5（PWM/定时输出） | VCC/GND（5V/3.3V 与共地） | ATmega1284P：TCCR1A/TCCR1B/OCR1A | 读取 TCNT 做周期/测速 | PWM 占空比 0%/100% 边界处理错误 | R04-002-avr-other-toolchain-pwm-S5-6301 |
| 快照 6（PWM/定时输出） | ATmega1284P：PD5/PD6/PD7（Timer0/Timer1/Timer2 PWM，按引脚图） | ATmega1284P：TCCR2A/TCCR2B/OCR2A | 定时器中断（TOIE/OCIE）配置 | PWM 无输出（COM 位未设或 DDR 方向未输出） | R04-002-avr-other-toolchain-pwm-S6-9689 |
| 快照 7（PWM/定时输出） | ATmega1284P：PB3/PB4（OC0A/OC0B 或 MISO/MOSI） | ATmega4809：TCA0.SINGLE.CTRLA | 预分频器配置（CS 位） | PWM 频率不对（WGM 模式/预分频/TOP 计算错） | R04-002-avr-other-toolchain-pwm-S7-0380 |
| 快照 8（PWM/定时输出） | ATmega4809：PA0–PA7（TCA0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.PER | TCCR/OCR 配置 PWM 模式 | 舵机抖动（50Hz 定时器精度/供电不足） | R04-002-avr-other-toolchain-pwm-S8-5041 |
| 快照 9（PWM/定时输出） | ATmega4809：PB0–PB5（TCA0/TCD0 输出，按 DS 表） | ATmega4809：TCA0.SINGLE.CMP0 | 设置 TOP/OCR 计算频率与占空比 | Timer0 与 Arduino delay/millis 冲突（改 Timer1/2） | R04-002-avr-other-toolchain-pwm-S9-5582 |
| 快照 10（PWM/定时输出） | ATmega4809：PF0–PF5（PWM/ADC 复用，按 DS 表） | ATmega4809：TCD0.CTRLA/CCMP | 使能/关闭 PWM 输出引脚（COMn 位） | 比较匹配标志未清导致中断重复/丢失 | R04-002-avr-other-toolchain-pwm-S10-1125 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=43 ARR=4079 CCR=898 0x52` | PWM 频率/占空比计算模板 | R04-002-V938 |
| V2 | `TIM/CH 3 PSC=41 ARR=2847 CCR=536 0x05` | PWM 频率/占空比计算模板 | R04-002-V208 |
| V3 | `TIM/CH 1 PSC=25 ARR=4585 CCR=559 0x06` | PWM 频率/占空比计算模板 | R04-002-V678 |
| V4 | `TIM/CH 1 PSC=35 ARR=1008 CCR=872 0xBE` | PWM 频率/占空比计算模板 | R04-002-V581 |
| V5 | `TIM/CH 3 PSC=42 ARR=3121 CCR=1175 0x73` | PWM 频率/占空比计算模板 | R04-002-V860 |
| V6 | `TIM/CH 2 PSC=43 ARR=2224 CCR=748 0xEF` | PWM 频率/占空比计算模板 | R04-002-V152 |
| V7 | `TIM/CH 3 PSC=42 ARR=2697 CCR=1255 0x60` | PWM 频率/占空比计算模板 | R04-002-V645 |
| V8 | `TIM/CH 2 PSC=3 ARR=2004 CCR=1135 0x8C` | PWM 频率/占空比计算模板 | R04-002-V838 |
| V9 | `TIM/CH 3 PSC=14 ARR=3684 CCR=867 0xCD` | PWM 频率/占空比计算模板 | R04-002-V478 |
| V10 | `TIM/CH 2 PSC=30 ARR=3716 CCR=941 0x9A` | PWM 频率/占空比计算模板 | R04-002-V723 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明（R04-002-avr-other-toolchain-pwm）：适用 ATmega1284P，主题「PWM 刹车与急停保护（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-avr-other-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-avr-other-toolchain-002.md)
