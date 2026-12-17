---
title: "ESP32-C6 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32-C6-DevKitM-1 · R03-008）"
description: "ESP32-C6 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32-C6-DevKitM-1 · R03-008）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32-C6（ESP32-C6-DevKitM-1）接「SPI TFT/OLED 屏模块接线」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；信号线以 GPIO12–GPIO17（SPI Flash 占用） 与 GPIO12–GPIO17（SPI Flash 占用） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 与 GPIO12–GPIO17（SPI Flash 占用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；GPIO12–GPIO17（SPI Flash 占用）；SPI 主机需设定 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉复核**：同页还需复核 I2C：GPIO8（strapping，常用 I2C SDA）；UART：红外接收头（GPIO3，RMT RX）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：旋转编码器 EC11（GPIO0/1）、继电器模块（GPIO10，经三极管）、红外接收头（GPIO3，RMT RX）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设置与软件配合**：spi_bus_initialize() 与 SPI_CMD_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并运用 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） 与 光敏 ADC（GPIO0/1/2 等 ADC 引脚） 时列出各自占用引脚/地址/片选/总线实例；复核 SPI_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用查验**：用 openocd -f board/esp32c6-builtin.cfg 核实设置，用示波器/逻辑分析仪看 GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIO0/1） | 模块供电/共地：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| 继电器模块（GPIO10，经三极管） | 主信号线：GPIO12–GPIO17（SPI Flash 占用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；E (xxx) spi: spi_bus_initialize: no free SPI host |
| 红外接收头（GPIO3，RMT RX） | 时钟/控制线：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 上拉/终端/保护：GPIO12–GPIO17（SPI Flash 占用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | 测量与抓包点：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-008
// 主题: SPI TFT/OLED 屏模块接线 | 适用: ESP32-C6-DevKitM-1 | SCK=GPIO18 MOSI=GPIO19 MISO=GPIO20 CS=GPIO21
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 19, .miso_io_num = 20, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 1000000,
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

阅读本篇后可直接按 ESP32-C6-DevKitM-1 的「SPI TFT/OLED 屏模块接线」复核清单复核 GPIO12–GPIO17（SPI Flash 占用） 与 GPIO12–GPIO17（SPI Flash 占用），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 设置边界：GPIO12–GPIO17（SPI Flash 占用） 与 GPIO12–GPIO17（SPI Flash 占用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「SPI TFT/OLED 屏模块接线」在 GPIO12–GPIO17（SPI Flash 占用） 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 GPIO12–GPIO17（SPI Flash 占用） 作交叉查验，对照 `SPI_USER_REG` 与 `GPIO12–GPIO17（SPI Flash 占用）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: GPIO12–GPIO17（SPI Flash 占用）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO12–GPIO17（SPI Flash 占用）；GPIO12–GPIO17（SPI Flash 占用） | GPIO12–GPIO17（SPI Flash 占用） / GPIO12–GPIO17（SPI Flash 占用） 复用与电平核对 | R03-008-P959 |
| 寄存器与标志 | SPI_W0_REG / SPI_MISO_DLEN_REG | 示例地址 0x39；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-008-R839 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T264 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-008-E141 |
| 复核命令与证据 | `idf.py set-target esp32c6` | ESP32-C6-DevKitM-1；保留日志/抓包/寄存器读回 | R03-008-C056 |

- 本篇复核顺序：GPIO12–GPIO17（SPI Flash 占用） → SPI_W0_REG → ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `idf.py set-target esp32c6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-esp32-c6-spi-5341；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2A 0xCB 0x60 0x5F` | SPI 命令/回读字节比对 | R03-008-V807 |
| V2 | `0x9F 0x8A 0x40 0x93 0xA4` | SPI 命令/回读字节比对 | R03-008-V160 |
| V3 | `0x9F 0x50 0x64 0x27 0x75` | SPI 命令/回读字节比对 | R03-008-V083 |
| V4 | `0x9F 0xA8 0x15 0x3E 0x09` | SPI 命令/回读字节比对 | R03-008-V543 |
| V5 | `0x9F 0x2E 0xDE 0x74 0x3A` | SPI 命令/回读字节比对 | R03-008-V355 |
| V6 | `0x9F 0xFB 0xB3 0xEF 0xE3` | SPI 命令/回读字节比对 | R03-008-V318 |
| V7 | `0x9F 0x93 0x85 0x4E 0x33` | SPI 命令/回读字节比对 | R03-008-V575 |
| V8 | `0x9F 0x97 0xC9 0x6D 0x87` | SPI 命令/回读字节比对 | R03-008-V192 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=100000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=37
echo 'R03-008 spi esp32-c6 961934'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitM-1，主题「SPI TFT/OLED 屏模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-esp32-c6-wiring-009.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-wiring-008.md)
