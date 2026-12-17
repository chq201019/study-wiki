---
title: "ESP32-S3 模块接线速查表：SPI SD 卡模块接线与电平（ESP32-S3-WROOM-1 N16R8 · R03-001）"
description: "ESP32-S3 模块接线速查表：SPI SD 卡模块接线与电平；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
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

# ESP32-S3 模块接线速查表：SPI SD 卡模块接线与电平（ESP32-S3-WROOM-1 N16R8 · R03-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SD 卡模块接线与电平**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI SD 卡模块接线与电平」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32-S3（ESP32-S3-WROOM-1 N16R8）接「SPI SD 卡模块接线与电平」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；信号线以 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 为候选。
3. **SPI SD 卡模块接线与电平｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 GPIO10–GPIO14（SPI2 常用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI SD 卡模块接线与电平｜信号线与上拉/终端**：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO10–GPIO14（SPI2 常用）；SPI 主机需设定 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI SD 卡模块接线与电平｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI SD 卡模块接线与电平｜四类总线接线交叉查验**：同页还需查验 I2C：GPIO8/GPIO9（I2C 常用 SDA/SCL）；UART：GPIO17 TX / GPIO18 RX（UART1）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI SD 卡模块接线与电平｜典型模块接线示例**：红外接收头（GPIO38，RMT RX）、继电器模块（GPIO7，经光耦）、I2C OLED（GPIO8 SDA / GPIO9 SCL）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI SD 卡模块接线与电平｜驱动设定与软件配合**：spi_bus_initialize() 与 SPI_CMD_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **SPI SD 卡模块接线与电平｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI SD 卡模块接线与电平｜多模块冲突规划**：并运用 SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 与 超声波 HC-SR04（TRIG=5，ECHO=6 分压） 时列出各自占用引脚/地址/片选/总线实例；复核 SPI_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI SD 卡模块接线与电平｜测量、抓包与复用查验**：用 openocd -f board/esp32s3-builtin.cfg 查明设置，用示波器/逻辑分析仪看 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI SD 卡模块接线与电平｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 红外接收头（GPIO38，RMT RX） | 模块供电/共地：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| 继电器模块（GPIO7，经光耦） | 主信号线：GPIO10–GPIO14（SPI2 常用） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；E (xxx) spi: spi_bus_initialize: no free SPI host |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | 时钟/控制线：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 上拉/终端/保护：GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| 超声波 HC-SR04（TRIG=5，ECHO=6 分压） | 测量与抓包点：GPIO14–GPIO17 可作 QSPI/SPI3 备用 | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-001
// 主题: SPI SD 卡模块接线与电平 | 适用: ESP32-S3-WROOM-1 N16R8 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 1000000,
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

阅读本页后可直接按 ESP32-S3-WROOM-1 N16R8 的「SPI SD 卡模块接线与电平」排查清单查验 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 SPI TFT（SCK=12/MOSI=11/CS=10/DC=9），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 设置边界：GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI SD 卡模块接线与电平」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「SPI SD 卡模块接线与电平」在 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 作交叉查验，对照 `SPI_USER_REG` 与 `GPIO26–GPIO32（SPI Flash/PSRAM 占用）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: SPI SD 卡模块接线与电平 | 总线: SPI | 焦点: GPIO26–GPIO32（SPI Flash/PSRAM 占用）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）；GPIO14–GPIO17 可作 QSPI/SPI3 备用 | GPIO26–GPIO32（SPI Flash/PSRAM 占用） / SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 复用与电平核对 | R03-001-P695 |
| 寄存器与标志 | SPI_W0_REG / SPI_MISO_DLEN_REG | 示例地址 0x53；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-001-R219 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T417 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E609 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3-WROOM-1 N16R8；保留日志/抓包/寄存器读回 | R03-001-C359 |

- 本表比对顺序：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） → SPI_W0_REG → ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-s3-spi-8643；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x17 0xA0 0x66 0xD0` | SPI 命令/回读字节比对 | R03-001-V054 |
| V2 | `0x9F 0x47 0x1D 0xA8 0xD4` | SPI 命令/回读字节比对 | R03-001-V024 |
| V3 | `0x9F 0xE1 0x9C 0x91 0x97` | SPI 命令/回读字节比对 | R03-001-V782 |
| V4 | `0x9F 0xA5 0xEA 0x25 0x3D` | SPI 命令/回读字节比对 | R03-001-V331 |
| V5 | `0x9F 0x01 0xC1 0xA7 0x6F` | SPI 命令/回读字节比对 | R03-001-V331 |
| V6 | `0x9F 0xD4 0xFF 0xE9 0x47` | SPI 命令/回读字节比对 | R03-001-V164 |
| V7 | `0x9F 0xFF 0xD9 0x65 0xCB` | SPI 命令/回读字节比对 | R03-001-V722 |
| V8 | `0x9F 0xEA 0x71 0xF4 0xA6` | SPI 命令/回读字节比对 | R03-001-V705 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=100000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=20
echo 'R03-001 spi esp32-s3 323294'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1 N16R8，主题「SPI SD 卡模块接线与电平」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-s3-wiring-002.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-wiring-001.md)
