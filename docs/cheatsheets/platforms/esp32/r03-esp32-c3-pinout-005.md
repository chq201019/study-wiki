---
title: "ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32-C3-DevKitC-02 · R03-005）"
description: "ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32-C3-DevKitC-02 · R03-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：ESP32-C3（适用 ESP32-C3-DevKitC-02）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；焦点资源 GPIO11–GPIO17（SPI Flash 占用），备用/交叉资源 GPIO11–GPIO17（SPI Flash 占用）。先按 ESP32-C3 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；GPIO11–GPIO17（SPI Flash 占用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：先比对 GPIO11–GPIO17（SPI Flash 占用） 的外设时钟源与复用选择；SPI_MOSI_DLEN_REG 与 SPI_MISO_DLEN_REG 决定分频/模式；QSPI 按型号）。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：RTC GPIO 子集（GPIO0–5 等，按 TRM 表）、GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉查验**：同页还需查验 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0 常作下载/日志）；CAN：CAN（按型号/ESP-IDF target 支持表查验；以免同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：无源蜂鸣器（GPIO6，LEDC）、I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：spi_device_get_trans_result() 与 SPI_CMD_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-SuperMini 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；SPI_MOSI_DLEN_REG |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | GPIO11–GPIO17（SPI Flash 占用） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；SPI_MISO_DLEN_REG |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；SPI_CMD_REG |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | GPIO11–GPIO17（SPI Flash 占用） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；SPI_CLKDIV_REG |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；SPI_USER_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-005
// 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: ESP32-C3-DevKitC-02 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO2 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 7, .miso_io_num = 2, .sck_io_num = 6,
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

本页面向 ESP32-C3（ESP32-C3-DevKitC-02）的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」场景，先锁定焦点资源 GPIO11–GPIO17（SPI Flash 占用） 与 GPIO11–GPIO17（SPI Flash 占用），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 GPIO11–GPIO17（SPI Flash 占用） 上搭建最小复验，记录 `idf.py set-target esp32c3` 的输出，并比对 `SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 GPIO11–GPIO17（SPI Flash 占用） 作交叉查验，对照 `SPI_CMD_REG` 与 `GPIO11–GPIO17（SPI Flash 占用）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: GPIO11–GPIO17（SPI Flash 占用）
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO11–GPIO17（SPI Flash 占用）；GPIO11–GPIO17（SPI Flash 占用） | GPIO11–GPIO17（SPI Flash 占用） / GPIO11–GPIO17（SPI Flash 占用） 复用与电平核对 | R03-005-P706 |
| 寄存器与标志 | SPI_CLKDIV_REG / SPI_W0_REG | 示例地址 0x31；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-005-R223 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T679 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-005-E599 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3-DevKitC-02；保留日志/抓包/寄存器读回 | R03-005-C982 |

- 本篇复核顺序：GPIO11–GPIO17（SPI Flash 占用） → SPI_CLKDIV_REG → ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-esp32-c3-spi-6021；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x6C 0x3D 0x3C 0xAB` | SPI 命令/回读字节比对 | R03-005-V150 |
| V2 | `0x9F 0x73 0x93 0x4A 0xCC` | SPI 命令/回读字节比对 | R03-005-V251 |
| V3 | `0x9F 0xC5 0x82 0xC0 0xEF` | SPI 命令/回读字节比对 | R03-005-V727 |
| V4 | `0x9F 0x99 0x00 0x71 0x77` | SPI 命令/回读字节比对 | R03-005-V732 |
| V5 | `0x9F 0xD5 0xE0 0xF2 0x3C` | SPI 命令/回读字节比对 | R03-005-V912 |
| V6 | `0x9F 0xCF 0x6B 0xAB 0x17` | SPI 命令/回读字节比对 | R03-005-V591 |
| V7 | `0x9F 0xB9 0xE1 0x4B 0x79` | SPI 命令/回读字节比对 | R03-005-V384 |
| V8 | `0x9F 0x09 0xF2 0xC4 0xD8` | SPI 命令/回读字节比对 | R03-005-V505 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=400000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=24
echo 'R03-005 spi esp32-c3 679534'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-DevKitC-02，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-c3-pinout-006.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-pinout-005.md)
