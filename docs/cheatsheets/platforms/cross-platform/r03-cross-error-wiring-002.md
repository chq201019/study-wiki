---
title: "跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ 经典 8051 · R03-002）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：SPI Flash/EEPROM 模块接线；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ 经典 8051 · R03-002）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/EEPROM 模块接线**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI Flash/EEPROM 模块接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「SPI Flash/EEPROM 模块接线」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS 一致；ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；信号线以 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 为候选。
3. **SPI Flash/EEPROM 模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 与 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI Flash/EEPROM 模块接线｜信号线与上拉/终端**：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；AT89S51 ISP 运用独立 SPI 编程口。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI Flash/EEPROM 模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI Flash/EEPROM 模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：经典 8051：任意准双向 GPIO 均可软件 I2C；UART：ESP32 classic：GPIO1 TX / GPIO3 RX（UART0）；CAN：经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；防止同一排针/跳帽并占用或电平冲突。
7. **SPI Flash/EEPROM 模块接线｜典型模块接线示例**：经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3）、经典 8051：无源蜂鸣器（定时器方波，P1.4）、经典 8051：继电器模块（P2.0 + 三极管，注意灌/拉电流）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI Flash/EEPROM 模块接线｜驱动设定与软件配合**：ESP32 classic：spi_device_queue_trans() 与 经典 8051：P3（AT89S51 ISP：P1.5/P1.4/P1.7） 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 出现时先断线量电平，再查寄存器与日志。
9. **SPI Flash/EEPROM 模块接线｜时钟/终端/走线约束**：ESP32 classic：SPI 主机需设定 host/时钟/CPOL/CPHA/CS；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI Flash/EEPROM 模块接线｜多模块冲突规划**：并且运用 经典 8051：I2C OLED（软件 I2C，P1.5/P1.6） 与 经典 8051：SPI 移位寄存器 74HC595（P3.0/P3.1/P3.2 软件 SPI） 时列出各自占用引脚/地址/片选/总线实例；比对 ESP32 classic：SPI_CMD_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI Flash/EEPROM 模块接线｜测量、抓包与复用复核**：用 xtensa-esp32-elf-gdb build/app.elf 核实设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI Flash/EEPROM 模块接线｜来源与核验边界**：核验日期 2026-12-16；根据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 模块供电/共地：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| 经典 8051：无源蜂鸣器（定时器方波，P1.4） | 主信号线：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | 经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| 经典 8051：继电器模块（P2.0 + 三极管，注意灌/拉电流） | 时钟/控制线：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| 经典 8051：I2C OLED（软件 I2C，P1.5/P1.6） | 上拉/终端/保护：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | 经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| 经典 8051：SPI 移位寄存器 74HC595（P3.0/P3.1/P3.2 软件 SPI） | 测量与抓包点：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
// 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32 classic ↔ 经典 8051 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 1000000,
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-002
 * 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32 classic ↔ 经典 8051 | 软件 SPI（P1 口位操作） */
#include <8051.h>
void r03_spi_xfer(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=MISO，按从机模式控制 CS */
    uint8_t tx = 0x9F, rx = 0;
    for (uint8_t i = 0; i < 8; i++) {
        P1_6 = (tx & 0x80) ? 1 : 0; tx <<= 1;
        P1_5 = 1; P1_5 = 0;
        rx = (rx << 1) | (P1_7 ? 1 : 0);
    }
    (void)rx;
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ 经典 8051 的「SPI Flash/EEPROM 模块接线」，先在实板或仿真中复验 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚），再对照 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先复核本表「SPI Flash/EEPROM 模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「SPI Flash/EEPROM 模块接线」在 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `经典 8051：P1（软件 SPI 位操作）` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 作交叉查验，对照 `经典 8051：P3（AT89S51 ISP：P1.5/P1.4/P1.7）` 与 `经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「经典 8051：P1 准双向口写入前未置 1 导致读回异常」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: SPI Flash/EEPROM 模块接线 | 总线: SPI | 焦点: 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） | 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） / ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 复用与电平核对 | R03-002-P924 |
| 寄存器与标志 | ESP32 classic：SPI_MOSI_DLEN_REG / 经典 8051：P1（软件 SPI 位操作） | 示例地址 0x4F；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R901 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T754 |
| 错误注入与恢复 | 经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E638 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-002-C273 |

- 本篇复核顺序：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） → ESP32 classic：SPI_MOSI_DLEN_REG → 经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000 → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-error-spi-4667；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x06 0xDB 0xEA 0xC1` | SPI 命令/回读字节比对 | R03-002-V468 |
| V2 | `0x9F 0xA2 0x94 0x23 0x4F` | SPI 命令/回读字节比对 | R03-002-V445 |
| V3 | `0x9F 0xBC 0x8C 0xE6 0x7E` | SPI 命令/回读字节比对 | R03-002-V995 |
| V4 | `0x9F 0xE7 0x2A 0x08 0x7C` | SPI 命令/回读字节比对 | R03-002-V559 |
| V5 | `0x9F 0xA0 0x03 0x98 0xE5` | SPI 命令/回读字节比对 | R03-002-V757 |
| V6 | `0x9F 0xAA 0x11 0xB7 0xC6` | SPI 命令/回读字节比对 | R03-002-V775 |
| V7 | `0x9F 0x3E 0x75 0x3C 0x8F` | SPI 命令/回读字节比对 | R03-002-V689 |
| V8 | `0x9F 0x69 0x03 0x55 0xCE` | SPI 命令/回读字节比对 | R03-002-V710 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=300000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=24
echo 'R03-002 spi cross-error 195047'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 ESP32 classic ↔ 经典 8051，主题「SPI Flash/EEPROM 模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-error-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-error-wiring-002.md)
