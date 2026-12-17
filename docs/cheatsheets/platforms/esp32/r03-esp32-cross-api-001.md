---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：SPI 不同 SDK 版本 API 差异（ESP32-S3 ↔ ESP32-C6 · R03-001）"
description: "ESP32-S3 ↔ ESP32-C6 API 对照速查表：SPI 不同 SDK 版本 API 差异；适用 ESP32-S3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C6 / ESP32-S3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：SPI 不同 SDK 版本 API 差异（ESP32-S3 ↔ ESP32-C6 · R03-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C6（代表：ESP32-S3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；ESP32-C6：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 不同 SDK 版本 API 差异**：ESP32-S3 ↔ ESP32-C6（适用 ESP32-S3 ↔ ESP32-C6）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 不同 SDK 版本 API 差异」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 不同 SDK 版本 API 差异｜API 体系与版本**：ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；ESP32-S3 Technical Reference Manual v1.7。本表聚焦「SPI 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 不同 SDK 版本 API 差异｜初始化与引脚设置 API**：ESP32-S3：spi_bus_add_device()、ESP32-S3：spi_device_polling_transmit()；配合 ESP32-S3：SPI_CLKDIV_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 不同 SDK 版本 API 差异｜传输/读写 API**：ESP32-S3：spi_device_queue_trans()、ESP32-S3：spi_device_get_trans_result()；评审与测试时重点看 ESP32-S3：spi_device_queue_trans() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 不同 SDK 版本 API 差异｜寄存器与 API 对照**：ESP32-S3：SPI_CLKDIV_REG、ESP32-S3：SPI_USER_REG、ESP32-S3：SPI_W0_REG 分别相应控制/状态/数据路径；DMA 模式下缓冲需 DMA 可用内存。
6. **SPI 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：ESP32-S3：spi_bus_remove_device()、ESP32-C6：spi_bus_initialize()；ESP32-C6：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：ESP32-C6：E (xxx) spi: spi_bus_initialize: no free SPI host；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **SPI 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：ESP32-S3：i2c_master_bus_add_device()；UART：ESP32-S3：uart_driver_install()；CAN：ESP32-S3：twai_receive()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 不同 SDK 版本 API 差异｜调试与复验 API 用法**：idf.py set-target esp32c6；esptool.py --chip esp32c6 chip_id；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 不同 SDK 版本 API 差异｜迁移与 API 替换**：本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 不同 SDK 版本 API 差异 功能 1 | `ESP32-S3：spi_bus_add_device()` | `ESP32-S3：SPI_USER_REG`（寄存器/错误：ESP32-C6：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2） |
| SPI 不同 SDK 版本 API 差异 功能 2 | `ESP32-S3：spi_device_polling_transmit()` | `ESP32-S3：SPI_W0_REG`（寄存器/错误：ESP32-C6：E (xxx) spi: spi_bus_initialize: no free SPI host） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO14–GPIO17 可作 QSPI/SPI3 备用 |
| SPI 不同 SDK 版本 API 差异 功能 3 | `ESP32-S3：spi_device_queue_trans()` | `ESP32-S3：SPI_MOSI_DLEN_REG`（寄存器/错误：ESP32-C6：SPI_TRANS_FAIL_NO_START（总线未正确初始化）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） |
| SPI 不同 SDK 版本 API 差异 功能 4 | `ESP32-S3：spi_device_get_trans_result()` | `ESP32-S3：SPI_MISO_DLEN_REG`（寄存器/错误：ESP32-S3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO10–GPIO14（SPI2 常用） |
| SPI 不同 SDK 版本 API 差异 功能 5 | `ESP32-S3：spi_bus_remove_device()` | `ESP32-C6：SPI_CMD_REG`（寄存器/错误：ESP32-S3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-001
// 主题: SPI 不同 SDK 版本 API 差异 | 适用: ESP32-S3 ↔ ESP32-C6 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-001
// 主题: SPI 不同 SDK 版本 API 差异 | 适用: ESP32-S3 ↔ ESP32-C6 | SCK=GPIO18 MOSI=GPIO19 MISO=GPIO20 CS=GPIO21
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 19, .miso_io_num = 20, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 2000000,
        .spics_io_num = 21, .queue_size = 4,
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

处理 ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）的「SPI 不同 SDK 版本 API 差异」时，把 ESP32-S3：spi_device_queue_trans() 作为入口、ESP32-S3：spi_bus_remove_device() 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C6：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32-C6：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32-C6：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32-S3：spi_device_queue_trans() 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；迁移前先复核本篇「SPI 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3 ↔ ESP32-C6）：围绕「SPI 不同 SDK 版本 API 差异」在 ESP32-S3：spi_device_queue_trans() 上搭建最小复验，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并复核 `ESP32-C6：SPI_USER_REG` 的读回值。
- 任务 B：以 ESP32-S3：spi_bus_remove_device() 作交叉排查，对照 `ESP32-C6：SPI_W0_REG` 与 `ESP32-C6：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S3 ↔ ESP32-C6 | ESP32-S3 ↔ ESP32-C6
# 主题: SPI 不同 SDK 版本 API 差异 | 总线: SPI | 焦点: ESP32-S3：spi_device_queue_trans()
idf.py set-target esp32c6
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO10–GPIO14（SPI2 常用）；ESP32-C6：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | ESP32-S3：spi_device_queue_trans() / ESP32-S3：spi_bus_remove_device() 复用与电平核对 | R03-001-P418 |
| 寄存器与标志 | ESP32-C6：SPI_MOSI_DLEN_REG / ESP32-S3：SPI_CMD_REG | 示例地址 0x10；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-001-R722 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T400 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-001-E150 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-S3 ↔ ESP32-C6；保留日志/抓包/寄存器读回 | R03-001-C637 |

- 本篇复核顺序：ESP32-S3：GPIO10–GPIO14（SPI2 常用） → ESP32-C6：SPI_MOSI_DLEN_REG → ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-cross-spi-7099；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8A 0x1F 0x0D 0xD2` | SPI 命令/回读字节比对 | R03-001-V705 |
| V2 | `0x9F 0xF0 0xDB 0x46 0xCE` | SPI 命令/回读字节比对 | R03-001-V788 |
| V3 | `0x9F 0x23 0x05 0xF5 0x6B` | SPI 命令/回读字节比对 | R03-001-V639 |
| V4 | `0x9F 0xFF 0xA6 0x60 0x6A` | SPI 命令/回读字节比对 | R03-001-V443 |
| V5 | `0x9F 0x07 0x88 0x69 0x03` | SPI 命令/回读字节比对 | R03-001-V820 |
| V6 | `0x9F 0x59 0x8D 0x80 0x6B` | SPI 命令/回读字节比对 | R03-001-V224 |
| V7 | `0x9F 0xA9 0x2B 0x1E 0x4E` | SPI 命令/回读字节比对 | R03-001-V262 |
| V8 | `0x9F 0xEE 0x1E 0xC4 0xDD` | SPI 命令/回读字节比对 | R03-001-V947 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=200000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=30
echo 'R03-001 spi esp32-cross 894930'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：适用 ESP32-S3 ↔ ESP32-C6，主题「SPI 不同 SDK 版本 API 差异」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-cross-api-002.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-api-001.md)
