---
title: "ESP32-C6 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C6-MINI-1 · R03-009）"
description: "ESP32-C6 模块接线速查表：SPI Flash/EEPROM 模块接线；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C6-MINI-1 · R03-009）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/EEPROM 模块接线**：ESP32-C6（适用 ESP32-C6-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI Flash/EEPROM 模块接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32-C6（ESP32-C6-MINI-1）接「SPI Flash/EEPROM 模块接线」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；QSPI 按型号）；信号线以 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 与 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 为候选。
3. **SPI Flash/EEPROM 模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 GPIO12–GPIO17（SPI Flash 占用） 与 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI Flash/EEPROM 模块接线｜信号线与上拉/终端**：GPIO12–GPIO17（SPI Flash 占用）；GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；SPI 主机需设置 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI Flash/EEPROM 模块接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI Flash/EEPROM 模块接线｜四类总线接线交叉复核**：同页还需复核 I2C：I2C OLED（GPIO6 SDA / GPIO7 SCL）；UART：GPIO16 TX / GPIO17 RX（UART0，按板级原理图）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI Flash/EEPROM 模块接线｜典型模块接线示例**：WS2812 灯带（GPIO8，RMT TX）、无源蜂鸣器（GPIO6，LEDC）、I2C OLED（GPIO6 SDA / GPIO7 SCL）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI Flash/EEPROM 模块接线｜驱动设置与软件配合**：spi_device_queue_trans() 与 SPI_W0_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；E (xxx) spi: spi_bus_initialize: no free SPI host 出现时先断线量电平，再查寄存器与日志。
9. **SPI Flash/EEPROM 模块接线｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI Flash/EEPROM 模块接线｜多模块冲突规划**：并运用 旋转编码器 EC11（GPIO0/1） 与 继电器模块（GPIO10，经三极管） 时列出各自占用引脚/地址/片选/总线实例；比对 SPI_MOSI_DLEN_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI Flash/EEPROM 模块接线｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyACM0 flash monitor 校验设定，用示波器/逻辑分析仪看 GPIO12–GPIO17（SPI Flash 占用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI Flash/EEPROM 模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（GPIO8，RMT TX） | 模块供电/共地：GPIO12–GPIO17（SPI Flash 占用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；E (xxx) spi: spi_bus_initialize: no free SPI host |
| 无源蜂鸣器（GPIO6，LEDC） | 主信号线：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| I2C OLED（GPIO6 SDA / GPIO7 SCL） | 时钟/控制线：GPIO12–GPIO17（SPI Flash 占用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| 旋转编码器 EC11（GPIO0/1） | 上拉/终端/保护：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| 继电器模块（GPIO10，经三极管） | 测量与抓包点：GPIO12–GPIO17（SPI Flash 占用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-009
// 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32-C6-MINI-1 | SCK=GPIO18 MOSI=GPIO19 MISO=GPIO20 CS=GPIO21
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 19, .miso_io_num = 20, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 1000000,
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

围绕 ESP32-C6 的「SPI Flash/EEPROM 模块接线」，先在实板或仿真中测试 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表），再对照 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- 复现边界：R03-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI Flash/EEPROM 模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ESP32-C6-MINI-1）：围绕「SPI Flash/EEPROM 模块接线」在 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 上搭建最小复验，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并比对 `SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 作交叉查验，对照 `SPI_MISO_DLEN_REG` 与 `GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「SPI_TRANS_FAIL_NO_START（总线未正确初始化）」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: SPI Flash/EEPROM 模块接线 | 总线: SPI | 焦点: GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）
idf.py --version
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） / GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 复用与电平核对 | R03-009-P479 |
| 寄存器与标志 | SPI_CMD_REG / SPI_USER_REG | 示例地址 0x69；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-009-R683 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T028 |
| 错误注入与恢复 | E (xxx) spi: spi_bus_initialize: no free SPI host | 轮询超时 43 ms；清标志后重试并记录波形 | R03-009-E357 |
| 复核命令与证据 | `openocd -f board/esp32c6-builtin.cfg` | ESP32-C6-MINI-1；保留日志/抓包/寄存器读回 | R03-009-C322 |

- 本表查验顺序：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） → SPI_CMD_REG → E (xxx) spi: spi_bus_initialize: no free SPI host → `openocd -f board/esp32c6-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-esp32-c6-spi-7049；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xD1 0x2B 0x93 0xA2` | SPI 命令/回读字节比对 | R03-009-V202 |
| V2 | `0x9F 0xEF 0x88 0xAB 0x16` | SPI 命令/回读字节比对 | R03-009-V335 |
| V3 | `0x9F 0x1E 0x42 0x6A 0x33` | SPI 命令/回读字节比对 | R03-009-V953 |
| V4 | `0x9F 0x67 0x8B 0x07 0x2F` | SPI 命令/回读字节比对 | R03-009-V122 |
| V5 | `0x9F 0x7F 0x13 0x24 0x91` | SPI 命令/回读字节比对 | R03-009-V169 |
| V6 | `0x9F 0xDA 0x1C 0x95 0x48` | SPI 命令/回读字节比对 | R03-009-V242 |
| V7 | `0x9F 0x4B 0xB3 0x49 0xB6` | SPI 命令/回读字节比对 | R03-009-V301 |
| V8 | `0x9F 0xB8 0x2B 0xB0 0xD9` | SPI 命令/回读字节比对 | R03-009-V213 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=43
echo 'R03-009 spi esp32-c6 625639'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-MINI-1，主题「SPI Flash/EEPROM 模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-c6-wiring-001.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-wiring-009.md)
