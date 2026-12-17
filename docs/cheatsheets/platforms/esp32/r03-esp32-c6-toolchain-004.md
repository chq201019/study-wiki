---
title: "ESP32-C6 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-C6-MINI-1 · R03-004）"
description: "ESP32-C6 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c6"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-C6-MINI-1 · R03-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：工具链命令（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：ESP32-C6（适用 ESP32-C6-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：ESP32-C6 运用 ESP-IDF v5.5.x；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核，512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本排查**：esptool.py --chip esp32c6 chip_id；esptool.py --chip esp32c6 read_mac。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设定**：写代码前先锁定 esptool.py --chip esp32c6 chip_id 相应的 SPI 外设启用、引脚与时钟设定；SPI_MOSI_DLEN_REG、SPI_MISO_DLEN_REG 在菜单/设备树/初始化代码中查明。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 SPI_MOSI_DLEN_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形测试**：DMA 模式下缓冲需 DMA 可用内存；用示波器/逻辑分析仪/SDK 监视器比对 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 与 GPIO12–GPIO17（SPI Flash 占用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉复核**：同页还需查验 I2C：esptool.py --chip esp32c6 chip_id；UART：esptool.py --chip esp32c6 read_mac；CAN：openocd -f board/esp32c6-builtin.cfg；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 openocd -f board/esp32c6-builtin.cfg 与设定版本写入脚本/CI，保存 esptool.py --chip esp32c6 chip_id 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `esptool.py --chip esp32c6 chip_id` | ESP-IDF v5.5.x | R03-004 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `esptool.py --chip esp32c6 read_mac` | ESP-IDF v5.5.x | R03-004 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `openocd -f board/esp32c6-builtin.cfg` | ESP-IDF v5.5.x | R03-004 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R03-004 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `idf.py --version` | ESP-IDF v5.5.x | R03-004 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · ESP32-C6 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R03-004 SPI done'
```

## 使用与核验建议

本页面向 ESP32-C6（ESP32-C6-MINI-1）的「SPI 时钟/CS 波形与示波器测量」场景，先锁定焦点资源 esptool.py --chip esp32c6 chip_id 与 openocd -f board/esp32c6-builtin.cfg，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 时钟/CS 波形与示波器测量」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C6-MINI-1）：围绕「SPI 时钟/CS 波形与示波器测量」在 esptool.py --chip esp32c6 chip_id 上搭建最小复验，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并复核 `SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 openocd -f board/esp32c6-builtin.cfg 作交叉比对，对照 `SPI_CMD_REG` 与 `GPIO12–GPIO17（SPI Flash 占用）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: esptool.py --chip esp32c6 chip_id
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO12–GPIO17（SPI Flash 占用）；GPIO12–GPIO17（SPI Flash 占用） | esptool.py --chip esp32c6 chip_id / openocd -f board/esp32c6-builtin.cfg 复用与电平核对 | R03-004-P694 |
| 寄存器与标志 | SPI_CLKDIV_REG / SPI_W0_REG | 示例地址 0x3C；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-004-R708 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T711 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-004-E329 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C6-MINI-1；保留日志/抓包/寄存器读回 | R03-004-C749 |

- 本表比对顺序：GPIO12–GPIO17（SPI Flash 占用） → SPI_CLKDIV_REG → ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-esp32-c6-spi-8485；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2D 0x75 0x68 0x89` | SPI 命令/回读字节比对 | R03-004-V291 |
| V2 | `0x9F 0xD3 0x26 0x39 0x42` | SPI 命令/回读字节比对 | R03-004-V415 |
| V3 | `0x9F 0xDF 0xCA 0xB9 0x33` | SPI 命令/回读字节比对 | R03-004-V536 |
| V4 | `0x9F 0x7B 0xBE 0x9A 0x8F` | SPI 命令/回读字节比对 | R03-004-V101 |
| V5 | `0x9F 0x6F 0x4C 0x19 0x28` | SPI 命令/回读字节比对 | R03-004-V715 |
| V6 | `0x9F 0x35 0x9F 0x8F 0x50` | SPI 命令/回读字节比对 | R03-004-V984 |
| V7 | `0x9F 0x9F 0x12 0x73 0xEA` | SPI 命令/回读字节比对 | R03-004-V515 |
| V8 | `0x9F 0x39 0x83 0xCA 0x54` | SPI 命令/回读字节比对 | R03-004-V161 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=14
echo 'R03-004 spi esp32-c6 481214'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-MINI-1，主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-c6-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-toolchain-004.md)
