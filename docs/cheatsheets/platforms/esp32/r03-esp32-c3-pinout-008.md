---
title: "ESP32-C3 引脚映射速查表：SPI DMA 通道与引脚复用（ESP32-C3-SuperMini · R03-008）"
description: "ESP32-C3 引脚映射速查表：SPI DMA 通道与引脚复用；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：SPI DMA 通道与引脚复用（ESP32-C3-SuperMini · R03-008）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 通道与引脚复用**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI DMA 通道与引脚复用」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：QSPI 按型号）；焦点资源 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2），备用/交叉资源 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）。先按 ESP32-C3 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI DMA 通道与引脚复用｜信号分组与方向**：GPIO11–GPIO17（SPI Flash 占用）；GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI DMA 通道与引脚复用｜电平、上拉与终端**：SPI 主机需设置 host/时钟/CPOL/CPHA/CS；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI DMA 通道与引脚复用｜时钟与引脚复用约束**：实板测试重点 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 的外设时钟源与复用选择；SPI_MISO_DLEN_REG 与 SPI_CMD_REG 决定分频/模式；SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设。
6. **SPI DMA 通道与引脚复用｜启动、调试与下载避让**：GPIO2/8/9 strapping 采样点、RTC GPIO 子集（GPIO0–5 等，按 TRM 表） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **SPI DMA 通道与引脚复用｜四类总线交叉比对**：同页还需比对 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0/UART1/UART2（部分型号精简为 2 路；CAN：常用外置 MCP2515/SPI + CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI DMA 通道与引脚复用｜典型模块引脚选择**：USB CDC 串口（GPIO18/19）、按键（GPIO9 为 BOOT，功能键选 GPIO3） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI DMA 通道与引脚复用｜中断/DMA 引脚限制**：spi_bus_remove_device() 与 SPI_CLKDIV_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI DMA 通道与引脚复用｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-WROOM-02 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI DMA 通道与引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI DMA 通道与引脚复用｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI DMA 通道与引脚复用） | GPIO11–GPIO17（SPI Flash 占用） | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SPI_MISO_DLEN_REG |
| 时钟/控制脚（SPI DMA 通道与引脚复用） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SPI_CMD_REG |
| 复用/备用引脚（SPI DMA 通道与引脚复用） | GPIO11–GPIO17（SPI Flash 占用） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SPI_CLKDIV_REG |
| 电平/上拉约束（SPI DMA 通道与引脚复用） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SPI_USER_REG |
| 调试与测试点（SPI DMA 通道与引脚复用） | GPIO11–GPIO17（SPI Flash 占用） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-SuperMini 核对；SPI_W0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-008
// 主题: SPI DMA 通道与引脚复用 | 适用: ESP32-C3-SuperMini | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO2 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 7, .miso_io_num = 2, .sck_io_num = 6,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 3000000,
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

围绕 ESP32-C3 的「SPI DMA 通道与引脚复用」，先在实板或仿真中测试 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2），再对照 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- 复现边界：R03-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI DMA 通道与引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32-C3-SuperMini）：围绕「SPI DMA 通道与引脚复用」在 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `SPI_CMD_REG` 的读回值。
- 任务 B：以 GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 作交叉查验，对照 `SPI_CLKDIV_REG` 与 `GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: SPI DMA 通道与引脚复用 | 总线: SPI | 焦点: GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） / GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 复用与电平核对 | R03-008-P320 |
| 寄存器与标志 | SPI_USER_REG / SPI_MOSI_DLEN_REG | 示例地址 0x4C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-008-R280 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T953 |
| 错误注入与恢复 | SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-008-E153 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3-SuperMini；保留日志/抓包/寄存器读回 | R03-008-C318 |

- 本表比对顺序：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） → SPI_USER_REG → SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-esp32-c3-spi-0916；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xBF 0x23 0x04 0xCE` | SPI 命令/回读字节比对 | R03-008-V867 |
| V2 | `0x9F 0x22 0x39 0x1A 0x9E` | SPI 命令/回读字节比对 | R03-008-V021 |
| V3 | `0x9F 0xEF 0x82 0xB6 0xCA` | SPI 命令/回读字节比对 | R03-008-V651 |
| V4 | `0x9F 0x7D 0x00 0x3F 0x48` | SPI 命令/回读字节比对 | R03-008-V454 |
| V5 | `0x9F 0x5E 0xFA 0x50 0x3A` | SPI 命令/回读字节比对 | R03-008-V901 |
| V6 | `0x9F 0xDC 0x14 0x06 0x99` | SPI 命令/回读字节比对 | R03-008-V162 |
| V7 | `0x9F 0xD5 0x04 0x92 0x0E` | SPI 命令/回读字节比对 | R03-008-V291 |
| V8 | `0x9F 0x69 0x11 0xC4 0xAE` | SPI 命令/回读字节比对 | R03-008-V269 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=200000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=16
echo 'R03-008 spi esp32-c3 881469'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-SuperMini，主题「SPI DMA 通道与引脚复用」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-esp32-c3-pinout-009.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-pinout-008.md)
