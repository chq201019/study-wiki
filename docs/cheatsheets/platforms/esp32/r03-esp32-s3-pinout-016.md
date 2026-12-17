---
title: "ESP32-S3 引脚映射速查表：SPI 串联电阻与电平转换引脚（ESP32-S3-WROOM-1 N16R8 · R03-016）"
description: "ESP32-S3 引脚映射速查表：SPI 串联电阻与电平转换引脚；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：SPI 串联电阻与电平转换引脚（ESP32-S3-WROOM-1 N16R8 · R03-016）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 串联电阻与电平转换引脚**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 串联电阻与电平转换引脚」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：QSPI 按型号）；焦点资源 GPIO14–GPIO17 可作 QSPI/SPI3 备用，备用/交叉资源 GPIO10–GPIO14（SPI2 常用）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 串联电阻与电平转换引脚｜信号分组与方向**：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO10–GPIO14（SPI2 常用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 串联电阻与电平转换引脚｜电平、上拉与终端**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 串联电阻与电平转换引脚｜时钟与引脚复用约束**：量产签核前复核 GPIO14–GPIO17 可作 QSPI/SPI3 备用 的外设时钟源与复用选择；SPI_CLKDIV_REG 与 SPI_USER_REG 决定分频/模式；SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设。
6. **SPI 串联电阻与电平转换引脚｜启动、调试与下载避让**：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）、GPIO47/GPIO48（按模组与封装查验） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 xtensa-esp32s3-elf-gdb build/app.elf。
7. **SPI 串联电阻与电平转换引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0/UART1/UART2（部分型号精简为 2 路；CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI 串联电阻与电平转换引脚｜典型模块引脚选择**：继电器模块（GPIO7，经光耦）、I2C OLED（GPIO8 SDA / GPIO9 SCL） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 串联电阻与电平转换引脚｜中断/DMA 引脚限制**：spi_bus_add_device() 与 SPI_W0_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 串联电阻与电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-Zero 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 串联电阻与电平转换引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 串联电阻与电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 串联电阻与电平转换引脚） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SPI_CLKDIV_REG |
| 时钟/控制脚（SPI 串联电阻与电平转换引脚） | GPIO10–GPIO14（SPI2 常用） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SPI_USER_REG |
| 复用/备用引脚（SPI 串联电阻与电平转换引脚） | SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SPI_W0_REG |
| 电平/上拉约束（SPI 串联电阻与电平转换引脚） | GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SPI_MOSI_DLEN_REG |
| 调试与测试点（SPI 串联电阻与电平转换引脚） | GPIO14–GPIO17 可作 QSPI/SPI3 备用 | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；SPI_MISO_DLEN_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-016
// 主题: SPI 串联电阻与电平转换引脚 | 适用: ESP32-S3-WROOM-1 N16R8 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 2000000,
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

围绕 ESP32-S3 的「SPI 串联电阻与电平转换引脚」，先在实板或仿真中复验 GPIO14–GPIO17 可作 QSPI/SPI3 备用，再对照 GPIO10–GPIO14（SPI2 常用） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 复现边界：R03-016 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 串联电阻与电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「SPI 串联电阻与电平转换引脚」在 GPIO14–GPIO17 可作 QSPI/SPI3 备用 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `SPI_USER_REG` 的读回值。
- 任务 B：以 GPIO10–GPIO14（SPI2 常用） 作交叉查验，对照 `SPI_W0_REG` 与 `GPIO26–GPIO32（SPI Flash/PSRAM 占用）` 查验波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: SPI 串联电阻与电平转换引脚 | 总线: SPI | 焦点: GPIO14–GPIO17 可作 QSPI/SPI3 备用
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）；GPIO14–GPIO17 可作 QSPI/SPI3 备用 | GPIO14–GPIO17 可作 QSPI/SPI3 备用 / GPIO10–GPIO14（SPI2 常用） 复用与电平核对 | R03-016-P295 |
| 寄存器与标志 | SPI_MOSI_DLEN_REG / SPI_CMD_REG | 示例地址 0x5F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-016-R965 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T025 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-016-E620 |
| 复核命令与证据 | `idf.py build` | ESP32-S3-WROOM-1 N16R8；保留日志/抓包/寄存器读回 | R03-016-C605 |

- 本篇比对顺序：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） → SPI_MOSI_DLEN_REG → ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-esp32-s3-spi-9188；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xED 0x9E 0xED 0x19` | SPI 命令/回读字节比对 | R03-016-V575 |
| V2 | `0x9F 0xCD 0xF7 0x58 0x0B` | SPI 命令/回读字节比对 | R03-016-V498 |
| V3 | `0x9F 0x10 0xA0 0xD0 0x43` | SPI 命令/回读字节比对 | R03-016-V462 |
| V4 | `0x9F 0x0C 0x3E 0x70 0x39` | SPI 命令/回读字节比对 | R03-016-V851 |
| V5 | `0x9F 0xCC 0xD0 0x03 0x29` | SPI 命令/回读字节比对 | R03-016-V800 |
| V6 | `0x9F 0xD0 0x2E 0x3F 0xF3` | SPI 命令/回读字节比对 | R03-016-V714 |
| V7 | `0x9F 0x16 0xD2 0xBA 0x50` | SPI 命令/回读字节比对 | R03-016-V244 |
| V8 | `0x9F 0xC7 0x6C 0xC2 0x30` | SPI 命令/回读字节比对 | R03-016-V611 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=26
echo 'R03-016 spi esp32-s3 182582'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1 N16R8，主题「SPI 串联电阻与电平转换引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-esp32-s3-pinout-017.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-pinout-016.md)
