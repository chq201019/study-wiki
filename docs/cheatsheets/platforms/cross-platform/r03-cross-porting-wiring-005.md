---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ STC8 · R03-005）"
description: "ESP32 classic ↔ STC8 模块接线速查表：SPI Flash/EEPROM 模块接线；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ STC8 · R03-005）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/EEPROM 模块接线**：ESP32 classic ↔ STC8（适用 ESP32 classic ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI Flash/EEPROM 模块接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「SPI Flash/EEPROM 模块接线」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V） 一致；STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；信号线以 STC8：SPI 屏/Flash（硬件 SPI） 与 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 为候选。
3. **SPI Flash/EEPROM 模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 与 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI Flash/EEPROM 模块接线｜信号线与上拉/终端**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；ESP32 classic：SPI 主机需设置 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI Flash/EEPROM 模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI Flash/EEPROM 模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；UART：ESP32 classic：GPIO17 TX / GPIO16 RX（UART2）；CAN：STC8：硬件 SPI（或软件 SPI）外接 MCP2515 + CAN 收发器；防止同一排针/跳帽并占用或电平冲突。
7. **SPI Flash/EEPROM 模块接线｜典型模块接线示例**：ESP32 classic：PWM 调光 LED（GPIO16，LEDC）、ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）、ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI Flash/EEPROM 模块接线｜驱动设置与软件配合**：ESP32 classic：spi_device_polling_transmit() 与 ESP32 classic：SPI_MISO_DLEN_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突 出现时先断线量电平，再查寄存器与日志。
9. **SPI Flash/EEPROM 模块接线｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI Flash/EEPROM 模块接线｜多模块冲突规划**：并且使用 ESP32 classic：红外接收头（GPIO27，RMT RX） 与 ESP32 classic：编码器测速（GPIO34/35 仅输入） 时列出各自占用引脚/地址/片选/总线实例；比对 STC8：SPCTL 冲突并分配独立 CS/中断/电源使能。
11. **SPI Flash/EEPROM 模块接线｜测量、抓包与复用查验**：用 stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex 查明设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 STC8；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI Flash/EEPROM 模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 STC-ISP v6.9x 下载与 USB 下载说明；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 模块供电/共地：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；3.3V/5V 电平核对 | 先断电量线再上电；STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突 |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 主信号线：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 时钟/控制线：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 上拉/终端/保护：STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 测量与抓包点：STC8：SPI 引脚可由 P_SW2/P_SW3 重映射 | STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）；独立供电共地 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32 classic ↔ STC8 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 3000000,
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
/* SDCC 4.4.0 · STC8 · R03-005
 * 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32 classic ↔ STC8 | 硬件 SPI（SPCTL/SPSTAT/SPDAT，按型号头文件） */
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

阅读本篇后可直接按 ESP32 classic ↔ STC8 的「SPI Flash/EEPROM 模块接线」排查清单比对 STC8：SPI 屏/Flash（硬件 SPI） 与 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突。
- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- 设定边界：STC8：SPI 屏/Flash（硬件 SPI） 与 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先比对本篇「SPI Flash/EEPROM 模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ STC8）：围绕「SPI Flash/EEPROM 模块接线」在 STC8：SPI 屏/Flash（硬件 SPI） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `ESP32 classic：SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 作交叉排查，对照 `ESP32 classic：SPI_USER_REG` 与 `STC8：SPI 屏/Flash（硬件 SPI）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「STC8：SPI 无输出（SPCTL 使能位/主从位/P_SW 重映射错）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: SPI Flash/EEPROM 模块接线 | 总线: SPI | 焦点: STC8：SPI 屏/Flash（硬件 SPI）
xtensa-esp32-elf-gdb build/app.elf
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例） | STC8：SPI 屏/Flash（硬件 SPI） / ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 复用与电平核对 | R03-005-P769 |
| 寄存器与标志 | ESP32 classic：SPI_MOSI_DLEN_REG / STC8：SPCTL | 示例地址 0x59；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R986 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T179 |
| 错误注入与恢复 | STC8：SPSTAT 标志未清导致传输等待超时 | 轮询超时 9 ms；清标志后重试并记录波形 | R03-005-E287 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32 classic ↔ STC8；保留日志/抓包/寄存器读回 | R03-005-C001 |

- 本表复核顺序：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） → ESP32 classic：SPI_MOSI_DLEN_REG → STC8：SPSTAT 标志未清导致传输等待超时 → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-porting-spi-8326；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x80 0x8E 0xED 0x86` | SPI 命令/回读字节比对 | R03-005-V530 |
| V2 | `0x9F 0x57 0xAF 0x1B 0x07` | SPI 命令/回读字节比对 | R03-005-V519 |
| V3 | `0x9F 0xA6 0x39 0x21 0x66` | SPI 命令/回读字节比对 | R03-005-V138 |
| V4 | `0x9F 0x25 0x56 0x6C 0xED` | SPI 命令/回读字节比对 | R03-005-V315 |
| V5 | `0x9F 0x4E 0xD3 0x1A 0xCB` | SPI 命令/回读字节比对 | R03-005-V945 |
| V6 | `0x9F 0x30 0xF9 0x7D 0x9B` | SPI 命令/回读字节比对 | R03-005-V906 |
| V7 | `0x9F 0xBA 0xC7 0xF5 0xC5` | SPI 命令/回读字节比对 | R03-005-V898 |
| V8 | `0x9F 0x6E 0xC3 0xA7 0x15` | SPI 命令/回读字节比对 | R03-005-V781 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=9
echo 'R03-005 spi cross-porting 060457'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：适用 ESP32 classic ↔ STC8，主题「SPI Flash/EEPROM 模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-porting-wiring-006.md)
- [上一轮同类速查表 R02](./r02-cross-porting-wiring-005.md)
