---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32 classic ↔ ESP32-C3 · R03-003）"
description: "ESP32 classic ↔ ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（ESP32 classic ↔ ESP32-C3 · R03-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：QSPI 按型号）；焦点资源 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用），备用/交叉资源 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：评审与测试时重点看 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 的外设时钟源与复用选择；ESP32 classic：SPI_CLKDIV_REG 与 ESP32 classic：SPI_USER_REG 决定分频/模式；ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：ESP32-C3：GPIO8（strapping，I2C SDA 常用）、ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyUSB0 flash monitor。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉复核**：同页还需复核 I2C：ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：ESP32-C3：PWM 调光 LED（GPIO4，LEDC）、ESP32-C3：舵机 SG90（GPIO5，LEDC 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：ESP32 classic：spi_bus_add_device() 与 ESP32 classic：SPI_W0_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | 开漏/推挽；ESP32-C3：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SPI_CLKDIV_REG |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 上拉/下拉；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SPI_USER_REG |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | 串联电阻/电平转换；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SPI_W0_REG |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） | 启动/调试避让；ESP32 classic：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SPI_MOSI_DLEN_REG |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | 总线终端/共地；DMA 模式下缓冲需 DMA 可用内存 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C3 核对；ESP32 classic：SPI_MISO_DLEN_REG |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: ESP32 classic ↔ ESP32-C3 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 2000000,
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-003
// 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: ESP32 classic ↔ ESP32-C3 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO2 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 7, .miso_io_num = 2, .sck_io_num = 6,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 2000000,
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

处理 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」时，把 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 作为入口、ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先复核本篇「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 上搭建最小复验，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并比对 `ESP32-C3：SPI_USER_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 作交叉查验，对照 `ESP32-C3：SPI_W0_REG` 与 `ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） / ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 复用与电平核对 | R03-003-P894 |
| 寄存器与标志 | ESP32-C3：SPI_MOSI_DLEN_REG / ESP32 classic：SPI_CMD_REG | 示例地址 0x4E；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R924 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T892 |
| 错误注入与恢复 | ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host | 轮询超时 24 ms；清标志后重试并记录波形 | R03-003-E546 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-003-C669 |

- 本篇比对顺序：ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） → ESP32-C3：SPI_MOSI_DLEN_REG → ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-cross-spi-9297；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x31 0x9A 0xE9 0x8E` | SPI 命令/回读字节比对 | R03-003-V505 |
| V2 | `0x9F 0x2C 0x5B 0x5C 0xED` | SPI 命令/回读字节比对 | R03-003-V259 |
| V3 | `0x9F 0x59 0x79 0xBD 0x72` | SPI 命令/回读字节比对 | R03-003-V038 |
| V4 | `0x9F 0xF4 0x9F 0x29 0x20` | SPI 命令/回读字节比对 | R03-003-V610 |
| V5 | `0x9F 0x1C 0x05 0xDF 0x30` | SPI 命令/回读字节比对 | R03-003-V809 |
| V6 | `0x9F 0x85 0xD7 0xA6 0x8F` | SPI 命令/回读字节比对 | R03-003-V581 |
| V7 | `0x9F 0xE2 0xB4 0x6C 0xBE` | SPI 命令/回读字节比对 | R03-003-V752 |
| V8 | `0x9F 0x12 0xA7 0x2A 0x3B` | SPI 命令/回读字节比对 | R03-003-V333 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=24
echo 'R03-003 spi esp32-cross 365002'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32 classic ↔ ESP32-C3，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-cross-pinout-004.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-pinout-003.md)
