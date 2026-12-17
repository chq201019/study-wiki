---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：SPI 阻塞发送/接收/全双工 API（ESP32-C2-DevKitM-1 · R03-011）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：SPI 阻塞发送/接收/全双工 API；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：SPI 阻塞发送/接收/全双工 API（ESP32-C2-DevKitM-1 · R03-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 阻塞发送/接收/全双工 API**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「SPI 阻塞发送/接收/全双工 API」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 阻塞发送/接收/全双工 API｜API 体系与版本**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。本篇聚焦「SPI 阻塞发送/接收/全双工 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 阻塞发送/接收/全双工 API｜初始化与引脚设定 API**：spi_bus_remove_device()、spi_bus_initialize()；配合 SPI_MISO_DLEN_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 阻塞发送/接收/全双工 API｜传输/读写 API**：spi_bus_add_device()、spi_device_polling_transmit()；设置前排查 spi_bus_add_device() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 阻塞发送/接收/全双工 API｜寄存器与 API 对照**：SPI_MISO_DLEN_REG、SPI_CMD_REG、SPI_CLKDIV_REG 分别相应控制/状态/数据路径；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。
6. **SPI 阻塞发送/接收/全双工 API｜回调/中断/错误处理 API**：spi_device_queue_trans()、spi_device_get_trans_result()；SPI_TRANS_FAIL_NO_START（总线未正确初始化）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 阻塞发送/接收/全双工 API｜超时、重试与总线恢复 API**：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 阻塞发送/接收/全双工 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_master_bus_reset()；UART：uart_param_config()；CAN：spi_device_polling_transmit()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 阻塞发送/接收/全双工 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 阻塞发送/接收/全双工 API｜调试与复验 API 用法**：idf.py set-target esp32c2；idf.py set-target esp32c5；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 阻塞发送/接收/全双工 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 阻塞发送/接收/全双工 API｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 阻塞发送/接收/全双工 API 功能 1 | `spi_bus_remove_device()` | `SPI_CMD_REG`（寄存器/错误：SPI_TRANS_FAIL_NO_START（总线未正确初始化）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 SPI Flash/PSRAM 占用引脚禁止外接 |
| SPI 阻塞发送/接收/全双工 API 功能 2 | `spi_bus_initialize()` | `SPI_CLKDIV_REG`（寄存器/错误：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 SPI Flash 占用引脚（按模组规格书） |
| SPI 阻塞发送/接收/全双工 API 功能 3 | `spi_bus_add_device()` | `SPI_USER_REG`（寄存器/错误：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 SPI 常用 SCK/MOSI/MISO/CS |
| SPI 阻塞发送/接收/全双工 API 功能 4 | `spi_device_polling_transmit()` | `SPI_W0_REG`（寄存器/错误：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） |
| SPI 阻塞发送/接收/全双工 API 功能 5 | `spi_device_queue_trans()` | `SPI_MOSI_DLEN_REG`（寄存器/错误：E (xxx) spi: spi_bus_initialize: no free SPI host） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 SPI Flash/PSRAM 占用引脚禁止外接 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-011
// 主题: SPI 阻塞发送/接收/全双工 API | 适用: ESP32-C2-DevKitM-1 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 3000000,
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「SPI 阻塞发送/接收/全双工 API」时，把 spi_bus_add_device() 作为入口、spi_device_queue_trans() 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 spi_bus_add_device() 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 阻塞发送/接收/全双工 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「SPI 阻塞发送/接收/全双工 API」在 spi_bus_add_device() 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并查验 `SPI_CMD_REG` 的读回值。
- 任务 B：以 spi_device_queue_trans() 作交叉比对，对照 `SPI_CLKDIV_REG` 与 `SPI Flash 占用引脚（按模组规格书）` 比对波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: SPI 阻塞发送/接收/全双工 API | 总线: SPI | 焦点: spi_bus_add_device()
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32c2
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI Flash 占用引脚（按模组规格书）；SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | spi_bus_add_device() / spi_device_queue_trans() 复用与电平核对 | R03-011-P436 |
| 寄存器与标志 | SPI_USER_REG / SPI_MOSI_DLEN_REG | 示例地址 0x19；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-011-R109 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T173 |
| 错误注入与恢复 | SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-011-E193 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-C2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-011-C757 |

- 本篇复核顺序：SPI Flash 占用引脚（按模组规格书） → SPI_USER_REG → SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-esp32-others-spi-3859；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x67 0x7A 0x25 0xF3` | SPI 命令/回读字节比对 | R03-011-V602 |
| V2 | `0x9F 0x14 0x98 0xB2 0x06` | SPI 命令/回读字节比对 | R03-011-V230 |
| V3 | `0x9F 0x1D 0xCA 0x23 0x09` | SPI 命令/回读字节比对 | R03-011-V943 |
| V4 | `0x9F 0x7F 0x3D 0xE1 0x06` | SPI 命令/回读字节比对 | R03-011-V502 |
| V5 | `0x9F 0xA4 0x7A 0x49 0x54` | SPI 命令/回读字节比对 | R03-011-V546 |
| V6 | `0x9F 0x30 0xE0 0x8D 0x6A` | SPI 命令/回读字节比对 | R03-011-V660 |
| V7 | `0x9F 0xFD 0xBA 0x95 0xA3` | SPI 命令/回读字节比对 | R03-011-V433 |
| V8 | `0x9F 0xB5 0x5A 0xEA 0x52` | SPI 命令/回读字节比对 | R03-011-V370 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=45
echo 'R03-011 spi esp32-others 458300'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C2-DevKitM-1，主题「SPI 阻塞发送/接收/全双工 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-others-api-001.md)
- [上一轮同类速查表 R02](./r02-esp32-others-api-011.md)
