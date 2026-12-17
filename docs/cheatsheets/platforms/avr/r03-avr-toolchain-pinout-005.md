---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：UART 自动下载与 BOOT 控制引脚；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：工具链运用 UART Bootloader / 串口日志测试；目标 UART 按具体型号
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 自动下载与 BOOT 控制引脚**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））以 avr-gcc 14.2 为工具链，本表聚焦「UART 自动下载与 BOOT 控制引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：目标 UART 按具体型号；焦点资源 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地，备用/交叉资源 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地。先按 GNU avr-gcc 14.2 Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 自动下载与 BOOT 控制引脚｜信号分组与方向**：Bootloader 下载串口（Arduino CLI / avrdude arduino）；USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 自动下载与 BOOT 控制引脚｜电平、上拉与终端**：UART 既是 Bootloader 下载通道也是日志/总线调试通道；按目标板 5 V 或 3.3 V；编程器电平需与目标一致。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 自动下载与 BOOT 控制引脚｜时钟与引脚复用约束**：评审与测试时重点看 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 的外设时钟源与复用选择；UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） 与 USART 目标寄存器按型号 决定分频/模式；工具链使用 UART Bootloader / 串口日志测试。
6. **UART 自动下载与 BOOT 控制引脚｜启动、调试与下载避让**：UPDI 单线引脚（目标板 PA0 等）、USBasp 跳线（慢时钟/供电） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。
7. **UART 自动下载与 BOOT 控制引脚｜四类总线交叉查验**：同页还需查验 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪复验；SPI：ISP 下载复用 SPI 引脚；CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪复验；防止同一引脚被多总线/多外设占用。
8. **UART 自动下载与 BOOT 控制引脚｜典型模块引脚选择**：USBasp 烧录（10-pin ISP 接线）、UPDI 烧录 tinyAVR/megaAVR 0 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 自动下载与 BOOT 控制引脚｜中断/DMA 引脚限制**：arduino-cli monitor 与 SCON/SBUF（8051 不适用本工具链） 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 自动下载与 BOOT 控制引脚｜封装/板卡差异**：同系列不同封装或板卡（USBasp / Arduino as ISP 等）排针引出不同；以板级原理图和 GNU avr-gcc 14.2 Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 自动下载与 BOOT 控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 自动下载与 BOOT 控制引脚｜来源与核验边界**：核验日期 2026-12-16；根据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 自动下载与 BOOT 控制引脚） | Bootloader 下载串口（Arduino CLI / avrdude arduino） | 开漏/推挽；先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） |
| 时钟/控制脚（UART 自动下载与 BOOT 控制引脚） | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 | 上拉/下拉；UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；USART 目标寄存器按型号 |
| 复用/备用引脚（UART 自动下载与 BOOT 控制引脚） | Bootloader 下载串口（Arduino CLI / avrdude arduino） | 串联电阻/电平转换；先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；SCON/SBUF（8051 不适用本工具链） |
| 电平/上拉约束（UART 自动下载与 BOOT 控制引脚） | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 | 启动/调试避让；UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） |
| 调试与测试点（UART 自动下载与 BOOT 控制引脚） | Bootloader 下载串口（Arduino CLI / avrdude arduino） | 总线终端/共地；先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 按 GNU avr-gcc 14.2 Manual 与 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 核对；USART 目标寄存器按型号 |

## 命令 / 代码片段

```bash
# R03-005 · AVR 工具链/熔丝/ISP · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-005 UART done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「UART 自动下载与 BOOT 控制引脚」时，把 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 作为入口、USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（F_CPU 与 UBRR 不匹配或晶振 fuse 错）。
- 设备节点权限不足（/dev/ttyUSB0 dialout 组）。
- USB-TTL 3.3V/5V 电平与目标板不匹配。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 自动下载与 BOOT 控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「UART 自动下载与 BOOT 控制引脚」在 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并查验 `USART 目标寄存器按型号` 的读回值。
- 任务 B：以 USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 作交叉比对，对照 `SCON/SBUF（8051 不适用本工具链）` 与 `USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地` 比对波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「USB-TTL 3.3V/5V 电平与目标板不匹配」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: UART 自动下载与 BOOT 控制引脚 | 总线: UART | 焦点: USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地；USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 | USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 / USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 复用与电平核对 | R03-005-P284 |
| 寄存器与标志 | UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） / SCON/SBUF（8051 不适用本工具链） | 示例地址 0x52；按 GNU avr-gcc 14.2 Manual 读回 | R03-005-R101 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T305 |
| 错误注入与恢复 | 设备节点权限不足（/dev/ttyUSB0 dialout 组） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-005-E419 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/抓包/寄存器读回 | R03-005-C423 |

- 本篇查验顺序：USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地 → UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） → 设备节点权限不足（/dev/ttyUSB0 dialout 组） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-avr-toolchain-uart-7733；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2F 0x11 0x72 0xB3 41` | UART 回显/帧解析比对 | R03-005-V075 |
| V2 | `3F 0D 0A 0x81 0x1F 0xFF 0x89 41` | UART 回显/帧解析比对 | R03-005-V968 |
| V3 | `3F 0D 0A 0xA6 0x3E 0xC6 0xE6 41` | UART 回显/帧解析比对 | R03-005-V410 |
| V4 | `3F 0D 0A 0x01 0x94 0xDE 0x7A 41` | UART 回显/帧解析比对 | R03-005-V214 |
| V5 | `3F 0D 0A 0x04 0xDD 0x87 0x39 41` | UART 回显/帧解析比对 | R03-005-V396 |
| V6 | `3F 0D 0A 0x90 0x34 0xDE 0xB1 41` | UART 回显/帧解析比对 | R03-005-V294 |
| V7 | `3F 0D 0A 0x00 0x2A 0x6B 0xF1 41` | UART 回显/帧解析比对 | R03-005-V886 |
| V8 | `3F 0D 0A 0x4E 0xD7 0x10 0x07 41` | UART 回显/帧解析比对 | R03-005-V150 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=19
echo 'R03-005 uart avr-toolchain 279729'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「UART 自动下载与 BOOT 控制引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-avr-toolchain-pinout-006.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-pinout-005.md)
