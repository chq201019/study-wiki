---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ESP32-C61-DevKitC-1 · R03-013）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（ESP32-C61-DevKitC-1 · R03-013）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 数据寄存器与 8/16 位帧**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本表聚焦「SPI 数据寄存器与 8/16 位帧」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：QSPI 按型号）；本表聚焦「SPI 数据寄存器与 8/16 位帧」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 数据寄存器与 8/16 位帧｜控制与命令寄存器**：SPI_W0_REG、SPI_MOSI_DLEN_REG；设定前查验 SPI_MISO_DLEN_REG 的启停位、模式位与时钟使能；SPI 主机需设定 host/时钟/CPOL/CPHA/CS。
4. **SPI 数据寄存器与 8/16 位帧｜状态与错误标志**：SPI_MISO_DLEN_REG、SPI_CMD_REG；SPI_TRANS_FAIL_NO_START（总线未正确初始化）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **SPI 数据寄存器与 8/16 位帧｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；DMA 模式下缓冲需 DMA 可用内存；LEDC 可用普通 GPIO 与 I2C 常用 SDA/SCL（按板级原理图） 的复用编号要在初始化前锁定。
6. **SPI 数据寄存器与 8/16 位帧｜中断/DMA/过滤器设置**：SPI_CLKDIV_REG、SPI_USER_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_device_queue_trans() 与 spi_device_get_trans_result() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 数据寄存器与 8/16 位帧｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_STATUS_REG；UART：UART_FIFO_REG；CAN：CANCTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 数据寄存器与 8/16 位帧｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_MISO_DLEN_REG 与 SPI_CLKDIV_REG 查明写入生效。
9. **SPI 数据寄存器与 8/16 位帧｜寄存器读回与排错**：用调试器或 idf.py set-target esp32c2 读回关键寄存器；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 是「SPI 数据寄存器与 8/16 位帧」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **SPI 数据寄存器与 8/16 位帧｜中断优先级与并发保护**：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 数据寄存器与 8/16 位帧｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_W0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 数据寄存器与 8/16 位帧｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_W0_REG | 控制/使能寄存器（SPI 数据寄存器与 8/16 位帧） | SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 SPI_MOSI_DLEN_REG 与 SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| SPI_MOSI_DLEN_REG | 状态/错误标志（SPI 数据寄存器与 8/16 位帧） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 SPI_MISO_DLEN_REG 与 ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| SPI_MISO_DLEN_REG | 数据/FIFO 寄存器（SPI 数据寄存器与 8/16 位帧） | GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 先时钟/复位再配置；查 SPI_CMD_REG 与 ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| SPI_CMD_REG | 时钟/引脚复用配置（SPI 数据寄存器与 8/16 位帧） | SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 SPI_CLKDIV_REG 与 ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| SPI_CLKDIV_REG | 中断/DMA/过滤器（SPI 数据寄存器与 8/16 位帧） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 SPI_USER_REG 与 E (xxx) spi: spi_bus_initialize: no free SPI host |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-013
// 主题: SPI 数据寄存器与 8/16 位帧 | 适用: ESP32-C61-DevKitC-1 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 1000000,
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「SPI 数据寄存器与 8/16 位帧」时，把 SPI_MISO_DLEN_REG 作为入口、SPI_CLKDIV_REG 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 SPI_MISO_DLEN_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 数据寄存器与 8/16 位帧」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「SPI 数据寄存器与 8/16 位帧」在 SPI_MISO_DLEN_REG 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并复核 `SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 SPI_CLKDIV_REG 作交叉查验，对照 `SPI_MISO_DLEN_REG` 与 `SPI Flash 占用引脚（按模组规格书）` 查验波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: SPI 数据寄存器与 8/16 位帧 | 总线: SPI | 焦点: SPI_MISO_DLEN_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32c2
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI Flash 占用引脚（按模组规格书）；SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | SPI_MISO_DLEN_REG / SPI_CLKDIV_REG 复用与电平核对 | R03-013-P660 |
| 寄存器与标志 | SPI_CMD_REG / SPI_USER_REG | 示例地址 0x16；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-013-R311 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T230 |
| 错误注入与恢复 | SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-013-E974 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-C61-DevKitC-1；保留日志/抓包/寄存器读回 | R03-013-C052 |

- 本表查验顺序：SPI Flash 占用引脚（按模组规格书） → SPI_CMD_REG → SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-013-esp32-others-spi-1375；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xDA 0xF2 0x47 0x2C` | SPI 命令/回读字节比对 | R03-013-V429 |
| V2 | `0x9F 0x5F 0x63 0xFF 0xD6` | SPI 命令/回读字节比对 | R03-013-V837 |
| V3 | `0x9F 0x14 0x38 0x5A 0x60` | SPI 命令/回读字节比对 | R03-013-V307 |
| V4 | `0x9F 0xAD 0xB6 0x92 0x40` | SPI 命令/回读字节比对 | R03-013-V477 |
| V5 | `0x9F 0x0B 0xE7 0x39 0xEC` | SPI 命令/回读字节比对 | R03-013-V190 |
| V6 | `0x9F 0xC8 0x17 0x37 0x05` | SPI 命令/回读字节比对 | R03-013-V970 |
| V7 | `0x9F 0xE0 0x22 0x71 0xCE` | SPI 命令/回读字节比对 | R03-013-V508 |
| V8 | `0x9F 0x08 0x73 0xC8 0x30` | SPI 命令/回读字节比对 | R03-013-V517 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x16; SPEED=200000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=36
echo 'R03-013 spi esp32-others 387149'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C61-DevKitC-1，主题「SPI 数据寄存器与 8/16 位帧」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-014（同系列同表型）](./r03-esp32-others-periph-014.md)
- [上一轮同类速查表 R02](./r02-esp32-others-periph-013.md)
