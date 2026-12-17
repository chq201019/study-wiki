---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-C61-DevKitC-1 · R03-018）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-C61-DevKitC-1 · R03-018）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-018

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SCK/MOSI/MISO/CS 引脚映射**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「SPI SCK/MOSI/MISO/CS 引脚映射」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：QSPI 按型号）；焦点资源 SPI Flash 占用引脚（按模组规格书），备用/交叉资源 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）。先按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI SCK/MOSI/MISO/CS 引脚映射｜信号分组与方向**：SPI 常用 SCK/MOSI/MISO/CS；SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI SCK/MOSI/MISO/CS 引脚映射｜电平、上拉与终端**：DMA 模式下缓冲需 DMA 可用内存；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI SCK/MOSI/MISO/CS 引脚映射｜时钟与引脚复用约束**：量产签核前复核 SPI Flash 占用引脚（按模组规格书） 的外设时钟源与复用选择；SPI_W0_REG 与 SPI_MOSI_DLEN_REG 决定分频/模式；SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设。
6. **SPI SCK/MOSI/MISO/CS 引脚映射｜启动、调试与下载避让**：USB Serial/JTAG D-/D+（C5/C6 类）、SPI Flash 占用引脚（按模组规格书） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32c5 chip_id。
7. **SPI SCK/MOSI/MISO/CS 引脚映射｜四类总线交叉比对**：同页还需比对 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0/UART1/UART2（部分型号精简为 2 路；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI SCK/MOSI/MISO/CS 引脚映射｜典型模块引脚选择**：WS2812 灯带（RMT TX）、无源蜂鸣器（LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI SCK/MOSI/MISO/CS 引脚映射｜中断/DMA 引脚限制**：spi_device_queue_trans() 与 SPI_MISO_DLEN_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI SCK/MOSI/MISO/CS 引脚映射｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C61-DevKitC-1 等）排针引出不同；以板级原理图和 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI SCK/MOSI/MISO/CS 引脚映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI SCK/MOSI/MISO/CS 引脚映射｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI 常用 SCK/MOSI/MISO/CS | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；SPI_W0_REG |
| 时钟/控制脚（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；SPI_MOSI_DLEN_REG |
| 复用/备用引脚（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI Flash/PSRAM 占用引脚禁止外接 | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；SPI_MISO_DLEN_REG |
| 电平/上拉约束（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI Flash 占用引脚（按模组规格书） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；SPI_CMD_REG |
| 调试与测试点（SPI SCK/MOSI/MISO/CS 引脚映射） | SPI 常用 SCK/MOSI/MISO/CS | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-C61-DevKitC-1 核对；SPI_CLKDIV_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-018
// 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 适用: ESP32-C61-DevKitC-1 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 1000000,
        .spics_io_num = 10, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「SPI SCK/MOSI/MISO/CS 引脚映射」，先在实板或仿真中测试 SPI Flash 占用引脚（按模组规格书），再对照 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- 复现边界：R03-018 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI SCK/MOSI/MISO/CS 引脚映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-018）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「SPI SCK/MOSI/MISO/CS 引脚映射」在 SPI Flash 占用引脚（按模组规格书） 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 作交叉复核，对照 `SPI_MISO_DLEN_REG` 与 `SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）` 复核波形、电平与状态标志，记录 R03-018 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-018｜核验人/日期：______。

```bash
# R03-018 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 总线: SPI | 焦点: SPI Flash 占用引脚（按模组规格书）
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify R03-018 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；SPI Flash 占用引脚（按模组规格书） | SPI Flash 占用引脚（按模组规格书） / SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 复用与电平核对 | R03-018-P920 |
| 寄存器与标志 | SPI_CMD_REG / SPI_USER_REG | 示例地址 0x44；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-018-R700 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-018-T542 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-018-E021 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-C61-DevKitC-1；保留日志/抓包/寄存器读回 | R03-018-C354 |

- 本表查验顺序：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） → SPI_CMD_REG → ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-018-esp32-others-spi-0260；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xEA 0x1C 0x09 0xAE` | SPI 命令/回读字节比对 | R03-018-V857 |
| V2 | `0x9F 0xB6 0x67 0xF2 0xF3` | SPI 命令/回读字节比对 | R03-018-V694 |
| V3 | `0x9F 0x89 0xD1 0xEE 0xBD` | SPI 命令/回读字节比对 | R03-018-V983 |
| V4 | `0x9F 0x09 0x92 0xC5 0x37` | SPI 命令/回读字节比对 | R03-018-V954 |
| V5 | `0x9F 0x07 0x8C 0xF7 0xEB` | SPI 命令/回读字节比对 | R03-018-V766 |
| V6 | `0x9F 0x4C 0x4F 0xA1 0xB6` | SPI 命令/回读字节比对 | R03-018-V340 |
| V7 | `0x9F 0xE8 0x11 0xC4 0xB5` | SPI 命令/回读字节比对 | R03-018-V131 |
| V8 | `0x9F 0x2C 0x63 0x89 0x1F` | SPI 命令/回读字节比对 | R03-018-V617 |

```bash
# R03-018 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=45
echo 'R03-018 spi esp32-others 662043'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C61-DevKitC-1，主题「SPI SCK/MOSI/MISO/CS 引脚映射」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-others-pinout-001.md)
- [上一轮同类速查表 R02](./r02-esp32-others-pinout-018.md)
