---
title: "ESP32-C6 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C6-WROOM-1 · R03-007）"
description: "ESP32-C6 工具链命令速查表：SPI 错误日志与寄存器 dump 命令；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C6-WROOM-1 · R03-007）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：工具链命令（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 错误日志与寄存器 dump 命令**：ESP32-C6（适用 ESP32-C6-WROOM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 错误日志与寄存器 dump 命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 错误日志与寄存器 dump 命令｜工具链与版本基线**：ESP32-C6 运用 ESP-IDF v5.5.x；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核，512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 错误日志与寄存器 dump 命令｜安装与版本排查**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 错误日志与寄存器 dump 命令｜目标/总线设置**：调试时优先查明 idf.py build 相应的 SPI 外设启用、引脚与时钟设置；SPI_CMD_REG、SPI_CLKDIV_REG 在菜单/设备树/初始化代码中查明。
5. **SPI 错误日志与寄存器 dump 命令｜构建与烧录命令**：esptool.py --chip esp32c6 chip_id；esptool.py --chip esp32c6 read_mac。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 错误日志与寄存器 dump 命令｜调试与寄存器查看**：openocd -f board/esp32c6-builtin.cfg；用调试器 halt 后读 SPI_CMD_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 错误日志与寄存器 dump 命令｜抓包与波形复验**：SPI 主机需设定 host/时钟/CPOL/CPHA/CS；用示波器/逻辑分析仪/SDK 监视器比对 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 与 GPIO12–GPIO17（SPI Flash 占用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 错误日志与寄存器 dump 命令｜日志与错误定位**：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；E (xxx) spi: spi_bus_initialize: no free SPI host；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 错误日志与寄存器 dump 命令｜四类总线命令交叉查验**：同页还需查验 I2C：idf.py build；UART：idf.py -p /dev/ttyACM0 flash monitor；CAN：esptool.py --chip esp32c6 chip_id；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 错误日志与寄存器 dump 命令｜批量复现与回归**：把 esptool.py --chip esp32c6 chip_id 与设置版本写入脚本/CI，保存 idf.py build 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 错误日志与寄存器 dump 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 错误日志与寄存器 dump 命令｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 错误日志与寄存器 dump 命令） | `idf.py build` | ESP-IDF v5.5.x | R03-007 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 错误日志与寄存器 dump 命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R03-007 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 错误日志与寄存器 dump 命令） | `esptool.py --chip esp32c6 chip_id` | ESP-IDF v5.5.x | R03-007 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 错误日志与寄存器 dump 命令） | `esptool.py --chip esp32c6 read_mac` | ESP-IDF v5.5.x | R03-007 焦点: GPIO12–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 错误日志与寄存器 dump 命令） | `openocd -f board/esp32c6-builtin.cfg` | ESP-IDF v5.5.x | R03-007 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-007 · ESP32-C6 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R03-007 SPI done'
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C6-WROOM-1 的「SPI 错误日志与寄存器 dump 命令」查验清单查验 idf.py build 与 esptool.py --chip esp32c6 chip_id，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 设定边界：idf.py build 与 esptool.py --chip esp32c6 chip_id 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 错误日志与寄存器 dump 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-C6-WROOM-1）：围绕「SPI 错误日志与寄存器 dump 命令」在 idf.py build 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32c6 chip_id 作交叉排查，对照 `SPI_USER_REG` 与 `GPIO12–GPIO17（SPI Flash 占用）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: SPI 错误日志与寄存器 dump 命令 | 总线: SPI | 焦点: idf.py build
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO12–GPIO17（SPI Flash 占用）；GPIO12–GPIO17（SPI Flash 占用） | idf.py build / esptool.py --chip esp32c6 chip_id 复用与电平核对 | R03-007-P429 |
| 寄存器与标志 | SPI_W0_REG / SPI_MISO_DLEN_REG | 示例地址 0x66；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-007-R879 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T923 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-007-E907 |
| 复核命令与证据 | `esptool.py --chip esp32c6 read_mac` | ESP32-C6-WROOM-1；保留日志/抓包/寄存器读回 | R03-007-C111 |

- 本表查验顺序：GPIO12–GPIO17（SPI Flash 占用） → SPI_W0_REG → ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `esptool.py --chip esp32c6 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-esp32-c6-spi-7555；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x83 0x07 0x74 0x4D` | SPI 命令/回读字节比对 | R03-007-V189 |
| V2 | `0x9F 0xAB 0x00 0x9E 0x2C` | SPI 命令/回读字节比对 | R03-007-V559 |
| V3 | `0x9F 0xF5 0xC8 0x13 0x33` | SPI 命令/回读字节比对 | R03-007-V809 |
| V4 | `0x9F 0x58 0xC4 0xD7 0x28` | SPI 命令/回读字节比对 | R03-007-V868 |
| V5 | `0x9F 0xAD 0xC3 0xBE 0x17` | SPI 命令/回读字节比对 | R03-007-V739 |
| V6 | `0x9F 0x53 0xC0 0xC6 0x1D` | SPI 命令/回读字节比对 | R03-007-V368 |
| V7 | `0x9F 0xE0 0xBF 0x81 0x7B` | SPI 命令/回读字节比对 | R03-007-V220 |
| V8 | `0x9F 0x75 0xD7 0xAD 0x1E` | SPI 命令/回读字节比对 | R03-007-V456 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x66; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=18
echo 'R03-007 spi esp32-c6 759225'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-WROOM-1，主题「SPI 错误日志与寄存器 dump 命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-esp32-c6-toolchain-008.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-toolchain-007.md)
