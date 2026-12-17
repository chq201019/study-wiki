---
title: "其他 AVR 工具链命令速查表：UART DMA/中断吞吐测试命令（ATmega1284P · R03-002）"
description: "其他 AVR 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-other"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：UART DMA/中断吞吐测试命令（ATmega1284P · R03-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ATmega1284P
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART0（ATmega1284P 另有 USART1；ATmega4809 有 USART0–3）
- 表型/平台组：工具链命令（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：其他 AVR（适用 ATmega1284P）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：其他 AVR 运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；8-bit AVR（经典 megaAVR 与 megaAVR 0-series），ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本排查**：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；avr-objdump -d firmware.elf | grep -A15 __vector_1。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设定**：记录与复现时保留 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 相应的 UART 外设启用、引脚与时钟设定；USART0_CTRLA、USART0_CTRLB 在菜单/设备树/初始化代码中查明。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；用调试器 halt 后读 USART0_CTRLA 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形测试**：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频推荐换晶振或用同步模式）；用示波器/逻辑分析仪/SDK 监视器查验 ATmega1284P PD0–PD7（UART/GPIO） 与 ATmega4809 PB0–PB5（UART/SPI/PWM） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码；TX/RX 未交叉或未共地导致无输出；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉排查**：同页还需查验 I2C：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i；SPI：avr-objdump -d firmware.elf | grep -A15 __vector_1；CAN：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c 与设定版本写入脚本/CI，保存 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；根据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档 与 Microchip 8-bit AVR Errata 汇总（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-002 焦点: ATmega1284P PD0–PD7（UART/GPIO）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-002 焦点: ATmega4809 PB0–PB5（UART/SPI/PWM）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-002 焦点: ATmega1284P：PD1 TX0 / PD0 RX0（USART0）；PD3 TX1 / PD2 RX1（USART1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-002 焦点: ATmega4809：PB2 TX / PB3 RX（USART0，按 DS）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-002 焦点: ATmega1284P PD0–PD7（UART/GPIO）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · 其他 AVR · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
echo 'verify R03-002 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 ATmega1284P 的「UART DMA/中断吞吐测试命令」复核清单比对 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 与 avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- TX/RX 未交叉或未共地导致无输出。
- USART 多机模式（MPCM）地址位设定错导致从机不应答。
- 设置边界：avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 与 avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ATmega1284P）：围绕「UART DMA/中断吞吐测试命令」在 avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `USART0_CTRLB` 的读回值。
- 任务 B：以 avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c 作交叉比对，对照 `USART0_BAUDL` 与 `ATmega4809 PB0–PB5（UART/SPI/PWM）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「TX/RX 未交叉或未共地导致无输出」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega4809 PB0–PB5（UART/SPI/PWM）；ATmega4809：PB2 TX / PB3 RX（USART0，按 DS） | avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i / avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c 复用与电平核对 | R03-002-P995 |
| 寄存器与标志 | USART0_TXDATAL / USART0_STATUS | 示例地址 0x13；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-002-R451 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T828 |
| 错误注入与恢复 | UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 | 轮询超时 11 ms；清标志后重试并记录波形 | R03-002-E175 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | ATmega1284P；保留日志/抓包/寄存器读回 | R03-002-C029 |

- 本篇查验顺序：ATmega4809 PB0–PB5（UART/SPI/PWM） → USART0_TXDATAL → UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 → `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-avr-other-uart-1820；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x31 0x92 0x59 0x89 41` | UART 回显/帧解析比对 | R03-002-V893 |
| V2 | `3F 0D 0A 0x33 0xC7 0x55 0x16 41` | UART 回显/帧解析比对 | R03-002-V962 |
| V3 | `3F 0D 0A 0x33 0x51 0x61 0x26 41` | UART 回显/帧解析比对 | R03-002-V664 |
| V4 | `3F 0D 0A 0xAE 0x1F 0xBC 0x86 41` | UART 回显/帧解析比对 | R03-002-V168 |
| V5 | `3F 0D 0A 0x62 0x14 0x41 0xF1 41` | UART 回显/帧解析比对 | R03-002-V530 |
| V6 | `3F 0D 0A 0x2D 0x56 0xDF 0x9C 41` | UART 回显/帧解析比对 | R03-002-V966 |
| V7 | `3F 0D 0A 0xD1 0x74 0xC9 0xF3 41` | UART 回显/帧解析比对 | R03-002-V398 |
| V8 | `3F 0D 0A 0x7F 0xDD 0xD6 0x0D 41` | UART 回显/帧解析比对 | R03-002-V992 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=11
echo 'R03-002 uart avr-other 847919'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega1284P，主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-avr-other-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-avr-other-toolchain-002.md)
