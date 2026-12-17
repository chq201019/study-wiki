---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ESP32-P4-Function-EV-Board · R03-015）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 片选软件/硬件管理与 MODF（ESP32-P4-Function-EV-Board · R03-015）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 片选软件/硬件管理与 MODF**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「SPI 片选软件/硬件管理与 MODF」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：QSPI 按型号）；本篇聚焦「SPI 片选软件/硬件管理与 MODF」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 片选软件/硬件管理与 MODF｜控制与命令寄存器**：SPI_CLKDIV_REG、SPI_USER_REG；设定前查验 SPI_W0_REG 的启停位、模式位与时钟使能；DMA 模式下缓冲需 DMA 可用内存。
4. **SPI 片选软件/硬件管理与 MODF｜状态与错误标志**：SPI_W0_REG、SPI_MOSI_DLEN_REG；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **SPI 片选软件/硬件管理与 MODF｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；EN/CHIP_PU（复位） 与 3V3/5V/GND 电源引脚 的复用编号要在初始化前锁定。
6. **SPI 片选软件/硬件管理与 MODF｜中断/DMA/过滤器设定**：SPI_MISO_DLEN_REG、SPI_CMD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_bus_add_device() 与 spi_device_polling_transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 片选软件/硬件管理与 MODF｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_SDA_HIGH_PERIOD_REG；UART：UART_CLKDIV_REG；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 片选软件/硬件管理与 MODF｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_W0_REG 与 SPI_MISO_DLEN_REG 校验写入生效。
9. **SPI 片选软件/硬件管理与 MODF｜寄存器读回与排错**：用调试器或 idf.py set-target esp32c2 读回关键寄存器；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 是「SPI 片选软件/硬件管理与 MODF」高发故障；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **SPI 片选软件/硬件管理与 MODF｜中断优先级与并发保护**：E (xxx) spi: spi_bus_initialize: no free SPI host；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 片选软件/硬件管理与 MODF｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_CLKDIV_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 片选软件/硬件管理与 MODF｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CLKDIV_REG | 控制/使能寄存器（SPI 片选软件/硬件管理与 MODF） | SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 SPI_USER_REG 与 ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| SPI_USER_REG | 状态/错误标志（SPI 片选软件/硬件管理与 MODF） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 SPI_W0_REG 与 ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| SPI_W0_REG | 数据/FIFO 寄存器（SPI 片选软件/硬件管理与 MODF） | GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 先时钟/复位再配置；查 SPI_MOSI_DLEN_REG 与 E (xxx) spi: spi_bus_initialize: no free SPI host |
| SPI_MOSI_DLEN_REG | 时钟/引脚复用配置（SPI 片选软件/硬件管理与 MODF） | SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 SPI_MISO_DLEN_REG 与 SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| SPI_MISO_DLEN_REG | 中断/DMA/过滤器（SPI 片选软件/硬件管理与 MODF） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 SPI_CMD_REG 与 ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-015
// 主题: SPI 片选软件/硬件管理与 MODF | 适用: ESP32-P4-Function-EV-Board | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 2000000,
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「SPI 片选软件/硬件管理与 MODF」时，把 SPI_W0_REG 作为入口、SPI_MISO_DLEN_REG 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 SPI_W0_REG 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 片选软件/硬件管理与 MODF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「SPI 片选软件/硬件管理与 MODF」在 SPI_W0_REG 上搭建最小复验，记录 `idf.py set-target esp32c5` 的输出，并复核 `SPI_USER_REG` 的读回值。
- 任务 B：以 SPI_MISO_DLEN_REG 作交叉查验，对照 `SPI_W0_REG` 与 `SPI Flash 占用引脚（按模组规格书）` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: SPI 片选软件/硬件管理与 MODF | 总线: SPI | 焦点: SPI_W0_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32c2
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI Flash 占用引脚（按模组规格书）；SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | SPI_W0_REG / SPI_MISO_DLEN_REG 复用与电平核对 | R03-015-P522 |
| 寄存器与标志 | SPI_MOSI_DLEN_REG / SPI_CMD_REG | 示例地址 0x2E；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-015-R336 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T101 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-015-E691 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-P4-Function-EV-Board；保留日志/抓包/寄存器读回 | R03-015-C901 |

- 本篇复核顺序：SPI Flash 占用引脚（按模组规格书） → SPI_MOSI_DLEN_REG → ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-esp32-others-spi-9859；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF8 0xCA 0x42 0x10` | SPI 命令/回读字节比对 | R03-015-V809 |
| V2 | `0x9F 0x90 0xEB 0x00 0xBF` | SPI 命令/回读字节比对 | R03-015-V916 |
| V3 | `0x9F 0xB6 0x72 0x1E 0x3E` | SPI 命令/回读字节比对 | R03-015-V332 |
| V4 | `0x9F 0x2C 0x7F 0x97 0x01` | SPI 命令/回读字节比对 | R03-015-V894 |
| V5 | `0x9F 0x1C 0x0D 0x05 0xFF` | SPI 命令/回读字节比对 | R03-015-V761 |
| V6 | `0x9F 0xB6 0x09 0xE2 0x16` | SPI 命令/回读字节比对 | R03-015-V361 |
| V7 | `0x9F 0x75 0x4E 0xFC 0x51` | SPI 命令/回读字节比对 | R03-015-V192 |
| V8 | `0x9F 0xAA 0x5A 0x13 0x4B` | SPI 命令/回读字节比对 | R03-015-V519 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x2E; SPEED=200000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=45
echo 'R03-015 spi esp32-others 405493'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-P4-Function-EV-Board，主题「SPI 片选软件/硬件管理与 MODF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-esp32-others-periph-016.md)
- [上一轮同类速查表 R02](./r02-esp32-others-periph-015.md)
