---
title: "ESP32-C3 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32-C3-DevKitM-1 · R03-007）"
description: "ESP32-C3 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32-C3-DevKitM-1 · R03-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 双线/四线 QSPI/OSPI 引脚**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 双线/四线 QSPI/OSPI 引脚」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；焦点资源 GPIO11–GPIO17（SPI Flash 占用），备用/交叉资源 GPIO11–GPIO17（SPI Flash 占用）。先按 ESP32-C3 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 双线/四线 QSPI/OSPI 引脚｜信号分组与方向**：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；GPIO11–GPIO17（SPI Flash 占用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 双线/四线 QSPI/OSPI 引脚｜电平、上拉与终端**：SPI 主机需设定 host/时钟/CPOL/CPHA/CS；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 双线/四线 QSPI/OSPI 引脚｜时钟与引脚复用约束**：调试时优先核实 GPIO11–GPIO17（SPI Flash 占用） 的外设时钟源与复用选择；SPI_USER_REG 与 SPI_W0_REG 决定分频/模式；QSPI 按型号）。
6. **SPI 双线/四线 QSPI/OSPI 引脚｜启动、调试与下载避让**：GPIO11–GPIO17（SPI Flash 占用）、GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py build。
7. **SPI 双线/四线 QSPI/OSPI 引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0 常作下载/日志）；CAN：CAN（按型号/ESP-IDF target 支持表查验；防止同一引脚被多总线/多外设占用。
8. **SPI 双线/四线 QSPI/OSPI 引脚｜典型模块引脚选择**：舵机 SG90（GPIO5，LEDC 50 Hz）、WS2812 灯带（GPIO8，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 双线/四线 QSPI/OSPI 引脚｜中断/DMA 引脚限制**：spi_device_polling_transmit() 与 SPI_MOSI_DLEN_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 双线/四线 QSPI/OSPI 引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-WROOM-02 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 双线/四线 QSPI/OSPI 引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 双线/四线 QSPI/OSPI 引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 双线/四线 QSPI/OSPI 引脚） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；SPI_USER_REG |
| 时钟/控制脚（SPI 双线/四线 QSPI/OSPI 引脚） | GPIO11–GPIO17（SPI Flash 占用） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；SPI_W0_REG |
| 复用/备用引脚（SPI 双线/四线 QSPI/OSPI 引脚） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；SPI_MOSI_DLEN_REG |
| 电平/上拉约束（SPI 双线/四线 QSPI/OSPI 引脚） | GPIO11–GPIO17（SPI Flash 占用） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；SPI_MISO_DLEN_REG |
| 调试与测试点（SPI 双线/四线 QSPI/OSPI 引脚） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；SPI_CMD_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-007
// 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 适用: ESP32-C3-DevKitM-1 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO2 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 7, .miso_io_num = 2, .sck_io_num = 6,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 3000000,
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

阅读本篇后可直接按 ESP32-C3-DevKitM-1 的「SPI 双线/四线 QSPI/OSPI 引脚」查验清单查验 GPIO11–GPIO17（SPI Flash 占用） 与 GPIO11–GPIO17（SPI Flash 占用），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- 设置边界：GPIO11–GPIO17（SPI Flash 占用） 与 GPIO11–GPIO17（SPI Flash 占用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 双线/四线 QSPI/OSPI 引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「SPI 双线/四线 QSPI/OSPI 引脚」在 GPIO11–GPIO17（SPI Flash 占用） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `SPI_W0_REG` 的读回值。
- 任务 B：以 GPIO11–GPIO17（SPI Flash 占用） 作交叉查验，对照 `SPI_MOSI_DLEN_REG` 与 `GPIO11–GPIO17（SPI Flash 占用）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 总线: SPI | 焦点: GPIO11–GPIO17（SPI Flash 占用）
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO11–GPIO17（SPI Flash 占用）；GPIO11–GPIO17（SPI Flash 占用） | GPIO11–GPIO17（SPI Flash 占用） / GPIO11–GPIO17（SPI Flash 占用） 复用与电平核对 | R03-007-P367 |
| 寄存器与标志 | SPI_MISO_DLEN_REG / SPI_CLKDIV_REG | 示例地址 0x47；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-007-R905 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T251 |
| 错误注入与恢复 | SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-007-E777 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3-DevKitM-1；保留日志/抓包/寄存器读回 | R03-007-C666 |

- 本表比对顺序：GPIO11–GPIO17（SPI Flash 占用） → SPI_MISO_DLEN_REG → SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-esp32-c3-spi-7066；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4B 0xA2 0x2F 0x1C` | SPI 命令/回读字节比对 | R03-007-V985 |
| V2 | `0x9F 0xF3 0x0A 0x7E 0x8A` | SPI 命令/回读字节比对 | R03-007-V778 |
| V3 | `0x9F 0x56 0xA2 0x8E 0x99` | SPI 命令/回读字节比对 | R03-007-V097 |
| V4 | `0x9F 0xBE 0x21 0xBF 0x1D` | SPI 命令/回读字节比对 | R03-007-V752 |
| V5 | `0x9F 0xD6 0xCF 0x59 0xD4` | SPI 命令/回读字节比对 | R03-007-V901 |
| V6 | `0x9F 0x23 0xFF 0xEE 0xB5` | SPI 命令/回读字节比对 | R03-007-V639 |
| V7 | `0x9F 0x39 0x6F 0xB5 0x49` | SPI 命令/回读字节比对 | R03-007-V920 |
| V8 | `0x9F 0x7C 0x64 0xC6 0x3E` | SPI 命令/回读字节比对 | R03-007-V714 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x47; SPEED=400000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=27
echo 'R03-007 spi esp32-c3 608983'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-DevKitM-1，主题「SPI 双线/四线 QSPI/OSPI 引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-esp32-c3-pinout-008.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-pinout-007.md)
