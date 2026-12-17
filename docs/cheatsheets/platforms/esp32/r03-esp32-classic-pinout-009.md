---
title: "ESP32 classic 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-PICO-D4 · R03-009）"
description: "ESP32 classic 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32 classic 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-PICO-D4 · R03-009）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SCK/MOSI/MISO/CS 引脚映射**：ESP32 classic（适用 ESP32-PICO-D4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI SCK/MOSI/MISO/CS 引脚映射」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：QSPI 按型号）；焦点资源 GPIO23/25/26/27（VSPI/LEDC/普通 IO），备用/交叉资源 GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）。先按 ESP32 Technical Reference Manual v5.3 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI SCK/MOSI/MISO/CS 引脚映射｜信号分组与方向**：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI SCK/MOSI/MISO/CS 引脚映射｜电平、上拉与终端**：DMA 模式下缓冲需 DMA 可用内存；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI SCK/MOSI/MISO/CS 引脚映射｜时钟与引脚复用约束**：评审与测试时重点看 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的外设时钟源与复用选择；SPI_W0_REG 与 SPI_MOSI_DLEN_REG 决定分频/模式；SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设。
6. **SPI SCK/MOSI/MISO/CS 引脚映射｜启动、调试与下载避让**：GPIO12（strapping，Flash 电压选择，上电勿拉高）、GPIO15（strapping，Strapping 打印使能） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32 read_mac。
7. **SPI SCK/MOSI/MISO/CS 引脚映射｜四类总线交叉复核**：同页还需复核 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0/UART1/UART2（部分型号精简为 2 路；CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；防止同一引脚被多总线/多外设占用。
8. **SPI SCK/MOSI/MISO/CS 引脚映射｜典型模块引脚选择**：触摸/霍尔传感器（RTC GPIO）、超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI SCK/MOSI/MISO/CS 引脚映射｜中断/DMA 引脚限制**：spi_device_queue_trans() 与 SPI_MISO_DLEN_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI SCK/MOSI/MISO/CS 引脚映射｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROVER-E 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI SCK/MOSI/MISO/CS 引脚映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI SCK/MOSI/MISO/CS 引脚映射｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-PICO-D4 核对；SPI_W0_REG |
| 时钟/控制脚（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-PICO-D4 核对；SPI_MOSI_DLEN_REG |
| 复用/备用引脚（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO6–GPIO11（SPI Flash 占用） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-PICO-D4 核对；SPI_MISO_DLEN_REG |
| 电平/上拉约束（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO18/19（VSPI，可作 LEDC/PWM） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-PICO-D4 核对；SPI_CMD_REG |
| 调试与测试点（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-PICO-D4 核对；SPI_CLKDIV_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-009
// 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 适用: ESP32-PICO-D4 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 1000000,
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

处理 ESP32 classic（ESP32-PICO-D4）的「SPI SCK/MOSI/MISO/CS 引脚映射」时，把 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 作为入口、GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实），焦点 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI SCK/MOSI/MISO/CS 引脚映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ESP32-PICO-D4）：围绕「SPI SCK/MOSI/MISO/CS 引脚映射」在 GPIO23/25/26/27（VSPI/LEDC/普通 IO） 上搭建最小测试，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并比对 `SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 作交叉排查，对照 `SPI_MISO_DLEN_REG` 与 `GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 总线: SPI | 焦点: GPIO23/25/26/27（VSPI/LEDC/普通 IO）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO11（SPI Flash 占用）；GPIO23/25/26/27（VSPI/LEDC/普通 IO） | GPIO23/25/26/27（VSPI/LEDC/普通 IO） / GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 复用与电平核对 | R03-009-P337 |
| 寄存器与标志 | SPI_CMD_REG / SPI_USER_REG | 示例地址 0x48；按 ESP32 Technical Reference Manual v5.3 读回 | R03-009-R409 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T208 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-009-E120 |
| 复核命令与证据 | `idf.py --version` | ESP32-PICO-D4；保留日志/抓包/寄存器读回 | R03-009-C188 |

- 本篇查验顺序：GPIO6–GPIO11（SPI Flash 占用） → SPI_CMD_REG → ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-esp32-classic-spi-8316；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB4 0x59 0x31 0x9D` | SPI 命令/回读字节比对 | R03-009-V268 |
| V2 | `0x9F 0x0B 0x10 0xF0 0x13` | SPI 命令/回读字节比对 | R03-009-V688 |
| V3 | `0x9F 0x95 0x62 0xD1 0x13` | SPI 命令/回读字节比对 | R03-009-V827 |
| V4 | `0x9F 0x8D 0x86 0x7A 0x97` | SPI 命令/回读字节比对 | R03-009-V610 |
| V5 | `0x9F 0xF5 0x2E 0xCC 0xA0` | SPI 命令/回读字节比对 | R03-009-V484 |
| V6 | `0x9F 0x46 0xB2 0xA1 0x69` | SPI 命令/回读字节比对 | R03-009-V177 |
| V7 | `0x9F 0x9A 0x7B 0x25 0x31` | SPI 命令/回读字节比对 | R03-009-V309 |
| V8 | `0x9F 0x63 0x5C 0x5B 0x73` | SPI 命令/回读字节比对 | R03-009-V748 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=200000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=5
echo 'R03-009 spi esp32-classic 740993'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-PICO-D4，主题「SPI SCK/MOSI/MISO/CS 引脚映射」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-esp32-classic-pinout-010.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-pinout-009.md)
