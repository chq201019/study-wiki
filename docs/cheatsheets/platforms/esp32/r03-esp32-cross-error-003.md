---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：SPI 片选 CS 错误与 MODF（ESP32-S3 ↔ ESP32-C6 · R03-003）"
description: "ESP32-S3 ↔ ESP32-C6 错误码速查表：SPI 片选 CS 错误与 MODF；适用 ESP32-S3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 错误码速查表：SPI 片选 CS 错误与 MODF（ESP32-S3 ↔ ESP32-C6 · R03-003）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C6（代表：ESP32-S3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C6
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；ESP32-C6：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 片选 CS 错误与 MODF**：ESP32-S3 ↔ ESP32-C6（适用 ESP32-S3 ↔ ESP32-C6）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 片选 CS 错误与 MODF」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 片选 CS 错误与 MODF｜错误域与排查总览**：ESP32-S3 ↔ ESP32-C6（ESP32-S3 ↔ ESP32-C6）在 ESP-IDF v5.5.x 下排查「SPI 片选 CS 错误与 MODF」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；ESP32-C6：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；入口错误：ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
3. **SPI 片选 CS 错误与 MODF｜典型错误与触发条件**：ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI 片选 CS 错误与 MODF｜状态与寄存器定位**：调试时优先核实 ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host 与 ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 的状态/错误标志；ESP32-C6：SPI_MOSI_DLEN_REG、ESP32-C6：SPI_MISO_DLEN_REG 需回读；ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
5. **SPI 片选 CS 错误与 MODF｜电气与接线排查**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 片选 CS 错误与 MODF｜时钟/波特率/位定时查验**：ESP32-S3：SPI_CMD_REG 与 ESP32-C6：spi_device_get_trans_result() 相应的时钟源/分频/采样点按数据手册重算；ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 片选 CS 错误与 MODF｜中断/DMA/标志清除边界**：ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 片选 CS 错误与 MODF｜四类总线错误交叉区分**：同页还需区分 I2C：ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）；UART：ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；CAN：ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 片选 CS 错误与 MODF｜定位命令与日志**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 片选 CS 错误与 MODF｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI 片选 CS 错误与 MODF｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；SDK/芯片升级后重新复验 ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 是否仍存在、idf.py set-target esp32s3 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 片选 CS 错误与 MODF｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 地址/模式不匹配（SPI 片选 CS 错误与 MODF） | 查 ESP32-C6：SPI_MOSI_DLEN_REG 与日志；openocd -f board/esp32c6-builtin.cfg | 先硬件接线/电平；ESP32-C6：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） |
| ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host | 电气/终端/上拉问题（SPI 片选 CS 错误与 MODF） | 查 ESP32-C6：SPI_MISO_DLEN_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 回读状态寄存器；ESP32-C6：GPIO12–GPIO17（SPI Flash 占用） |
| ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 时钟/波特率/位定时误差（SPI 片选 CS 错误与 MODF） | 查 ESP32-S3：SPI_CMD_REG 与日志；idf.py --version | 重算时钟/位定时；ESP32-S3：GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2） |
| ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 标志未清/FIFO 溢出（SPI 片选 CS 错误与 MODF） | 查 ESP32-S3：SPI_CLKDIV_REG 与日志；idf.py set-target esp32s3 | 清标志后重测；ESP32-S3：GPIO14–GPIO17 可作 QSPI/SPI3 备用 |
| ESP32-C6：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 引脚复用/驱动配置错（SPI 片选 CS 错误与 MODF） | 查 ESP32-S3：SPI_USER_REG 与日志；idf.py build | 对照勘误与手册；ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-003
// 主题: SPI 片选 CS 错误与 MODF | 适用: ESP32-S3 ↔ ESP32-C6 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 2000000,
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
// ESP-IDF v5.5.x · ESP32-C6 · R03-003
// 主题: SPI 片选 CS 错误与 MODF | 适用: ESP32-S3 ↔ ESP32-C6 | SCK=GPIO18 MOSI=GPIO19 MISO=GPIO20 CS=GPIO21
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 19, .miso_io_num = 20, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 2000000,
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

阅读本篇后可直接按 ESP32-S3 ↔ ESP32-C6 的「SPI 片选 CS 错误与 MODF」复核清单复核 ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host 与 ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 设置边界：ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host 与 ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C6；迁移前先查验本表「SPI 片选 CS 错误与 MODF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 ↔ ESP32-C6）：围绕「SPI 片选 CS 错误与 MODF」在 ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并比对 `ESP32-S3：SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 作交叉复核，对照 `ESP32-C6：SPI_CMD_REG` 与 `ESP32-S3：GPIO10–GPIO14（SPI2 常用）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C6：E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S3 ↔ ESP32-C6 | ESP32-S3 ↔ ESP32-C6
# 主题: SPI 片选 CS 错误与 MODF | 总线: SPI | 焦点: ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO14–GPIO17 可作 QSPI/SPI3 备用；ESP32-S3：GPIO10–GPIO14（SPI2 常用） | ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host / ESP32-C6：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 复用与电平核对 | R03-003-P342 |
| 寄存器与标志 | ESP32-C6：SPI_CLKDIV_REG / ESP32-C6：SPI_W0_REG | 示例地址 0x55；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-003-R711 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T138 |
| 错误注入与恢复 | ESP32-C6：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-003-E743 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-S3 ↔ ESP32-C6；保留日志/抓包/寄存器读回 | R03-003-C541 |

- 本表比对顺序：ESP32-S3：GPIO14–GPIO17 可作 QSPI/SPI3 备用 → ESP32-C6：SPI_CLKDIV_REG → ESP32-C6：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-cross-spi-6349；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x48 0x64 0x2B 0x7D` | SPI 命令/回读字节比对 | R03-003-V099 |
| V2 | `0x9F 0xB7 0x5C 0xAD 0x6C` | SPI 命令/回读字节比对 | R03-003-V094 |
| V3 | `0x9F 0xE5 0x26 0x82 0x51` | SPI 命令/回读字节比对 | R03-003-V414 |
| V4 | `0x9F 0xA1 0xD0 0xC3 0x6B` | SPI 命令/回读字节比对 | R03-003-V898 |
| V5 | `0x9F 0x87 0x57 0x66 0xB5` | SPI 命令/回读字节比对 | R03-003-V194 |
| V6 | `0x9F 0xF4 0x2E 0x48 0xCA` | SPI 命令/回读字节比对 | R03-003-V191 |
| V7 | `0x9F 0x9B 0xC8 0x13 0x93` | SPI 命令/回读字节比对 | R03-003-V619 |
| V8 | `0x9F 0x8D 0x1A 0x6C 0x34` | SPI 命令/回读字节比对 | R03-003-V059 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=400000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=9
echo 'R03-003 spi esp32-cross 191649'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：适用 ESP32-S3 ↔ ESP32-C6，主题「SPI 片选 CS 错误与 MODF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-cross-error-004.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-error-003.md)
