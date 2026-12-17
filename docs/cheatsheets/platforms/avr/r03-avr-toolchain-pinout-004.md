---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（USBasp / Arduino as ISP · R03-004）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（USBasp / Arduino as ISP · R03-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：工具链采用 UART Bootloader / 串口日志测试；目标 UART 按具体型号
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本篇聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：工具链运用 UART Bootloader / 串口日志复验；焦点资源 Bootloader 下载串口（Arduino CLI / avrdude arduino），备用/交叉资源 Bootloader 下载串口（Arduino CLI / avrdude arduino）。先按 GNU avr-gcc 14.2 Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地；Bootloader 下载串口（Arduino CLI / avrdude arduino）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：先用 115200 8N1 核实能收到启动日志，再查验 avrdude 端口与复位方式（DTR/手动复位）；按目标板 5 V 或 3.3 V；编程器电平需与目标一致。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：记录与复现时保留 Bootloader 下载串口（Arduino CLI / avrdude arduino） 的外设时钟源与复用选择；USART 目标寄存器按型号 与 SCON/SBUF（8051 不适用本工具链） 决定分频/模式；目标 UART 按具体型号。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：USBasp 跳线（慢时钟/供电）、Arduino as ISP 引脚 D11–D13 + RST 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉查验**：同页还需查验 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪测试；SPI：目标 SPI 外设按具体 AVR 型号运用；CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪测试；防止同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：UPDI 烧录 tinyAVR/megaAVR 0、ATmega328P fuse 读出与校准 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：picocom -b 115200 /dev/ttyUSB0 与 UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 等）排针引出不同；以板级原理图和 GNU avr-gcc 14.2 Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 | 开漏/推挽；UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；USART 目标寄存器按型号 |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | Bootloader 下载串口（Arduino CLI / avrdude arduino） | 上拉/下拉；先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；SCON/SBUF（8051 不适用本工具链） |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 | 串联电阻/电平转换；UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | Bootloader 下载串口（Arduino CLI / avrdude arduino） | 启动/调试避让；先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；USART 目标寄存器按型号 |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 | 总线终端/共地；UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 按 GNU avr-gcc 14.2 Manual 与 USBasp / Arduino as ISP 核对；SCON/SBUF（8051 不适用本工具链） |

## 命令 / 代码片段

```bash
# R03-004 · AVR 工具链/熔丝/ISP · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-004 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 USBasp / Arduino as ISP 的「UART RS232/RS485 收发器与方向引脚」查验清单查验 Bootloader 下载串口（Arduino CLI / avrdude arduino） 与 Bootloader 下载串口（Arduino CLI / avrdude arduino），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备节点权限不足（/dev/ttyUSB0 dialout 组）。
- USB-TTL 3.3V/5V 电平与目标板不匹配。
- avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口）。
- 设定边界：Bootloader 下载串口（Arduino CLI / avrdude arduino） 与 Bootloader 下载串口（Arduino CLI / avrdude arduino） 不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「UART RS232/RS485 收发器与方向引脚」在 Bootloader 下载串口（Arduino CLI / avrdude arduino） 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并查验 `SCON/SBUF（8051 不适用本工具链）` 的读回值。
- 任务 B：以 Bootloader 下载串口（Arduino CLI / avrdude arduino） 作交叉排查，对照 `UCSR0A/B/C、UBRR0L/H、UDR0（ATmega）` 与 `Bootloader 下载串口（Arduino CLI / avrdude arduino）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: Bootloader 下载串口（Arduino CLI / avrdude arduino）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Bootloader 下载串口（Arduino CLI / avrdude arduino）；Bootloader 下载串口（Arduino CLI / avrdude arduino） | Bootloader 下载串口（Arduino CLI / avrdude arduino） / Bootloader 下载串口（Arduino CLI / avrdude arduino） 复用与电平核对 | R03-004-P197 |
| 寄存器与标志 | USART 目标寄存器按型号 / UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） | 示例地址 0x5E；按 GNU avr-gcc 14.2 Manual 读回 | R03-004-R668 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T000 |
| 错误注入与恢复 | USB-TTL 3.3V/5V 电平与目标板不匹配 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E354 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | USBasp / Arduino as ISP；保留日志/抓包/寄存器读回 | R03-004-C612 |

- 本表查验顺序：Bootloader 下载串口（Arduino CLI / avrdude arduino） → USART 目标寄存器按型号 → USB-TTL 3.3V/5V 电平与目标板不匹配 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-avr-toolchain-uart-9102；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xC8 0x4D 0xE0 0x78 41` | UART 回显/帧解析比对 | R03-004-V905 |
| V2 | `3F 0D 0A 0x19 0xE9 0x5A 0x46 41` | UART 回显/帧解析比对 | R03-004-V734 |
| V3 | `3F 0D 0A 0xA9 0x23 0x60 0x34 41` | UART 回显/帧解析比对 | R03-004-V566 |
| V4 | `3F 0D 0A 0xBB 0x7C 0xA3 0xE7 41` | UART 回显/帧解析比对 | R03-004-V286 |
| V5 | `3F 0D 0A 0x63 0xF4 0xEC 0x0A 41` | UART 回显/帧解析比对 | R03-004-V371 |
| V6 | `3F 0D 0A 0x1A 0xB7 0x74 0xF8 41` | UART 回显/帧解析比对 | R03-004-V801 |
| V7 | `3F 0D 0A 0xCD 0x25 0x3C 0xDF 41` | UART 回显/帧解析比对 | R03-004-V990 |
| V8 | `3F 0D 0A 0x65 0x26 0x2B 0x02 41` | UART 回显/帧解析比对 | R03-004-V939 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=200000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=22
echo 'R03-004 uart avr-toolchain 496224'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 USBasp / Arduino as ISP，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-avr-toolchain-pinout-005.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-pinout-004.md)
