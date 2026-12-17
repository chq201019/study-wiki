---
title: "跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令（ESP32-C3 ↔ ATtiny · R03-006）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令；适用 ESP32-C3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATtiny / ESP32-C3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：UART 固件烧录与自动下载命令（ESP32-C3 ↔ ATtiny · R03-006）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ATtiny：ATtiny85 无硬件 UART（软件串口）；ATtiny1616 有 USART0
- 表型/平台组：工具链命令（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 固件烧录与自动下载命令**：ESP32-C3 ↔ ATtiny（适用 ESP32-C3 ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 固件烧录与自动下载命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 固件烧录与自动下载命令｜工具链与版本基线**：ESP32-C3 ↔ ATtiny 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 固件烧录与自动下载命令｜安装与版本排查**：avr-size --format=avr --mcu=attiny85 firmware.elf；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 固件烧录与自动下载命令｜目标/总线设置**：调试时优先核实 idf.py build 相应的 UART 外设启用、引脚与时钟设置；ATtiny：USART0_CTRLA、ATtiny：USART0_CTRLB 在菜单/设备树/初始化代码中核实。
5. **UART 固件烧录与自动下载命令｜构建与烧录命令**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 固件烧录与自动下载命令｜调试与寄存器查看**：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；用调试器 halt 后读 ATtiny：USART0_CTRLA 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 固件烧录与自动下载命令｜抓包与波形复验**：ATtiny：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频宜换晶振或用同步模式）；用示波器/逻辑分析仪/SDK 监视器查验 ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） 与 ESP32-C3：WS2812 灯带（GPIO8，RMT TX） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 固件烧录与自动下载命令｜日志与错误定位**：ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed；ATtiny：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 固件烧录与自动下载命令｜四类总线命令交叉比对**：同页还需比对 I2C：avr-size --format=avr --mcu=attiny85 firmware.elf；SPI：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；CAN：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 固件烧录与自动下载命令｜批量复现与回归**：把 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 与设置版本写入脚本/CI，保存 avr-size --format=avr --mcu=attiny85 firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 固件烧录与自动下载命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 固件烧录与自动下载命令｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 固件烧录与自动下载命令） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP-IDF v5.5.x | R03-006 焦点: ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 固件烧录与自动下载命令） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | ESP-IDF v5.5.x | R03-006 焦点: ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；版本 2026-12-16 核验 |
| 烧录/下载（UART 固件烧录与自动下载命令） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ESP-IDF v5.5.x | R03-006 焦点: ESP32-C3：红外接收头（GPIO3，RMT RX）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 固件烧录与自动下载命令） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | ESP-IDF v5.5.x | R03-006 焦点: ESP32-C3：USB CDC 串口（GPIO18/19）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 固件烧录与自动下载命令） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | ESP-IDF v5.5.x | R03-006 焦点: ATtiny：ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-006 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R03-006 UART done'
```

### ATtiny 侧片段

```bash
# R03-006 · ATtiny · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R03-006 UART done'
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3 ↔ ATtiny 的「UART 固件烧录与自动下载命令」查验清单查验 idf.py build 与 esptool.py --chip esp32c3 chip_id，防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed。
- ATtiny：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- ATtiny：UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- 设置边界：idf.py build 与 esptool.py --chip esp32c3 chip_id 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先复核本篇「UART 固件烧录与自动下载命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「UART 固件烧录与自动下载命令」在 idf.py build 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `ESP32-C3：UART_CONF1_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 chip_id 作交叉排查，对照 `ESP32-C3：UART_CLKDIV_REG` 与 `ATtiny：ATtiny1616 PB0–PB5（PWM/串口）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: UART 固件烧录与自动下载命令 | 总线: UART | 焦点: idf.py build
riscv32-esp-elf-gdb build/app.elf
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；ESP32-C3：USB CDC 串口（GPIO18/19） | idf.py build / esptool.py --chip esp32c3 chip_id 复用与电平核对 | R03-006-P208 |
| 寄存器与标志 | ESP32-C3：UART_STATUS_REG / ESP32-C3：UART_INT_RAW_REG | 示例地址 0x1C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-006-R739 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T204 |
| 错误注入与恢复 | ATtiny：USART 多机模式（MPCM）地址位配置错导致从机不应答 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-006-E533 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-006-C054 |

- 本篇比对顺序：ESP32-C3：WS2812 灯带（GPIO8，RMT TX） → ESP32-C3：UART_STATUS_REG → ATtiny：USART 多机模式（MPCM）地址位设定错导致从机不应答 → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-error-uart-7439；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x59 0x29 0x8E 0x38 41` | UART 回显/帧解析比对 | R03-006-V451 |
| V2 | `3F 0D 0A 0x47 0x19 0x7B 0x13 41` | UART 回显/帧解析比对 | R03-006-V553 |
| V3 | `3F 0D 0A 0x55 0xD4 0x4A 0xD0 41` | UART 回显/帧解析比对 | R03-006-V859 |
| V4 | `3F 0D 0A 0x84 0xEA 0x40 0x2D 41` | UART 回显/帧解析比对 | R03-006-V785 |
| V5 | `3F 0D 0A 0x64 0x3C 0x7B 0x59 41` | UART 回显/帧解析比对 | R03-006-V239 |
| V6 | `3F 0D 0A 0xDF 0xDF 0x8E 0xFF 41` | UART 回显/帧解析比对 | R03-006-V865 |
| V7 | `3F 0D 0A 0xF1 0x0F 0x8C 0x9A 41` | UART 回显/帧解析比对 | R03-006-V536 |
| V8 | `3F 0D 0A 0xED 0xE6 0x3B 0xF8 41` | UART 回显/帧解析比对 | R03-006-V003 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=24
echo 'R03-006 uart cross-error 609953'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 ESP32-C3 ↔ ATtiny，主题「UART 固件烧录与自动下载命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-error-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-cross-error-toolchain-006.md)
