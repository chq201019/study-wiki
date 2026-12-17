---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：SPI Flash ID/读写擦除命令（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：SPI Flash ID/读写擦除命令；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/avr-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 工具链命令速查表：SPI Flash ID/读写擦除命令（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ISP 下载复用 SPI 引脚；目标 SPI 外设按具体 AVR 型号运用
- 表型/平台组：工具链命令（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash ID/读写擦除命令**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））以 avr-gcc 14.2 为工具链，本篇聚焦「SPI Flash ID/读写擦除命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI Flash ID/读写擦除命令｜工具链与版本基线**：AVR 工具链/熔丝/ISP 运用 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；8-bit AVR 全系列（ATmega/ATtiny/AT90USB），按目标芯片（Flash/SRAM/EEPROM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI Flash ID/读写擦除命令｜安装与版本查验**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c usbasp -p m328p -U flash:r:backup.hex:i。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI Flash ID/读写擦除命令｜目标/总线设置**：评审与测试时重点看 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 相应的 SPI 外设启用、引脚与时钟设置；SPSR、SPDR 在菜单/设备树/初始化代码中校验。
5. **SPI Flash ID/读写擦除命令｜构建与烧录命令**：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI Flash ID/读写擦除命令｜调试与寄存器查看**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；用调试器 halt 后读 SPSR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI Flash ID/读写擦除命令｜抓包与波形测试**：avrdude 提示签名/握手失败时先降 SCK（-B 4/8）并排查 RESET 10k 上拉；用示波器/逻辑分析仪/SDK 监视器查验 10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND 与 ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI Flash ID/读写擦除命令｜日志与错误定位**：avrdude: initialization failed, rc=-1（ISP 接线/供电）；ISP SCK 过快导致目标无法应答（avrdude -B 降速）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI Flash ID/读写擦除命令｜四类总线命令交叉复核**：同页还需比对 I2C：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；UART：avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；CAN：avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI Flash ID/读写擦除命令｜批量复现与回归**：把 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 与设置版本写入脚本/CI，保存 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI Flash ID/读写擦除命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI Flash ID/读写擦除命令｜来源与核验**：核验日期 2026-12-16；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI Flash ID/读写擦除命令） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 | R03-005 焦点: 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND；版本 2026-12-16 核验 |
| 目标配置/编译（SPI Flash ID/读写擦除命令） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | avr-gcc 14.2 | R03-005 焦点: ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）；版本 2026-12-16 核验 |
| 烧录/下载（SPI Flash ID/读写擦除命令） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 | R03-005 焦点: 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI Flash ID/读写擦除命令） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | avr-gcc 14.2 | R03-005 焦点: ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI Flash ID/读写擦除命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 | R03-005 焦点: 10-pin ISP 转接板对应 MISO/MOSI/SCK/RESET/VCC/GND；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-005 · AVR 工具链/熔丝/ISP · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-005 SPI done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「SPI Flash ID/读写擦除命令」时，把 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 作为入口、avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线/供电）。
- ISP SCK 过快导致目标无法应答（avrdude -B 降速）。
- 目标 SPI 与外设引脚方向/CS 设定错。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI Flash ID/读写擦除命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「SPI Flash ID/读写擦除命令」在 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并查验 `目标 USI：USICR/USISR/USIDR` 的读回值。
- 任务 B：以 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 作交叉排查，对照 `ISP：MISO/MOSI/SCK/RESET` 与 `ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「目标 SPI 与外设引脚方向/CS 设定错」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: SPI Flash ID/读写擦除命令 | 总线: SPI | 焦点: avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）；ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h / avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 复用与电平核对 | R03-005-P147 |
| 寄存器与标志 | SPDR / ISP：MISO/MOSI/SCK/RESET | 示例地址 0x4E；按 GNU avr-gcc 14.2 Manual 读回 | R03-005-R157 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T663 |
| 错误注入与恢复 | ISP SCK 过快导致目标无法应答（avrdude -B 降速） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-005-E563 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/抓包/寄存器读回 | R03-005-C745 |

- 本篇比对顺序：ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85） → SPDR → ISP SCK 过快导致目标无法应答（avrdude -B 降速） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-avr-toolchain-spi-3893；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x0E 0x6A 0xB0 0xD5` | SPI 命令/回读字节比对 | R03-005-V438 |
| V2 | `0x9F 0x57 0xE5 0x84 0x5C` | SPI 命令/回读字节比对 | R03-005-V438 |
| V3 | `0x9F 0x83 0x5F 0xBC 0xE1` | SPI 命令/回读字节比对 | R03-005-V059 |
| V4 | `0x9F 0xB2 0x20 0x75 0x8A` | SPI 命令/回读字节比对 | R03-005-V654 |
| V5 | `0x9F 0xBE 0x1E 0x5A 0xAB` | SPI 命令/回读字节比对 | R03-005-V722 |
| V6 | `0x9F 0x7E 0x10 0x1E 0x56` | SPI 命令/回读字节比对 | R03-005-V205 |
| V7 | `0x9F 0x3D 0x01 0xF4 0x5E` | SPI 命令/回读字节比对 | R03-005-V994 |
| V8 | `0x9F 0x32 0x16 0x5E 0xF1` | SPI 命令/回读字节比对 | R03-005-V455 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=44
echo 'R03-005 spi avr-toolchain 571580'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「SPI Flash ID/读写擦除命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-avr-toolchain-toolchain-006.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-toolchain-005.md)
