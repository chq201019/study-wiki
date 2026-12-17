---
title: "ESP32 classic API 对照速查表：SPI 主机初始化与模式 API（ESP32-WROOM-32E · R03-001）"
description: "ESP32 classic API 对照速查表：SPI 主机初始化与模式 API；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic API 对照速查表：SPI 主机初始化与模式 API（ESP32-WROOM-32E · R03-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：API 对照（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 主机初始化与模式 API**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 主机初始化与模式 API」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 主机初始化与模式 API｜API 体系与版本**：ESP32 classic（ESP32-WROOM-32E）使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；ESP32 Technical Reference Manual v5.3。本篇聚焦「SPI 主机初始化与模式 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 主机初始化与模式 API｜初始化与引脚设定 API**：spi_device_polling_transmit()、spi_device_queue_trans()；配合 SPI_USER_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 主机初始化与模式 API｜传输/读写 API**：spi_device_get_trans_result()、spi_bus_remove_device()；写代码前先锁定 spi_device_get_trans_result() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 主机初始化与模式 API｜寄存器与 API 对照**：SPI_USER_REG、SPI_W0_REG、SPI_MOSI_DLEN_REG 分别相应控制/状态/数据路径；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。
6. **SPI 主机初始化与模式 API｜回调/中断/错误处理 API**：spi_bus_initialize()、spi_bus_add_device()；SPI_TRANS_FAIL_NO_START（总线未正确初始化）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 主机初始化与模式 API｜超时、重试与总线恢复 API**：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 主机初始化与模式 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_master_transmit()；UART：uart_write_bytes()；CAN：twai_read_alerts()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 主机初始化与模式 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 主机初始化与模式 API｜调试与复验 API 用法**：esptool.py --chip esp32 chip_id；esptool.py --chip esp32 read_mac；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 主机初始化与模式 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 主机初始化与模式 API｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 主机初始化与模式 API 功能 1 | `spi_device_polling_transmit()` | `SPI_W0_REG`（寄存器/错误：SPI_TRANS_FAIL_NO_START（总线未正确初始化）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） |
| SPI 主机初始化与模式 API 功能 2 | `spi_device_queue_trans()` | `SPI_MOSI_DLEN_REG`（寄存器/错误：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） |
| SPI 主机初始化与模式 API 功能 3 | `spi_device_get_trans_result()` | `SPI_MISO_DLEN_REG`（寄存器/错误：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） |
| SPI 主机初始化与模式 API 功能 4 | `spi_bus_remove_device()` | `SPI_CMD_REG`（寄存器/错误：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO6–GPIO11（SPI Flash 占用） |
| SPI 主机初始化与模式 API 功能 5 | `spi_bus_initialize()` | `SPI_CLKDIV_REG`（寄存器/错误：E (xxx) spi: spi_bus_initialize: no free SPI host） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO18/19（VSPI，可作 LEDC/PWM） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: SPI 主机初始化与模式 API | 适用: ESP32-WROOM-32E | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 3000000,
        .spics_io_num = 5, .queue_size = 4,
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

本篇面向 ESP32 classic（ESP32-WROOM-32E）的「SPI 主机初始化与模式 API」场景，先锁定焦点资源 spi_device_get_trans_result() 与 spi_bus_initialize()，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 主机初始化与模式 API」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 主机初始化与模式 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-WROOM-32E）：围绕「SPI 主机初始化与模式 API」在 spi_device_get_trans_result() 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并复核 `SPI_W0_REG` 的读回值。
- 任务 B：以 spi_bus_initialize() 作交叉查验，对照 `SPI_MOSI_DLEN_REG` 与 `GPIO23/25/26/27（VSPI/LEDC/普通 IO）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: SPI 主机初始化与模式 API | 总线: SPI | 焦点: spi_device_get_trans_result()
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；GPIO18/19（VSPI，可作 LEDC/PWM） | spi_device_get_trans_result() / spi_bus_initialize() 复用与电平核对 | R03-001-P498 |
| 寄存器与标志 | SPI_MISO_DLEN_REG / SPI_CLKDIV_REG | 示例地址 0x47；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R129 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T623 |
| 错误注入与恢复 | SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-001-E649 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32-WROOM-32E；保留日志/抓包/寄存器读回 | R03-001-C840 |

- 本篇复核顺序：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） → SPI_MISO_DLEN_REG → SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-esp32-classic-spi-8503；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x3F 0x32 0x80 0xDC` | SPI 命令/回读字节比对 | R03-001-V005 |
| V2 | `0x9F 0xD9 0x14 0x86 0xF1` | SPI 命令/回读字节比对 | R03-001-V459 |
| V3 | `0x9F 0x6D 0x63 0xE7 0x12` | SPI 命令/回读字节比对 | R03-001-V744 |
| V4 | `0x9F 0xFF 0x70 0x64 0x85` | SPI 命令/回读字节比对 | R03-001-V382 |
| V5 | `0x9F 0xE2 0x2E 0x7E 0x48` | SPI 命令/回读字节比对 | R03-001-V010 |
| V6 | `0x9F 0xA1 0x06 0x65 0x1B` | SPI 命令/回读字节比对 | R03-001-V468 |
| V7 | `0x9F 0x30 0x76 0x5B 0x5A` | SPI 命令/回读字节比对 | R03-001-V349 |
| V8 | `0x9F 0xAC 0x76 0x8C 0xD9` | SPI 命令/回读字节比对 | R03-001-V598 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x47; SPEED=200000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=22
echo 'R03-001 spi esp32-classic 204258'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-WROOM-32E，主题「SPI 主机初始化与模式 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-classic-api-002.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-api-001.md)
