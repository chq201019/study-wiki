---
title: "ESP32-C6 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C6-DevKitC-1 · R03-006）"
description: "ESP32-C6 工具链命令速查表：SPI 设备树/spidev 测试命令；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C6-DevKitC-1 · R03-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：工具链命令（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 设备树/spidev 测试命令**：ESP32-C6（适用 ESP32-C6-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 设备树/spidev 测试命令」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 设备树/spidev 测试命令｜工具链与版本基线**：ESP32-C6 运用 ESP-IDF v5.5.x；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核，512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 设备树/spidev 测试命令｜安装与版本比对**：idf.py set-target esp32c6；idf.py build。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 设备树/spidev 测试命令｜目标/总线设定**：设定前排查 idf.py set-target esp32c6 相应的 SPI 外设启用、引脚与时钟设定；SPI_MISO_DLEN_REG、SPI_CMD_REG 在菜单/设备树/初始化代码中查明。
5. **SPI 设备树/spidev 测试命令｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c6 chip_id。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **SPI 设备树/spidev 测试命令｜调试与寄存器查看**：esptool.py --chip esp32c6 read_mac；用调试器 halt 后读 SPI_MISO_DLEN_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 设备树/spidev 测试命令｜抓包与波形复验**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；用示波器/逻辑分析仪/SDK 监视器比对 GPIO12–GPIO17（SPI Flash 占用） 与 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 设备树/spidev 测试命令｜日志与错误定位**：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 设备树/spidev 测试命令｜四类总线命令交叉查验**：同页还需复核 I2C：idf.py set-target esp32c6；UART：idf.py build；CAN：idf.py -p /dev/ttyACM0 flash monitor；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 设备树/spidev 测试命令｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设置版本写入脚本/CI，保存 idf.py set-target esp32c6 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 设备树/spidev 测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 设备树/spidev 测试命令｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 设备树/spidev 测试命令） | `idf.py set-target esp32c6` | ESP-IDF v5.5.x | R03-006 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 设备树/spidev 测试命令） | `idf.py build` | ESP-IDF v5.5.x | R03-006 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 设备树/spidev 测试命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R03-006 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 设备树/spidev 测试命令） | `esptool.py --chip esp32c6 chip_id` | ESP-IDF v5.5.x | R03-006 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 设备树/spidev 测试命令） | `esptool.py --chip esp32c6 read_mac` | ESP-IDF v5.5.x | R03-006 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · ESP32-C6 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c6
echo 'verify R03-006 SPI done'
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「SPI 设备树/spidev 测试命令」时，把 idf.py set-target esp32c6 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 idf.py set-target esp32c6 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 设备树/spidev 测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「SPI 设备树/spidev 测试命令」在 idf.py set-target esp32c6 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `SPI_CMD_REG` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `SPI_CLKDIV_REG` 与 `GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: SPI 设备树/spidev 测试命令 | 总线: SPI | 焦点: idf.py set-target esp32c6
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c6
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | idf.py set-target esp32c6 / idf.py -p /dev/ttyACM0 flash monitor 复用与电平核对 | R03-006-P272 |
| 寄存器与标志 | SPI_USER_REG / SPI_MOSI_DLEN_REG | 示例地址 0x31；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-006-R403 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T846 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-006-E287 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-DevKitC-1；保留日志/抓包/寄存器读回 | R03-006-C757 |

- 本表比对顺序：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） → SPI_USER_REG → ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-esp32-c6-spi-4427；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xBF 0x00 0x21 0x98` | SPI 命令/回读字节比对 | R03-006-V041 |
| V2 | `0x9F 0xCF 0x94 0x80 0x96` | SPI 命令/回读字节比对 | R03-006-V902 |
| V3 | `0x9F 0x92 0xFF 0xFB 0x8C` | SPI 命令/回读字节比对 | R03-006-V610 |
| V4 | `0x9F 0xD8 0xFC 0xF3 0xAB` | SPI 命令/回读字节比对 | R03-006-V876 |
| V5 | `0x9F 0xE7 0xB3 0xC5 0x2C` | SPI 命令/回读字节比对 | R03-006-V246 |
| V6 | `0x9F 0x64 0xBF 0xC9 0xB9` | SPI 命令/回读字节比对 | R03-006-V893 |
| V7 | `0x9F 0xF2 0x64 0x35 0x24` | SPI 命令/回读字节比对 | R03-006-V052 |
| V8 | `0x9F 0xF5 0x02 0xE5 0xD1` | SPI 命令/回读字节比对 | R03-006-V320 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=400000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=38
echo 'R03-006 spi esp32-c6 919572'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitC-1，主题「SPI 设备树/spidev 测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-c6-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-toolchain-006.md)
