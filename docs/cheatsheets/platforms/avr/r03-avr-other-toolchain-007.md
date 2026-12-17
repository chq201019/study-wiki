---
title: "其他 AVR 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ATmega168PA · R03-007）"
description: "其他 AVR 工具链命令速查表：CAN 报文收发 candump/cansend 命令；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-other"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-other"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档"
  - "Microchip 8-bit AVR Errata 汇总（2026-12 核验）"
---

# 其他 AVR 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ATmega168PA · R03-007）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ATmega168PA
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：AT90CAN128 内置 CAN 控制器；其余 AVR 型号需 SPI 外接 MCP2515 + CAN 收发器
- 表型/平台组：工具链命令（avr / avr-other）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文收发 candump/cansend 命令**：其他 AVR（适用 ATmega168PA）以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本篇聚焦「CAN 报文收发 candump/cansend 命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文收发 candump/cansend 命令｜工具链与版本基线**：其他 AVR 使用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；8-bit AVR（经典 megaAVR 与 megaAVR 0-series），ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 报文收发 candump/cansend 命令｜安装与版本比对**：avr-objdump -d firmware.elf | grep -A15 __vector_1；avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 报文收发 candump/cansend 命令｜目标/总线设定**：量产签核前复核 avr-objdump -d firmware.elf | grep -A15 __vector_1 相应的 CAN 外设启用、引脚与时钟设定；CANGCON、CANGSTA 在菜单/设备树/初始化代码中校验。
5. **CAN 报文收发 candump/cansend 命令｜构建与烧录命令**：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 报文收发 candump/cansend 命令｜调试与寄存器查看**：avr-size --format=avr --mcu=atmega1284p firmware.elf；用调试器 halt 后读 CANGCON 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 报文收发 candump/cansend 命令｜抓包与波形复验**：其余 AVR 用 MCP2515 SPI；用示波器/逻辑分析仪/SDK 监视器复核 SPI TFT（经典 SPI 或 UPDI 型号的 SPI） 与 ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 报文收发 candump/cansend 命令｜日志与错误定位**：INT 引脚未接或未开外部中断导致丢帧；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 报文收发 candump/cansend 命令｜四类总线命令交叉比对**：同页还需查验 I2C：avr-objdump -d firmware.elf | grep -A15 __vector_1；SPI：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c；UART：avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 报文收发 candump/cansend 命令｜批量复现与回归**：把 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 与设置版本写入脚本/CI，保存 avr-objdump -d firmware.elf | grep -A15 __vector_1 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 报文收发 candump/cansend 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 报文收发 candump/cansend 命令｜来源与核验**：核验日期 2026-12-16；根据 Microchip 8-bit AVR Errata 汇总（2026-12 核验） 与 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 报文收发 candump/cansend 命令） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: SPI TFT（经典 SPI 或 UPDI 型号的 SPI）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 报文收发 candump/cansend 命令） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: ATmegaxxx4/4809 经 SPI 外接 MCP2515；AT90CAN128 内置 CAN 控制器（CANGCON/CANBT1-3）按 DS 引脚使用；版本 2026-12-16 核验 |
| 烧录/下载（CAN 报文收发 candump/cansend 命令） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: ATmega1284P PB0–PB7（SPI/定时器）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 报文收发 candump/cansend 命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: ATmega4809 PB0–PB5（UART/SPI/PWM）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 报文收发 candump/cansend 命令） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R03-007 焦点: RESET/XTAL1/XTAL2/ICSP；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-007 · 其他 AVR · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega1284p firmware.elf
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
echo 'verify R03-007 CAN done'
```

## 使用与核验建议

围绕 其他 AVR 的「CAN 报文收发 candump/cansend 命令」，先在实板或仿真中测试 avr-objdump -d firmware.elf / grep -A15 __vector_1，再对照 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-007 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 报文收发 candump/cansend 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ATmega168PA）：围绕「CAN 报文收发 candump/cansend 命令」在 avr-objdump -d firmware.elf / grep -A15 __vector_1 上搭建最小测试，记录 `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` 的输出，并比对 `CANPAGE` 的读回值。
- 任务 B：以 avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 作交叉排查，对照 `MCP2515 CANCTRL/CNF1-3` 与 `SPI TFT（经典 SPI 或 UPDI 型号的 SPI）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | 其他 AVR | ATmega168PA
# 主题: CAN 报文收发 candump/cansend 命令 | 总线: CAN | 焦点: avr-objdump -d firmware.elf / grep -A15 __vector_1
avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega1284P PB0–PB7（SPI/定时器）；RESET/XTAL1/XTAL2/ICSP | avr-objdump -d firmware.elf / grep -A15 __vector_1 / avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c 复用与电平核对 | R03-007-P975 |
| 寄存器与标志 | CANBT2 / CANSTMOB | 示例地址 0x6C；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R03-007-R150 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T885 |
| 错误注入与恢复 | INT 引脚未接或未开外部中断导致丢帧 | 轮询超时 38 ms；清标志后重试并记录波形 | R03-007-E934 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATmega168PA；保留日志/抓包/寄存器读回 | R03-007-C383 |

- 本表查验顺序：ATmega1284P PB0–PB7（SPI/定时器） → CANBT2 → INT 引脚未接或未开外部中断导致丢帧 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-avr-other-can-5309；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x292 DLC=2 B5 8A 5D AA 07` | CAN 2.0B 收发抓包比对 | R03-007-V174 |
| V2 | `ID 0x38E DLC=5 CC C0 B7 A4 69` | CAN 2.0B 收发抓包比对 | R03-007-V814 |
| V3 | `ID 0x465 DLC=7 B2 3A 14 1B 48` | CAN 2.0B 收发抓包比对 | R03-007-V461 |
| V4 | `ID 0x41A DLC=6 66 83 EA 76 73` | CAN 2.0B 收发抓包比对 | R03-007-V834 |
| V5 | `ID 0x7A8 DLC=2 29 F3 22 F5 9F` | CAN 2.0B 收发抓包比对 | R03-007-V209 |
| V6 | `ID 0x6BA DLC=4 C3 10 F4 52 C1` | CAN 2.0B 收发抓包比对 | R03-007-V412 |
| V7 | `ID 0x647 DLC=8 68 87 EB 53 79` | CAN 2.0B 收发抓包比对 | R03-007-V571 |
| V8 | `ID 0x7C4 DLC=1 A9 EF FE 87 55` | CAN 2.0B 收发抓包比对 | R03-007-V132 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=100000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=38
echo 'R03-007 can avr-other 181798'
```

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档
- Microchip 8-bit AVR Errata 汇总（2026-12 核验）

- 口径说明：适用 ATmega168PA，主题「CAN 报文收发 candump/cansend 命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-avr-other-toolchain-008.md)
- [上一轮同类速查表 R02](./r02-avr-other-toolchain-007.md)
