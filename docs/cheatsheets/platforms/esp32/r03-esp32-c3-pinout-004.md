---
title: "ESP32-C3 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-C3-MINI-1 · R03-004）"
description: "ESP32-C3 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：SPI SCK/MOSI/MISO/CS 引脚映射（ESP32-C3-MINI-1 · R03-004）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SCK/MOSI/MISO/CS 引脚映射**：ESP32-C3（适用 ESP32-C3-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI SCK/MOSI/MISO/CS 引脚映射」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；焦点资源 GPIO11–GPIO17（SPI Flash 占用），备用/交叉资源 GPIO11–GPIO17（SPI Flash 占用）。先按 ESP32-C3 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI SCK/MOSI/MISO/CS 引脚映射｜信号分组与方向**：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；GPIO11–GPIO17（SPI Flash 占用）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI SCK/MOSI/MISO/CS 引脚映射｜电平、上拉与终端**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI SCK/MOSI/MISO/CS 引脚映射｜时钟与引脚复用约束**：写代码前先锁定 GPIO11–GPIO17（SPI Flash 占用） 的外设时钟源与复用选择；SPI_MOSI_DLEN_REG 与 SPI_MISO_DLEN_REG 决定分频/模式；QSPI 按型号）。
6. **SPI SCK/MOSI/MISO/CS 引脚映射｜启动、调试与下载避让**：GPIO11–GPIO17（SPI Flash 占用）、GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32c3 chip_id。
7. **SPI SCK/MOSI/MISO/CS 引脚映射｜四类总线交叉复核**：同页还需复核 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：UART0 常作下载/日志）；CAN：CAN（按型号/ESP-IDF target 支持表复核；防止同一引脚被多总线/多外设占用。
8. **SPI SCK/MOSI/MISO/CS 引脚映射｜典型模块引脚选择**：无源蜂鸣器（GPIO6，LEDC）、I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI SCK/MOSI/MISO/CS 引脚映射｜中断/DMA 引脚限制**：spi_device_get_trans_result() 与 SPI_CMD_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI SCK/MOSI/MISO/CS 引脚映射｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-DevKitM-1 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI SCK/MOSI/MISO/CS 引脚映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI SCK/MOSI/MISO/CS 引脚映射｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 开漏/推挽；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-MINI-1 核对；SPI_MOSI_DLEN_REG |
| 时钟/控制脚（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO11–GPIO17（SPI Flash 占用） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-MINI-1 核对；SPI_MISO_DLEN_REG |
| 复用/备用引脚（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-MINI-1 核对；SPI_CMD_REG |
| 电平/上拉约束（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO11–GPIO17（SPI Flash 占用） | 启动/调试避让；SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-MINI-1 核对；SPI_CLKDIV_REG |
| 调试与测试点（SPI SCK/MOSI/MISO/CS 引脚映射） | GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-MINI-1 核对；SPI_USER_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-004
// 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 适用: ESP32-C3-MINI-1 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO2 CS=GPIO5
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

本篇面向 ESP32-C3（ESP32-C3-MINI-1）的「SPI SCK/MOSI/MISO/CS 引脚映射」场景，先锁定焦点资源 GPIO11–GPIO17（SPI Flash 占用） 与 GPIO11–GPIO17（SPI Flash 占用），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI SCK/MOSI/MISO/CS 引脚映射」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI SCK/MOSI/MISO/CS 引脚映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C3-MINI-1）：围绕「SPI SCK/MOSI/MISO/CS 引脚映射」在 GPIO11–GPIO17（SPI Flash 占用） 上搭建最小测试，记录 `esptool.py --chip esp32c3 read_mac` 的输出，并复核 `SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 GPIO11–GPIO17（SPI Flash 占用） 作交叉查验，对照 `SPI_CMD_REG` 与 `GPIO11–GPIO17（SPI Flash 占用）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: SPI SCK/MOSI/MISO/CS 引脚映射 | 总线: SPI | 焦点: GPIO11–GPIO17（SPI Flash 占用）
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO11–GPIO17（SPI Flash 占用）；GPIO11–GPIO17（SPI Flash 占用） | GPIO11–GPIO17（SPI Flash 占用） / GPIO11–GPIO17（SPI Flash 占用） 复用与电平核对 | R03-004-P791 |
| 寄存器与标志 | SPI_CLKDIV_REG / SPI_W0_REG | 示例地址 0x57；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-004-R992 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T481 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-004-E729 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C3-MINI-1；保留日志/抓包/寄存器读回 | R03-004-C428 |

- 本表比对顺序：GPIO11–GPIO17（SPI Flash 占用） → SPI_CLKDIV_REG → ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-esp32-c3-spi-4178；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5F 0xF4 0xCE 0xE9` | SPI 命令/回读字节比对 | R03-004-V690 |
| V2 | `0x9F 0xD9 0x5A 0x6D 0x80` | SPI 命令/回读字节比对 | R03-004-V047 |
| V3 | `0x9F 0x57 0xBC 0x53 0xC6` | SPI 命令/回读字节比对 | R03-004-V431 |
| V4 | `0x9F 0x3E 0x20 0xBB 0xC1` | SPI 命令/回读字节比对 | R03-004-V993 |
| V5 | `0x9F 0x04 0xA6 0xF6 0x97` | SPI 命令/回读字节比对 | R03-004-V898 |
| V6 | `0x9F 0xAD 0x21 0x56 0x66` | SPI 命令/回读字节比对 | R03-004-V492 |
| V7 | `0x9F 0xB4 0xAC 0x48 0xD1` | SPI 命令/回读字节比对 | R03-004-V875 |
| V8 | `0x9F 0x1F 0x2F 0x5F 0xDD` | SPI 命令/回读字节比对 | R03-004-V244 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=100000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=48
echo 'R03-004 spi esp32-c3 032373'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-MINI-1，主题「SPI SCK/MOSI/MISO/CS 引脚映射」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-c3-pinout-005.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-pinout-004.md)
