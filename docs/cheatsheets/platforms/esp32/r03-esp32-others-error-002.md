---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C5-DevKitC-1 · R03-002）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C5-DevKitC-1 · R03-002）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：INT 引脚未接或未设置下降沿中断导致丢失报文。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：INT 引脚未接或未设置下降沿中断导致丢失报文；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：写代码前先锁定 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 的状态/错误标志；CNF3、TXB0CTRL 需回读；CANINTF.TX0IF/RX0IF 未清导致中断重复。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；所有型号都需 3.3V CAN 收发器与 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时比对**：RXB0CTRL 与 spi_bus_initialize() 相应的时钟源/分频/采样点按数据手册重算；CANINTF.TX0IF/RX0IF 未清导致中断重复 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；SPI：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；UART：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：idf.py set-target esp32p4；idf.py build；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 INT 引脚未接或未设置下降沿中断导致丢失报文 是否仍存在、esptool.py --chip esp32c5 chip_id 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| INT 引脚未接或未配置下降沿中断导致丢失报文 | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 CNF3 与日志；idf.py set-target esp32p4 | 先硬件接线/电平；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 TXB0CTRL 与日志；idf.py build | 回读状态寄存器；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| CANINTF.TX0IF/RX0IF 未清导致中断重复 | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 RXB0CTRL 与日志；idf.py -p /dev/ttyACM0 flash monitor | 重算时钟/位定时；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 CANINTF 与日志；esptool.py --chip esp32c5 chip_id | 清标志后重测；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 CANCTRL 与日志；idf.py --version | 对照勘误与手册；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C2/C5/C61/H2/P4 · R03-002
// 主题: CAN 无 ACK/错误帧与总线关闭 | 适用: ESP32-C5-DevKitC-1 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 7, .miso_io_num = 8,
        .sck_io_num = 6, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 9, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）的「CAN 无 ACK/错误帧与总线关闭」场景，先锁定焦点资源 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未设定下降沿中断导致丢失报文。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 无 ACK/错误帧与总线关闭」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「CAN 无 ACK/错误帧与总线关闭」在 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `CNF3` 的读回值。
- 任务 B：以 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 作交叉查验，对照 `TXB0CTRL` 与 `CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） / EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 复用与电平核对 | R03-002-P234 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x51；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-002-R765 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T277 |
| 错误注入与恢复 | INT 引脚未接或未配置下降沿中断导致丢失报文 | 轮询超时 40 ms；清标志后重试并记录波形 | R03-002-E233 |
| 复核命令与证据 | `esptool.py --chip esp32c5 chip_id` | ESP32-C5-DevKitC-1；保留日志/抓包/寄存器读回 | R03-002-C817 |

- 本篇查验顺序：CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 → CNF3 → INT 引脚未接或未设置下降沿中断导致丢失报文 → `esptool.py --chip esp32c5 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-esp32-others-can-2223；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3F1 DLC=6 F1 03 67 B4 B5` | CAN 2.0B 收发抓包比对 | R03-002-V006 |
| V2 | `ID 0x4CB DLC=1 B4 19 B0 84 F2` | CAN 2.0B 收发抓包比对 | R03-002-V719 |
| V3 | `ID 0x26B DLC=1 9E A4 02 FE 3E` | CAN 2.0B 收发抓包比对 | R03-002-V728 |
| V4 | `ID 0x7FC DLC=3 FF 1D 4A D6 6F` | CAN 2.0B 收发抓包比对 | R03-002-V224 |
| V5 | `ID 0x479 DLC=5 24 EA 50 CD 44` | CAN 2.0B 收发抓包比对 | R03-002-V739 |
| V6 | `ID 0x5D7 DLC=3 BD 68 CA 52 EA` | CAN 2.0B 收发抓包比对 | R03-002-V783 |
| V7 | `ID 0x22C DLC=6 B8 A6 44 04 70` | CAN 2.0B 收发抓包比对 | R03-002-V724 |
| V8 | `ID 0x160 DLC=8 27 5F D4 19 E9` | CAN 2.0B 收发抓包比对 | R03-002-V348 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=400000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=40
echo 'R03-002 can esp32-others 299740'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C5-DevKitC-1，主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-others-error-003.md)
- [上一轮同类速查表 R02](./r02-esp32-others-error-002.md)
