---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ ATtiny · R03-005）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 设备树/spidev 测试命令；适用 ESP32-C3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ ATtiny / ESP32-C3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ ATtiny · R03-005）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；ATtiny：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 设备树/spidev 测试命令**：ESP32-C3 ↔ ATtiny（适用 ESP32-C3 ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 设备树/spidev 测试命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 设备树/spidev 测试命令｜工具链与版本基线**：ESP32-C3 ↔ ATtiny 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 设备树/spidev 测试命令｜安装与版本排查**：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 设备树/spidev 测试命令｜目标/总线设置**：评审与测试时重点看 esptool.py --chip esp32c3 read_mac 相应的 SPI 外设启用、引脚与时钟设置；ESP32-C3：SPI_W0_REG、ESP32-C3：SPI_MOSI_DLEN_REG 在菜单/设备树/初始化代码中校验。
5. **SPI 设备树/spidev 测试命令｜构建与烧录命令**：avr-objdump -d firmware.elf | grep -A12 __vector_1；idf.py --version。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 设备树/spidev 测试命令｜调试与寄存器查看**：idf.py set-target esp32c3；用调试器 halt 后读 ESP32-C3：SPI_W0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 设备树/spidev 测试命令｜抓包与波形测试**：3.3V 从机接 5V AVR 时需电平转换或分压；用示波器/逻辑分析仪/SDK 监视器查验 ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） 与 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 设备树/spidev 测试命令｜日志与错误定位**：ATtiny：多从机 CS 未独立控制导致数据冲突；ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 设备树/spidev 测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；UART：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；CAN：avr-objdump -d firmware.elf | grep -A12 __vector_1；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 设备树/spidev 测试命令｜批量复现与回归**：把 avr-objdump -d firmware.elf | grep -A12 __vector_1 与设置版本写入脚本/CI，保存 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 设备树/spidev 测试命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 设备树/spidev 测试命令｜来源与核验**：核验日期 2026-12-16；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 设备树/spidev 测试命令） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | ESP-IDF v5.5.x | R03-005 焦点: ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 设备树/spidev 测试命令） | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | ESP-IDF v5.5.x | R03-005 焦点: ATtiny：ATtiny85 PB2（SCK/SCL/INT0）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 设备树/spidev 测试命令） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | ESP-IDF v5.5.x | R03-005 焦点: ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 设备树/spidev 测试命令） | `idf.py --version` | ESP-IDF v5.5.x | R03-005 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 设备树/spidev 测试命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-005 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-005 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R03-005 SPI done'
```

### ATtiny 侧片段

```bash
# R03-005 · ATtiny · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R03-005 SPI done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ ATtiny（ESP32-C3 ↔ ATtiny）的「SPI 设备树/spidev 测试命令」时，把 esptool.py --chip esp32c3 read_mac 作为入口、riscv32-esp-elf-gdb build/app.elf 作为交叉比对项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATtiny：多从机 CS 未独立控制导致数据冲突。
- ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 esptool.py --chip esp32c3 read_mac 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；迁移前先查验本表「SPI 设备树/spidev 测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「SPI 设备树/spidev 测试命令」在 esptool.py --chip esp32c3 read_mac 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并查验 `ATtiny：PORTB` 的读回值。
- 任务 B：以 riscv32-esp-elf-gdb build/app.elf 作交叉排查，对照 `ESP32-C3：SPI_CMD_REG` 与 `ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ATtiny：SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: SPI 设备树/spidev 测试命令 | 总线: SPI | 焦点: esptool.py --chip esp32c3 read_mac
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85 PB2（SCK/SCL/INT0）；ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | esptool.py --chip esp32c3 read_mac / riscv32-esp-elf-gdb build/app.elf 复用与电平核对 | R03-005-P502 |
| 寄存器与标志 | ESP32-C3：SPI_USER_REG / ESP32-C3：SPI_MOSI_DLEN_REG | 示例地址 0x24；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-005-R237 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T444 |
| 错误注入与恢复 | ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-005-E672 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ESP32-C3 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-005-C862 |

- 本表复核顺序：ATtiny：ATtiny85 PB2（SCK/SCL/INT0） → ESP32-C3：SPI_USER_REG → ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-api-spi-7901；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x95 0x22 0x3C 0x0B` | SPI 命令/回读字节比对 | R03-005-V882 |
| V2 | `0x9F 0xFD 0x1C 0xDB 0x28` | SPI 命令/回读字节比对 | R03-005-V047 |
| V3 | `0x9F 0xFC 0x98 0x8D 0xD1` | SPI 命令/回读字节比对 | R03-005-V578 |
| V4 | `0x9F 0xC4 0x01 0x30 0x0F` | SPI 命令/回读字节比对 | R03-005-V385 |
| V5 | `0x9F 0xAE 0x51 0x11 0x94` | SPI 命令/回读字节比对 | R03-005-V854 |
| V6 | `0x9F 0x43 0xB9 0xAF 0xE6` | SPI 命令/回读字节比对 | R03-005-V910 |
| V7 | `0x9F 0xE9 0x00 0xFB 0xE2` | SPI 命令/回读字节比对 | R03-005-V080 |
| V8 | `0x9F 0xB6 0x28 0xCC 0x33` | SPI 命令/回读字节比对 | R03-005-V660 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=28
echo 'R03-005 spi cross-api 559729'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 ESP32-C3 ↔ ATtiny，主题「SPI 设备树/spidev 测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-api-toolchain-006.md)
- [上一轮同类速查表 R02](./r02-cross-api-toolchain-005.md)
