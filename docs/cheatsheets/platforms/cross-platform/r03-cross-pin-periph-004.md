---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-004）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设定**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 控制寄存器 CR1/CR2 设定」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：QSPI 按型号）；本篇聚焦「SPI 控制寄存器 CR1/CR2 设置」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设定｜控制与命令寄存器**：树莓派 3/4/5/Zero：spidev_test、ESP32-S3：SPI_CMD_REG；先查验 ESP32-S3：SPI_CLKDIV_REG 的启停位、模式位与时钟使能；SPI1 需 dtoverlay=spi1-* 启用。
4. **SPI 控制寄存器 CR1/CR2 设置｜状态与错误标志**：ESP32-S3：SPI_CLKDIV_REG、ESP32-S3：SPI_USER_REG；ESP32-S3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ESP32-S3：GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设定｜中断/DMA/过滤器设定**：ESP32-S3：SPI_W0_REG、ESP32-S3：SPI_MOSI_DLEN_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；树莓派 3/4/5/Zero：dtoverlay/DT overlay 与 ESP32-S3：spi_bus_initialize() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设定｜四类总线寄存器交叉复核**：同页还需复核 I2C：树莓派 3/4/5/Zero：pinctrl i2c 复用；UART：ESP32-S3：UART_CONF0_REG；CAN：ESP32-S3：TWAI_BUS_TIMING_0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：SPI_CLKDIV_REG 与 ESP32-S3：SPI_W0_REG 核实写入生效。
9. **SPI 控制寄存器 CR1/CR2 设置｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 是「SPI 控制寄存器 CR1/CR2 设置」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设定｜中断优先级与并发保护**：ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设定｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 树莓派 3/4/5/Zero：spidev_test 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设置｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：spidev_test | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | ESP32-S3：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 ESP32-S3：SPI_CMD_REG 与 ESP32-S3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ESP32-S3：SPI_CMD_REG | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 ESP32-S3：SPI_CLKDIV_REG 与 ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32-S3：SPI_CLKDIV_REG | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 先时钟/复位再配置；查 ESP32-S3：SPI_USER_REG 与 ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ESP32-S3：SPI_USER_REG | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | 树莓派 3/4/5/Zero：SPI0 的 CE0/CE1 由 spidev 自动控制 | 先时钟/复位再配置；查 ESP32-S3：SPI_W0_REG 与 ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ESP32-S3：SPI_W0_REG | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | SPI1 需 dtoverlay=spi1-* 启用 | 先时钟/复位再配置；查 ESP32-S3：SPI_MOSI_DLEN_REG 与 树莓派 3/4/5/Zero：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-004
// 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 2000000,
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-004 · 树莓派 3/4/5/Zero · SPI · ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: SPI 控制寄存器 CR1/CR2 配置
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-004'
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「SPI 控制寄存器 CR1/CR2 设定」场景，先锁定焦点资源 ESP32-S3：SPI_CLKDIV_REG 与 ESP32-S3：SPI_W0_REG，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 控制寄存器 CR1/CR2 设置」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；迁移前先复核本篇「SPI 控制寄存器 CR1/CR2 设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「SPI 控制寄存器 CR1/CR2 设定」在 ESP32-S3：SPI_CLKDIV_REG 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并查验 `树莓派 3/4/5/Zero：spidev` 的读回值。
- 任务 B：以 ESP32-S3：SPI_W0_REG 作交叉比对，对照 `树莓派 3/4/5/Zero：spi-core` 与 `ESP32-S3：GPIO14–GPIO17 可作 QSPI/SPI3 备用` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：SPI 频率过高导致数据错位/CRC 失败」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: ESP32-S3：SPI_CLKDIV_REG
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
gpiodetect
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO10–GPIO14（SPI2 常用）；树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | ESP32-S3：SPI_CLKDIV_REG / ESP32-S3：SPI_W0_REG 复用与电平核对 | R03-004-P179 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：pinctrl spi 复用 / ESP32-S3：SPI_CMD_REG | 示例地址 0x12；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R268 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T666 |
| 错误注入与恢复 | 树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E103 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-004-C227 |

- 本表比对顺序：ESP32-S3：GPIO10–GPIO14（SPI2 常用） → 树莓派 3/4/5/Zero：pinctrl spi 复用 → 树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-pin-spi-6884；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB3 0xE6 0x99 0x93` | SPI 命令/回读字节比对 | R03-004-V650 |
| V2 | `0x9F 0x48 0x99 0x58 0xD5` | SPI 命令/回读字节比对 | R03-004-V542 |
| V3 | `0x9F 0x90 0x41 0xBD 0x22` | SPI 命令/回读字节比对 | R03-004-V006 |
| V4 | `0x9F 0x34 0x48 0xB7 0x33` | SPI 命令/回读字节比对 | R03-004-V468 |
| V5 | `0x9F 0x38 0xB3 0xDA 0x37` | SPI 命令/回读字节比对 | R03-004-V381 |
| V6 | `0x9F 0x36 0x0C 0x94 0xBC` | SPI 命令/回读字节比对 | R03-004-V862 |
| V7 | `0x9F 0x17 0x80 0xCA 0xF8` | SPI 命令/回读字节比对 | R03-004-V836 |
| V8 | `0x9F 0xFB 0x12 0xCA 0x57` | SPI 命令/回读字节比对 | R03-004-V659 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x12; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=22
echo 'R03-004 spi cross-pin 987689'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「SPI 控制寄存器 CR1/CR2 设定」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-pin-periph-005.md)
- [上一轮同类速查表 R02](./r02-cross-pin-periph-004.md)
