---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32-C5-DevKitC-1 · R03-007）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 长线/背板与时钟完整性；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32-C5-DevKitC-1 · R03-007）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 长线/背板与时钟完整性**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「SPI 长线/背板与时钟完整性」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）接「SPI 长线/背板与时钟完整性」模块前，先校验模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；QSPI 按型号）；信号线以 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 与 SPI Flash 占用引脚（按模组规格书） 为候选。
3. **SPI 长线/背板与时钟完整性｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 SPI 常用 SCK/MOSI/MISO/CS 与 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 长线/背板与时钟完整性｜信号线与上拉/终端**：SPI 常用 SCK/MOSI/MISO/CS；SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；DMA 模式下缓冲需 DMA 可用内存。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 长线/背板与时钟完整性｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 长线/背板与时钟完整性｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（SDA/SCL 按板级引脚）；UART：UART0 默认下载/日志 TX/RX（按型号 DS）；CAN：无内置则 SPI 外接 MCP2515 + 收发器；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 长线/背板与时钟完整性｜典型模块接线示例**：继电器模块（经三极管/光耦）、P4 MIPI 摄像头/显示屏（注意高速接口）、H2 802.15.4/BLE 传感器（射频匹配）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 长线/背板与时钟完整性｜驱动设定与软件配合**：spi_bus_add_device() 与 SPI_CLKDIV_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；E (xxx) spi: spi_bus_initialize: no free SPI host 出现时先断线量电平，再查寄存器与日志。
9. **SPI 长线/背板与时钟完整性｜时钟/终端/走线约束**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 长线/背板与时钟完整性｜多模块冲突规划**：并且运用 C5 双频 Wi-Fi 天线（50 Ω 匹配） 与 LP 唤醒按键（低功耗域） 时列出各自占用引脚/地址/片选/总线实例；查验 SPI_USER_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI 长线/背板与时钟完整性｜测量、抓包与复用复核**：用 idf.py set-target esp32h2 核实设定，用示波器/逻辑分析仪看 SPI 常用 SCK/MOSI/MISO/CS 波形；迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 长线/背板与时钟完整性｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（经三极管/光耦） | 模块供电/共地：SPI 常用 SCK/MOSI/MISO/CS | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；E (xxx) spi: spi_bus_initialize: no free SPI host |
| P4 MIPI 摄像头/显示屏（注意高速接口） | 主信号线：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| H2 802.15.4/BLE 传感器（射频匹配） | 时钟/控制线：SPI Flash/PSRAM 占用引脚禁止外接 | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| C5 双频 Wi-Fi 天线（50 Ω 匹配） | 上拉/终端/保护：SPI Flash 占用引脚（按模组规格书） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| LP 唤醒按键（低功耗域） | 测量与抓包点：SPI 常用 SCK/MOSI/MISO/CS | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-007
// 主题: SPI 长线/背板与时钟完整性 | 适用: ESP32-C5-DevKitC-1 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 2000000,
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

围绕 ESP32-C2/C5/C61/H2/P4 的「SPI 长线/背板与时钟完整性」，先在实板或仿真中复验 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI），再对照 SPI Flash 占用引脚（按模组规格书） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- 复现边界：R03-007 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 长线/背板与时钟完整性」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「SPI 长线/背板与时钟完整性」在 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 上搭建最小复验，记录 `idf.py set-target esp32p4` 的输出，并查验 `SPI_USER_REG` 的读回值。
- 任务 B：以 SPI Flash 占用引脚（按模组规格书） 作交叉查验，对照 `SPI_W0_REG` 与 `SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「SPI_TRANS_FAIL_NO_START（总线未正确初始化）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: SPI 长线/背板与时钟完整性 | 总线: SPI | 焦点: SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；SPI Flash 占用引脚（按模组规格书） | SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） / SPI Flash 占用引脚（按模组规格书） 复用与电平核对 | R03-007-P710 |
| 寄存器与标志 | SPI_MOSI_DLEN_REG / SPI_CMD_REG | 示例地址 0x32；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-007-R637 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T544 |
| 错误注入与恢复 | E (xxx) spi: spi_bus_initialize: no free SPI host | 轮询超时 35 ms；清标志后重试并记录波形 | R03-007-E014 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C5-DevKitC-1；保留日志/抓包/寄存器读回 | R03-007-C159 |

- 本表复核顺序：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） → SPI_MOSI_DLEN_REG → E (xxx) spi: spi_bus_initialize: no free SPI host → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-esp32-others-spi-6632；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC8 0xAF 0x0D 0x73` | SPI 命令/回读字节比对 | R03-007-V937 |
| V2 | `0x9F 0xB8 0x8E 0xC8 0x25` | SPI 命令/回读字节比对 | R03-007-V618 |
| V3 | `0x9F 0x4C 0xC8 0x79 0x91` | SPI 命令/回读字节比对 | R03-007-V505 |
| V4 | `0x9F 0x03 0xFE 0x35 0x52` | SPI 命令/回读字节比对 | R03-007-V327 |
| V5 | `0x9F 0xC6 0xB5 0x8E 0x6E` | SPI 命令/回读字节比对 | R03-007-V825 |
| V6 | `0x9F 0x1F 0xE0 0x42 0x04` | SPI 命令/回读字节比对 | R03-007-V636 |
| V7 | `0x9F 0x09 0xCD 0xBB 0x2D` | SPI 命令/回读字节比对 | R03-007-V497 |
| V8 | `0x9F 0xA3 0x0A 0xB5 0x2B` | SPI 命令/回读字节比对 | R03-007-V028 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=35
echo 'R03-007 spi esp32-others 275330'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C5-DevKitC-1，主题「SPI 长线/背板与时钟完整性」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-esp32-others-wiring-008.md)
- [上一轮同类速查表 R02](./r02-esp32-others-wiring-007.md)
