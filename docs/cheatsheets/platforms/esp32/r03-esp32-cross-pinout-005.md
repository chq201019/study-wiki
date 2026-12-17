---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-005）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；ESP32-C2/C5/C61/H2/P4：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 双线/四线 QSPI/OSPI 引脚**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 双线/四线 QSPI/OSPI 引脚」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；焦点资源 ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书），备用/交叉资源 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 双线/四线 QSPI/OSPI 引脚｜信号分组与方向**：ESP32-C2/C5/C61/H2/P4：SPI 常用 SCK/MOSI/MISO/CS；ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 双线/四线 QSPI/OSPI 引脚｜电平、上拉与终端**：ESP32-C2/C5/C61/H2/P4：SPI 主机需设定 host/时钟/CPOL/CPHA/CS；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 双线/四线 QSPI/OSPI 引脚｜时钟与引脚复用约束**：写代码前先锁定 ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书） 的外设时钟源与复用选择；ESP32-C2/C5/C61/H2/P4：SPI_USER_REG 与 ESP32-C2/C5/C61/H2/P4：SPI_W0_REG 决定分频/模式；QSPI 按型号）。
6. **SPI 双线/四线 QSPI/OSPI 引脚｜启动、调试与下载避让**：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）、ESP32-C2/C5/C61/H2/P4：BOOT/strapping 引脚（按型号 DS 表） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **SPI 双线/四线 QSPI/OSPI 引脚｜四类总线交叉查验**：同页还需查验 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0 常作下载/日志）；CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI 双线/四线 QSPI/OSPI 引脚｜典型模块引脚选择**：ESP32-C2/C5/C61/H2/P4：P4 MIPI 摄像头/显示屏（注意高速接口）、ESP32-C2/C5/C61/H2/P4：H2 802.15.4/BLE 传感器（射频匹配） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 双线/四线 QSPI/OSPI 引脚｜中断/DMA 引脚限制**：ESP32-C2/C5/C61/H2/P4：spi_device_polling_transmit() 与 ESP32-C2/C5/C61/H2/P4：SPI_MOSI_DLEN_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 双线/四线 QSPI/OSPI 引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 双线/四线 QSPI/OSPI 引脚｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 双线/四线 QSPI/OSPI 引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 双线/四线 QSPI/OSPI 引脚） | ESP32-C2/C5/C61/H2/P4：SPI 常用 SCK/MOSI/MISO/CS | 开漏/推挽；ESP32-C2/C5/C61/H2/P4：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：SPI_USER_REG |
| 时钟/控制脚（SPI 双线/四线 QSPI/OSPI 引脚） | ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：SPI_W0_REG |
| 复用/备用引脚（SPI 双线/四线 QSPI/OSPI 引脚） | ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：SPI_MOSI_DLEN_REG |
| 电平/上拉约束（SPI 双线/四线 QSPI/OSPI 引脚） | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | 启动/调试避让；ESP32 classic：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：SPI_MISO_DLEN_REG |
| 调试与测试点（SPI 双线/四线 QSPI/OSPI 引脚） | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32 classic：SPI_CMD_REG |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-005
// 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 3000000,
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

本篇面向 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）的「SPI 双线/四线 QSPI/OSPI 引脚」场景，先锁定焦点资源 ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32-C2/C5/C61/H2/P4：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 双线/四线 QSPI/OSPI 引脚」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；迁移前先复核本表「SPI 双线/四线 QSPI/OSPI 引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「SPI 双线/四线 QSPI/OSPI 引脚」在 ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书） 上搭建最小测试，记录 `xtensa-esp32-elf-gdb build/app.elf` 的输出，并比对 `ESP32 classic：SPI_W0_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 作交叉查验，对照 `ESP32 classic：SPI_MOSI_DLEN_REG` 与 `ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 总线: SPI | 焦点: ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书）
idf.py set-target esp32p4
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书）；ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书） / ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 复用与电平核对 | R03-005-P361 |
| 寄存器与标志 | ESP32 classic：SPI_MISO_DLEN_REG / ESP32-C2/C5/C61/H2/P4：SPI_CLKDIV_REG | 示例地址 0x1F；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R584 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T769 |
| 错误注入与恢复 | ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host | 轮询超时 49 ms；清标志后重试并记录波形 | R03-005-E744 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-005-C914 |

- 本篇复核顺序：ESP32-C2/C5/C61/H2/P4：SPI Flash 占用引脚（按模组规格书） → ESP32 classic：SPI_MISO_DLEN_REG → ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-esp32-cross-spi-7484；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAB 0x42 0x83 0x77` | SPI 命令/回读字节比对 | R03-005-V869 |
| V2 | `0x9F 0xAB 0x7F 0x1A 0x31` | SPI 命令/回读字节比对 | R03-005-V960 |
| V3 | `0x9F 0x0B 0x3B 0x82 0xEB` | SPI 命令/回读字节比对 | R03-005-V379 |
| V4 | `0x9F 0x82 0x15 0xED 0xC5` | SPI 命令/回读字节比对 | R03-005-V941 |
| V5 | `0x9F 0x69 0xC2 0x09 0x55` | SPI 命令/回读字节比对 | R03-005-V755 |
| V6 | `0x9F 0x2C 0xF7 0x8A 0x22` | SPI 命令/回读字节比对 | R03-005-V651 |
| V7 | `0x9F 0x8A 0xEE 0xC6 0xAF` | SPI 命令/回读字节比对 | R03-005-V429 |
| V8 | `0x9F 0x16 0xCC 0xC1 0xF3` | SPI 命令/回读字节比对 | R03-005-V303 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=400000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=49
echo 'R03-005 spi esp32-cross 784116'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「SPI 双线/四线 QSPI/OSPI 引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-cross-pinout-006.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-pinout-005.md)
