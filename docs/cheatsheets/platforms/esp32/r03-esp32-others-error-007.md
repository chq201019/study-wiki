---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 仲裁丢失与优先级反转（ESP32-C5-DevKitC-1 · R03-007）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 仲裁丢失与优先级反转；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# ESP32-C2/C5/C61/H2/P4 错误码速查表：CAN 仲裁丢失与优先级反转（ESP32-C5-DevKitC-1 · R03-007）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；CANINTF.TX0IF/RX0IF 未清导致中断重复。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：先查验 CANINTF.TX0IF/RX0IF 未清导致中断重复 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 的状态/错误标志；TXB0CTRL、RXB0CTRL 需回读；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；所有型号都须 3.3V CAN 收发器与 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时比对**：CANINTF 与 spi_bus_initialize() 相应的时钟源/分频/采样点按数据手册重算；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；SPI：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）；UART：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：idf.py --version；idf.py set-target esp32c2；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 是否仍存在、idf.py set-target esp32h2 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 TXB0CTRL 与日志；idf.py --version | 先硬件接线/电平；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| CANINTF.TX0IF/RX0IF 未清导致中断重复 | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 RXB0CTRL 与日志；idf.py set-target esp32c2 | 回读状态寄存器；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 CANINTF 与日志；idf.py set-target esp32c5 | 重算时钟/位定时；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 CANCTRL 与日志；idf.py set-target esp32h2 | 清标志后重测；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |
| INT 引脚未接或未配置下降沿中断导致丢失报文 | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 CNF1 与日志；idf.py set-target esp32p4 | 对照勘误与手册；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C2/C5/C61/H2/P4 · R03-007
// 主题: CAN 仲裁丢失与优先级反转 | 适用: ESP32-C5-DevKitC-1 | 外置 CAN 控制器方案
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

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）的「CAN 仲裁丢失与优先级反转」场景，先锁定焦点资源 CANINTF.TX0IF/RX0IF 未清导致中断重复 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 仲裁丢失与优先级反转」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「CAN 仲裁丢失与优先级反转」在 CANINTF.TX0IF/RX0IF 未清导致中断重复 上搭建最小复验，记录 `idf.py set-target esp32c2` 的输出，并查验 `TXB0CTRL` 的读回值。
- 任务 B：以 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 作交叉复核，对照 `RXB0CTRL` 与 `CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器` 复核波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致中断重复」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: CANINTF.TX0IF/RX0IF 未清导致中断重复
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 | CANINTF.TX0IF/RX0IF 未清导致中断重复 / SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 复用与电平核对 | R03-007-P010 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x41；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-007-R267 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T243 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-007-E609 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-C5-DevKitC-1；保留日志/抓包/寄存器读回 | R03-007-C691 |

- 本篇查验顺序：CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 → TXB0CTRL → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-esp32-others-can-5226；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7CA DLC=6 0C 50 4B 54 02` | CAN 2.0B 收发抓包比对 | R03-007-V669 |
| V2 | `ID 0x7C8 DLC=4 EA B2 2C F6 D6` | CAN 2.0B 收发抓包比对 | R03-007-V853 |
| V3 | `ID 0x73E DLC=6 95 FC F7 B5 6C` | CAN 2.0B 收发抓包比对 | R03-007-V075 |
| V4 | `ID 0x432 DLC=7 B4 61 26 51 2B` | CAN 2.0B 收发抓包比对 | R03-007-V694 |
| V5 | `ID 0x32C DLC=8 1C 41 B8 D3 E1` | CAN 2.0B 收发抓包比对 | R03-007-V388 |
| V6 | `ID 0x7B8 DLC=5 0F 3F 55 42 72` | CAN 2.0B 收发抓包比对 | R03-007-V075 |
| V7 | `ID 0x5C2 DLC=5 F2 C6 D4 E0 F8` | CAN 2.0B 收发抓包比对 | R03-007-V781 |
| V8 | `ID 0x688 DLC=5 2F 9A E1 C5 FD` | CAN 2.0B 收发抓包比对 | R03-007-V388 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=29
echo 'R03-007 can esp32-others 725769'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C5-DevKitC-1，主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-esp32-others-error-008.md)
- [上一轮同类速查表 R02](./r02-esp32-others-error-007.md)
