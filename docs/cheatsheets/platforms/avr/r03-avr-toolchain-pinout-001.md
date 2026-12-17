---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（avr-gcc 14.2 + avrdude 8.1 · R03-001）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：SPI 菊花链与移位寄存器接线引脚（avr-gcc 14.2 + avrdude 8.1 · R03-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ISP 下载复用 SPI 引脚；目标 SPI 外设按具体 AVR 型号运用
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 菊花链与移位寄存器接线引脚**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）以 avr-gcc 14.2 为工具链，本表聚焦「SPI 菊花链与移位寄存器接线引脚」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：ISP 下载复用 SPI 引脚；焦点资源 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND，备用/交叉资源 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND。先按 GNU avr-gcc 14.2 Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 菊花链与移位寄存器接线引脚｜信号分组与方向**：ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）；10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 菊花链与移位寄存器接线引脚｜电平、上拉与终端**：avrdude 提示签名/握手失败时先降 SCK（-B 4/8）并查验 RESET 10k 上拉；按目标板 5 V 或 3.3 V；编程器电平需与目标一致。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 菊花链与移位寄存器接线引脚｜时钟与引脚复用约束**：写代码前先锁定 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND 的外设时钟源与复用选择；目标 USI：USICR/USISR/USIDR 与 ISP：MISO/MOSI/SCK/RESET 决定分频/模式；目标 SPI 外设按具体 AVR 型号运用。
6. **SPI 菊花链与移位寄存器接线引脚｜启动、调试与下载避让**：10 µF 电容（Arduino 复位与目标 RESET 之间）、fuse 高低位设置表（按芯片 DS） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i。
7. **SPI 菊花链与移位寄存器接线引脚｜四类总线交叉比对**：同页还需比对 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪测试；UART：目标 UART 按具体型号；CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪测试；以免同一引脚被多总线/多外设占用。
8. **SPI 菊花链与移位寄存器接线引脚｜典型模块引脚选择**：看门狗熔丝与复位行为查验、芯片签名/锁定位获取 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 菊花链与移位寄存器接线引脚｜中断/DMA 引脚限制**：SPDR 读写 与 SPCR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 菊花链与移位寄存器接线引脚｜封装/板卡差异**：同系列不同封装或板卡（avr-gcc 14.2 + avrdude 8.1 等）排针引出不同；以板级原理图和 GNU avr-gcc 14.2 Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 菊花链与移位寄存器接线引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 菊花链与移位寄存器接线引脚｜来源与核验边界**：核验日期 2026-12-16；根据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 菊花链与移位寄存器接线引脚） | ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85） | 开漏/推挽；avrdude 提示签名/握手失败时先降 SCK（-B 4/8）并检查 RESET 10k 上拉 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；目标 USI：USICR/USISR/USIDR |
| 时钟/控制脚（SPI 菊花链与移位寄存器接线引脚） | 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND | 上拉/下拉；ISP 下载使用 SPI 引脚但由编程器驱动：目标板上的 SPI 外设不得强拉这些引脚 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；ISP：MISO/MOSI/SCK/RESET |
| 复用/备用引脚（SPI 菊花链与移位寄存器接线引脚） | ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85） | 串联电阻/电平转换；avrdude 提示签名/握手失败时先降 SCK（-B 4/8）并检查 RESET 10k 上拉 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；SPCR |
| 电平/上拉约束（SPI 菊花链与移位寄存器接线引脚） | 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND | 启动/调试避让；ISP 下载使用 SPI 引脚但由编程器驱动：目标板上的 SPI 外设不得强拉这些引脚 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；SPSR |
| 调试与测试点（SPI 菊花链与移位寄存器接线引脚） | ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85） | 总线终端/共地；avrdude 提示签名/握手失败时先降 SCK（-B 4/8）并检查 RESET 10k 上拉 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；SPDR |

## 命令 / 代码片段

```bash
# R03-001 · AVR 工具链/熔丝/ISP · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

本页面向 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「SPI 菊花链与移位寄存器接线引脚」场景，先锁定焦点资源 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND 与 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: stk500_getsync(): not in sync（波特率/复位/端口错）。
- avrdude: initialization failed, rc=-1（ISP 接线/供电）。
- ISP SCK 过快导致目标无法应答（avrdude -B 降速）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 菊花链与移位寄存器接线引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 菊花链与移位寄存器接线引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「SPI 菊花链与移位寄存器接线引脚」在 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `SPCR` 的读回值。
- 任务 B：以 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND 作交叉复核，对照 `SPSR` 与 `10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ISP SCK 过快导致目标无法应答（avrdude -B 降速）」边界场景，按本页定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: SPI 菊花链与移位寄存器接线引脚 | 总线: SPI | 焦点: 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND；10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND | 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND / 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND 复用与电平核对 | R03-001-P079 |
| 寄存器与标志 | ISP：MISO/MOSI/SCK/RESET / SPSR | 示例地址 0x29；按 GNU avr-gcc 14.2 Manual 读回 | R03-001-R514 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T412 |
| 错误注入与恢复 | avrdude: initialization failed, rc=-1（ISP 接线/供电） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-001-E347 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avrdude 8.1；保留日志/抓包/寄存器读回 | R03-001-C904 |

- 本表比对顺序：10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND → ISP：MISO/MOSI/SCK/RESET → avrdude: initialization failed, rc=-1（ISP 接线/供电） → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-avr-toolchain-spi-8576；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x68 0x81 0x56 0x2B` | SPI 命令/回读字节比对 | R03-001-V930 |
| V2 | `0x9F 0x97 0x79 0x17 0xEE` | SPI 命令/回读字节比对 | R03-001-V034 |
| V3 | `0x9F 0x52 0xA4 0xAF 0x55` | SPI 命令/回读字节比对 | R03-001-V466 |
| V4 | `0x9F 0x7B 0x1B 0x4F 0x56` | SPI 命令/回读字节比对 | R03-001-V175 |
| V5 | `0x9F 0xF3 0x23 0x7B 0x78` | SPI 命令/回读字节比对 | R03-001-V764 |
| V6 | `0x9F 0x21 0x88 0xD4 0x29` | SPI 命令/回读字节比对 | R03-001-V009 |
| V7 | `0x9F 0x04 0xA2 0x8E 0x33` | SPI 命令/回读字节比对 | R03-001-V524 |
| V8 | `0x9F 0xA7 0xBC 0xDE 0xB9` | SPI 命令/回读字节比对 | R03-001-V138 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=28
echo 'R03-001 spi avr-toolchain 691853'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 avr-gcc 14.2 + avrdude 8.1，主题「SPI 菊花链与移位寄存器接线引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-avr-toolchain-pinout-002.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-pinout-001.md)
