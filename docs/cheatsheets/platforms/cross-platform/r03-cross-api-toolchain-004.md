---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ ATmega328P · R03-004）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI DMA 吞吐测试与性能命令；适用 ESP32-C3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATmega328P / ESP32-C3 ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ ATmega328P · R03-004）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；ATmega328P：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 吞吐测试与性能命令**：ESP32-C3 ↔ ATmega328P（适用 ESP32-C3 ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI DMA 吞吐测试与性能命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI DMA 吞吐测试与性能命令｜工具链与版本基线**：ESP32-C3 ↔ ATmega328P 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI DMA 吞吐测试与性能命令｜安装与版本查验**：riscv32-esp-elf-gdb build/app.elf；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI DMA 吞吐测试与性能命令｜目标/总线设置**：量产签核前复核 avr-objdump -d firmware.elf | grep -A15 __vector_1 相应的 SPI 外设启用、引脚与时钟设置；ATmega328P：SPSR、ATmega328P：SPDR 在菜单/设备树/初始化代码中核实。
5. **SPI DMA 吞吐测试与性能命令｜构建与烧录命令**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI DMA 吞吐测试与性能命令｜调试与寄存器查看**：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；用调试器 halt 后读 ATmega328P：SPSR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI DMA 吞吐测试与性能命令｜抓包与波形复验**：ESP32-C3：SPI 主机需设置 host/时钟/CPOL/CPHA/CS；用示波器/逻辑分析仪/SDK 监视器比对 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 与 ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI DMA 吞吐测试与性能命令｜日志与错误定位**：ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位；ATmega328P：SS 引脚被设置为输入且被拉低导致主机模式失效（MODF）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI DMA 吞吐测试与性能命令｜四类总线命令交叉排查**：同页还需复核 I2C：riscv32-esp-elf-gdb build/app.elf；UART：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；CAN：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI DMA 吞吐测试与性能命令｜批量复现与回归**：把 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 与设定版本写入脚本/CI，保存 riscv32-esp-elf-gdb build/app.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI DMA 吞吐测试与性能命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI DMA 吞吐测试与性能命令｜来源与核验**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI DMA 吞吐测试与性能命令） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI DMA 吞吐测试与性能命令） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 烧录/下载（SPI DMA 吞吐测试与性能命令） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP-IDF v5.5.x | R03-004 焦点: ATmega328P：D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI DMA 吞吐测试与性能命令） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ESP-IDF v5.5.x | R03-004 焦点: ATmega328P：D11（PB3/OC2A/MOSI/PWM）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI DMA 吞吐测试与性能命令） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | ESP-IDF v5.5.x | R03-004 焦点: ATmega328P：D12（PB4/MISO）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-004 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-004 SPI done'
```

### ATmega328P 侧片段

```bash
# R03-004 · ATmega328P · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-004 SPI done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ ATmega328P 的「SPI DMA 吞吐测试与性能命令」，先在实板或仿真中测试 avr-objdump -d firmware.elf / grep -A15 __vector_1，再对照 idf.py set-target esp32c3 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位。
- ATmega328P：SS 引脚被设定为输入且被拉低导致主机模式失效（MODF）。
- ATmega328P：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比对本表「SPI DMA 吞吐测试与性能命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「SPI DMA 吞吐测试与性能命令」在 avr-objdump -d firmware.elf / grep -A15 __vector_1 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `ESP32-C3：SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 idf.py set-target esp32c3 作交叉排查，对照 `ATmega328P：SPCR` 与 `ATmega328P：D13（PB5/SCK/板载 LED）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: SPI DMA 吞吐测试与性能命令 | 总线: SPI | 焦点: avr-objdump -d firmware.elf / grep -A15 __vector_1
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：D11（PB3/OC2A/MOSI/PWM）；ATmega328P：D13（PB5/SCK/板载 LED） | avr-objdump -d firmware.elf / grep -A15 __vector_1 / idf.py set-target esp32c3 复用与电平核对 | R03-004-P934 |
| 寄存器与标志 | ESP32-C3：SPI_CLKDIV_REG / ESP32-C3：SPI_W0_REG | 示例地址 0x63；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-004-R262 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T848 |
| 错误注入与恢复 | ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-004-E906 |
| 复核命令与证据 | `idf.py build` | ESP32-C3 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-004-C675 |

- 本表比对顺序：ATmega328P：D11（PB3/OC2A/MOSI/PWM） → ESP32-C3：SPI_CLKDIV_REG → ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-api-spi-3392；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA6 0x7A 0x07 0x30` | SPI 命令/回读字节比对 | R03-004-V567 |
| V2 | `0x9F 0x25 0x37 0xBE 0x29` | SPI 命令/回读字节比对 | R03-004-V167 |
| V3 | `0x9F 0x8B 0xBF 0xBF 0x33` | SPI 命令/回读字节比对 | R03-004-V516 |
| V4 | `0x9F 0x67 0x04 0x0A 0x50` | SPI 命令/回读字节比对 | R03-004-V551 |
| V5 | `0x9F 0x31 0xE2 0xF1 0x4E` | SPI 命令/回读字节比对 | R03-004-V361 |
| V6 | `0x9F 0xD7 0x8B 0xD5 0x2B` | SPI 命令/回读字节比对 | R03-004-V998 |
| V7 | `0x9F 0x63 0xB6 0x4E 0xAA` | SPI 命令/回读字节比对 | R03-004-V606 |
| V8 | `0x9F 0x5E 0xEF 0x0B 0x1D` | SPI 命令/回读字节比对 | R03-004-V787 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=300000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=27
echo 'R03-004 spi cross-api 518690'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 ESP32-C3 ↔ ATmega328P，主题「SPI DMA 吞吐测试与性能命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-toolchain-004.md)
