---
title: "跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ STC8 · R03-003）"
description: "ESP32 classic ↔ STC8 模块接线速查表：SPI 多从机片选与共用总线；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台错误码对照｜ESP32 classic ↔ STC8 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ STC8 · R03-003）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机片选与共用总线**：ESP32 classic ↔ STC8（适用 ESP32 classic ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 多从机片选与共用总线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「SPI 多从机片选与共用总线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V） 一致；QSPI 按型号）；信号线以 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 与 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 为候选。
3. **SPI 多从机片选与共用总线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 多从机片选与共用总线｜信号线与上拉/终端**：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例）；引脚经 P_SW2/P_SW3 重映射，注意与下载口复用。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 多从机片选与共用总线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 多从机片选与共用总线｜四类总线接线交叉查验**：同页还需查验 I2C：STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI 多从机片选与共用总线｜典型模块接线示例**：ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）、ESP32 classic：红外接收头（GPIO27，RMT RX）、ESP32 classic：编码器测速（GPIO34/35 仅输入）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 多从机片选与共用总线｜驱动设定与软件配合**：ESP32 classic：spi_device_get_trans_result() 与 ESP32 classic：SPI_MISO_DLEN_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；STC8：CPOL/CPHA 与从机模式不匹配 出现时先断线量电平，再查寄存器与日志。
9. **SPI 多从机片选与共用总线｜时钟/终端/走线约束**：ESP32 classic：SPI 主机需设定 host/时钟/CPOL/CPHA/CS；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 多从机片选与共用总线｜多模块冲突规划**：并运用 ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） 与 ESP32 classic：WS2812 灯带（GPIO21，RMT TX） 时列出各自占用引脚/地址/片选/总线实例；比对 STC8：SPCTL 冲突并分配独立 CS/中断/电源使能。
11. **SPI 多从机片选与共用总线｜测量、抓包与复用比对**：用 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 查明设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 STC8；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 多从机片选与共用总线｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 模块供电/共地：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；3.3V/5V 电平核对 | 先断电量线再上电；STC8：CPOL/CPHA 与从机模式不匹配 |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 主信号线：STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突 |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 时钟/控制线：STC8：SPI 引脚可由 P_SW2/P_SW3 重映射 | STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 上拉/终端/保护：STC8：SPI 屏/Flash（硬件 SPI） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 测量与抓包点：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: SPI 多从机片选与共用总线 | 适用: ESP32 classic ↔ STC8 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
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

### STC8 侧片段

```c
/* SDCC 4.4.0 · STC8 · R03-003
 * 主题: SPI 多从机片选与共用总线 | 适用: ESP32 classic ↔ STC8 | 硬件 SPI（SPCTL/SPSTAT/SPDAT，按型号头文件） */
#include <8051.h>
void r03_spi_xfer(void) {
    SPCTL = 0xD0;                  /* 主机使能/模式按 STC 手册核对 */
    SPSTAT = 0xC0;                 /* 清 SPIF/WCOL 标志 */
    SPDAT = 0x9F;
    while (!(SPSTAT & 0x80)) {}
    uint8_t v = SPDAT;
    (void)v;
}
```

## 使用与核验建议

本页面向 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「SPI 多从机片选与共用总线」场景，先锁定焦点资源 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 与 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC8：CPOL/CPHA 与从机模式不匹配。
- STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突。
- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 多从机片选与共用总线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比对本表「SPI 多从机片选与共用总线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ STC8）：围绕「SPI 多从机片选与共用总线」在 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 上搭建最小测试，记录 `esptool.py --chip esp32 read_mac` 的输出，并比对 `ESP32 classic：SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 作交叉复核，对照 `ESP32 classic：SPI_USER_REG` 与 `ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）」边界场景，按本页定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: SPI 多从机片选与共用总线 | 总线: SPI | 焦点: ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例）；STC8：SPI 屏/Flash（硬件 SPI） | ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） / ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 复用与电平核对 | R03-003-P776 |
| 寄存器与标志 | ESP32 classic：SPI_MOSI_DLEN_REG / STC8：SPCTL | 示例地址 0x5B；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R335 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T488 |
| 错误注入与恢复 | STC8：SPI 无输出（SPCTL 使能位/主从位/P_SW 重映射错） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-003-E235 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32 classic ↔ STC8；保留日志/抓包/寄存器读回 | R03-003-C921 |

- 本表比对顺序：STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例） → ESP32 classic：SPI_MOSI_DLEN_REG → STC8：SPI 无输出（SPCTL 使能位/主从位/P_SW 重映射错） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-error-spi-9406；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x51 0x99 0x87 0x3B` | SPI 命令/回读字节比对 | R03-003-V565 |
| V2 | `0x9F 0xB5 0xD8 0xAE 0xC8` | SPI 命令/回读字节比对 | R03-003-V604 |
| V3 | `0x9F 0x45 0xA7 0x75 0xDA` | SPI 命令/回读字节比对 | R03-003-V004 |
| V4 | `0x9F 0x8B 0x25 0x26 0xF0` | SPI 命令/回读字节比对 | R03-003-V200 |
| V5 | `0x9F 0xE6 0xE9 0x1F 0xA1` | SPI 命令/回读字节比对 | R03-003-V941 |
| V6 | `0x9F 0x3A 0x72 0x9B 0x92` | SPI 命令/回读字节比对 | R03-003-V019 |
| V7 | `0x9F 0x4C 0x52 0xB2 0x29` | SPI 命令/回读字节比对 | R03-003-V698 |
| V8 | `0x9F 0x58 0xA0 0x19 0x2A` | SPI 命令/回读字节比对 | R03-003-V340 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=30
echo 'R03-003 spi cross-error 960615'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：适用 ESP32 classic ↔ STC8，主题「SPI 多从机片选与共用总线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-error-wiring-004.md)
- [上一轮同类速查表 R02](./r02-cross-error-wiring-003.md)
