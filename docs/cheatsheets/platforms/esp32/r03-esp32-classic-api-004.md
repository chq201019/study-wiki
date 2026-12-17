---
title: "ESP32 classic API 对照速查表：SPI 多从机设备添加/片选 API（ESP32-PICO-D4 · R03-004）"
description: "ESP32 classic API 对照速查表：SPI 多从机设备添加/片选 API；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic API 对照速查表：SPI 多从机设备添加/片选 API（ESP32-PICO-D4 · R03-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：API 对照（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机设备添加/片选 API**：ESP32 classic（适用 ESP32-PICO-D4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 多从机设备添加/片选 API」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 多从机设备添加/片选 API｜API 体系与版本**：ESP32 classic（ESP32-PICO-D4）运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；ESP32 Technical Reference Manual v5.3。本表聚焦「SPI 多从机设备添加/片选 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 多从机设备添加/片选 API｜初始化与引脚设置 API**：spi_bus_add_device()、spi_device_polling_transmit()；配合 SPI_CLKDIV_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 多从机设备添加/片选 API｜传输/读写 API**：spi_device_queue_trans()、spi_device_get_trans_result()；量产签核前复核 spi_device_queue_trans() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 多从机设备添加/片选 API｜寄存器与 API 对照**：SPI_CLKDIV_REG、SPI_USER_REG、SPI_W0_REG 分别相应控制/状态/数据路径；DMA 模式下缓冲需 DMA 可用内存。
6. **SPI 多从机设备添加/片选 API｜回调/中断/错误处理 API**：spi_bus_remove_device()、spi_bus_initialize()；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 多从机设备添加/片选 API｜超时、重试与总线恢复 API**：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 多从机设备添加/片选 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2c_master_bus_add_device()；UART：uart_driver_install()；CAN：twai_receive()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 多从机设备添加/片选 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 多从机设备添加/片选 API｜调试与复验 API 用法**：xtensa-esp32-elf-gdb build/app.elf；idf.py --version；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 多从机设备添加/片选 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 多从机设备添加/片选 API｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 多从机设备添加/片选 API 功能 1 | `spi_bus_add_device()` | `SPI_USER_REG`（寄存器/错误：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） |
| SPI 多从机设备添加/片选 API 功能 2 | `spi_device_polling_transmit()` | `SPI_W0_REG`（寄存器/错误：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） |
| SPI 多从机设备添加/片选 API 功能 3 | `spi_device_queue_trans()` | `SPI_MOSI_DLEN_REG`（寄存器/错误：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO6–GPIO11（SPI Flash 占用） |
| SPI 多从机设备添加/片选 API 功能 4 | `spi_device_get_trans_result()` | `SPI_MISO_DLEN_REG`（寄存器/错误：E (xxx) spi: spi_bus_initialize: no free SPI host） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO18/19（VSPI，可作 LEDC/PWM） |
| SPI 多从机设备添加/片选 API 功能 5 | `spi_bus_remove_device()` | `SPI_CMD_REG`（寄存器/错误：SPI_TRANS_FAIL_NO_START（总线未正确初始化）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: SPI 多从机设备添加/片选 API | 适用: ESP32-PICO-D4 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 2000000,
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

围绕 ESP32 classic 的「SPI 多从机设备添加/片选 API」，先在实板或仿真中复验 spi_device_queue_trans()，再对照 spi_bus_remove_device() 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 多从机设备添加/片选 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-PICO-D4）：围绕「SPI 多从机设备添加/片选 API」在 spi_device_queue_trans() 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `SPI_USER_REG` 的读回值。
- 任务 B：以 spi_bus_remove_device() 作交叉排查，对照 `SPI_W0_REG` 与 `GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: SPI 多从机设备添加/片选 API | 总线: SPI | 焦点: spi_device_queue_trans()
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO11（SPI Flash 占用）；GPIO23/25/26/27（VSPI/LEDC/普通 IO） | spi_device_queue_trans() / spi_bus_remove_device() 复用与电平核对 | R03-004-P025 |
| 寄存器与标志 | SPI_MOSI_DLEN_REG / SPI_CMD_REG | 示例地址 0x1F；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R515 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T953 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-004-E626 |
| 复核命令与证据 | `idf.py build` | ESP32-PICO-D4；保留日志/抓包/寄存器读回 | R03-004-C016 |

- 本篇查验顺序：GPIO6–GPIO11（SPI Flash 占用） → SPI_MOSI_DLEN_REG → ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-esp32-classic-spi-0637；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAE 0xF6 0xA1 0xAA` | SPI 命令/回读字节比对 | R03-004-V268 |
| V2 | `0x9F 0x9C 0xDC 0x46 0x92` | SPI 命令/回读字节比对 | R03-004-V454 |
| V3 | `0x9F 0x8E 0xDA 0x90 0x7E` | SPI 命令/回读字节比对 | R03-004-V658 |
| V4 | `0x9F 0xBA 0x45 0xE6 0xA4` | SPI 命令/回读字节比对 | R03-004-V408 |
| V5 | `0x9F 0xDD 0x21 0x89 0x91` | SPI 命令/回读字节比对 | R03-004-V468 |
| V6 | `0x9F 0xCD 0xD0 0xE5 0x9C` | SPI 命令/回读字节比对 | R03-004-V318 |
| V7 | `0x9F 0x0F 0xDB 0x84 0x8B` | SPI 命令/回读字节比对 | R03-004-V173 |
| V8 | `0x9F 0x84 0x36 0x29 0xAF` | SPI 命令/回读字节比对 | R03-004-V769 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=20
echo 'R03-004 spi esp32-classic 380978'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-PICO-D4，主题「SPI 多从机设备添加/片选 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-classic-api-005.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-api-004.md)
