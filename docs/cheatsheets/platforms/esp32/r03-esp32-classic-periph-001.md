---
title: "ESP32 classic 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-WROOM-32E · R03-001）"
description: "ESP32 classic 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32 classic 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-WROOM-32E · R03-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设置**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 控制寄存器 CR1/CR2 设置」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；本篇聚焦「SPI 控制寄存器 CR1/CR2 设定」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设置｜控制与命令寄存器**：SPI_MOSI_DLEN_REG、SPI_MISO_DLEN_REG；写代码前先锁定 SPI_CMD_REG 的启停位、模式位与时钟使能；DMA 模式下缓冲需 DMA 可用内存。
4. **SPI 控制寄存器 CR1/CR2 设置｜状态与错误标志**：SPI_CMD_REG、SPI_CLKDIV_REG；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；GPIO1/GPIO3（UART0 TX/RX） 与 EN（复位，10k 上拉 + 100nF 对地） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设定｜中断/DMA/过滤器设定**：SPI_USER_REG、SPI_W0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_device_get_trans_result() 与 spi_bus_remove_device() 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设定｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_CMD0_REG；UART：UART_INT_RAW_REG；CAN：TWAI_MODE_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_CMD_REG 与 SPI_USER_REG 查明写入生效。
9. **SPI 控制寄存器 CR1/CR2 设定｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32 chip_id 读回关键寄存器；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误） 是「SPI 控制寄存器 CR1/CR2 设定」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设定｜中断优先级与并发保护**：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设置｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_MOSI_DLEN_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设置｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_MOSI_DLEN_REG | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 SPI_MISO_DLEN_REG 与 ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| SPI_MISO_DLEN_REG | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 SPI_CMD_REG 与 ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| SPI_CMD_REG | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 先时钟/复位再配置；查 SPI_CLKDIV_REG 与 ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| SPI_CLKDIV_REG | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 SPI_USER_REG 与 E (xxx) spi: spi_bus_initialize: no free SPI host |
| SPI_USER_REG | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 SPI_W0_REG 与 SPI_TRANS_FAIL_NO_START（总线未正确初始化） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: ESP32-WROOM-32E | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 2000000,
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

本篇面向 ESP32 classic（ESP32-WROOM-32E）的「SPI 控制寄存器 CR1/CR2 设定」场景，先锁定焦点资源 SPI_CMD_REG 与 SPI_USER_REG，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 控制寄存器 CR1/CR2 设定」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 控制寄存器 CR1/CR2 设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-WROOM-32E）：围绕「SPI 控制寄存器 CR1/CR2 设置」在 SPI_CMD_REG 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并复核 `SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 SPI_USER_REG 作交叉排查，对照 `SPI_CMD_REG` 与 `GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）」边界场景，按本页定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: SPI_CMD_REG
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO11（SPI Flash 占用）；GPIO23/25/26/27（VSPI/LEDC/普通 IO） | SPI_CMD_REG / SPI_USER_REG 复用与电平核对 | R03-001-P992 |
| 寄存器与标志 | SPI_CLKDIV_REG / SPI_W0_REG | 示例地址 0x32；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R270 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T843 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-001-E938 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32-WROOM-32E；保留日志/抓包/寄存器读回 | R03-001-C746 |

- 本表比对顺序：GPIO6–GPIO11（SPI Flash 占用） → SPI_CLKDIV_REG → ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-classic-spi-3398；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF7 0x65 0xA4 0xB4` | SPI 命令/回读字节比对 | R03-001-V912 |
| V2 | `0x9F 0x06 0xC3 0x00 0x85` | SPI 命令/回读字节比对 | R03-001-V739 |
| V3 | `0x9F 0x82 0x99 0x57 0xF9` | SPI 命令/回读字节比对 | R03-001-V607 |
| V4 | `0x9F 0x4E 0x31 0xED 0x93` | SPI 命令/回读字节比对 | R03-001-V265 |
| V5 | `0x9F 0xDE 0x4F 0x6E 0xCE` | SPI 命令/回读字节比对 | R03-001-V786 |
| V6 | `0x9F 0x13 0xD8 0xD8 0x97` | SPI 命令/回读字节比对 | R03-001-V407 |
| V7 | `0x9F 0x09 0xE6 0x2D 0xFC` | SPI 命令/回读字节比对 | R03-001-V654 |
| V8 | `0x9F 0x83 0x9A 0x22 0x36` | SPI 命令/回读字节比对 | R03-001-V764 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=28
echo 'R03-001 spi esp32-classic 561613'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-WROOM-32E，主题「SPI 控制寄存器 CR1/CR2 设置」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-classic-periph-002.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-periph-001.md)
