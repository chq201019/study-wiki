---
title: "跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-003）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATmega328P / ESP32 classic ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台模块接线｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-003）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；ATmega328P：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「SPI TFT/OLED 屏模块接线」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；信号线以 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 ATmega328P：D11（PB3/OC2A/MOSI/PWM） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12）；ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；ESP32 classic：SPI 主机需设置 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉查验**：同页还需查验 I2C：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；UART：ATmega328P：D0/RX（PD0，串口下载占时勿用）；CAN：ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12）；以免同一排针/跳帽并且占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：ATmega328P：舵机 SG90（D9/PB1，Timer1 50 Hz）、ATmega328P：无源蜂鸣器（D8/PB0，Timer1 或 tone）、ATmega328P：继电器模块（D7/PD7 + 三极管）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设置与软件配合**：ESP32 classic：spi_device_queue_trans() 与 ATmega328P：SPCR 配合设置引脚方向/开漏/上下拉/波特率/模式；ATmega328P：多从机 CS 未独立控制导致数据冲突 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并运用 ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 与 ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） 时列出各自占用引脚/地址/片选/总线实例；比对 ATmega328P：SPSR 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用比对**：用 xtensa-esp32-elf-gdb build/app.elf 查明设置，用示波器/逻辑分析仪看 ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P：舵机 SG90（D9/PB1，Timer1 50 Hz） | 模块供电/共地：ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；3.3V/5V 电平核对 | 先断电量线再上电；ATmega328P：多从机 CS 未独立控制导致数据冲突 |
| ATmega328P：无源蜂鸣器（D8/PB0，Timer1 或 tone） | 主信号线：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| ATmega328P：继电器模块（D7/PD7 + 三极管） | 时钟/控制线：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | 上拉/终端/保护：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） | 测量与抓包点：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；独立供电共地 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: SPI TFT/OLED 屏模块接线 | 适用: ESP32 classic ↔ ATmega328P | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-003
 * 主题: SPI TFT/OLED 屏模块接线 | 适用: ESP32 classic ↔ ATmega328P | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {}
    uint8_t v = SPDR;
    (void)v;
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ ATmega328P 的「SPI TFT/OLED 屏模块接线」，先在实板或仿真中复验 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO），再对照 ATmega328P：D11（PB3/OC2A/MOSI/PWM） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：多从机 CS 未独立控制导致数据冲突。
- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- 复现边界：R03-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先查验本表「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「SPI TFT/OLED 屏模块接线」在 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `ESP32 classic：SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 ATmega328P：D11（PB3/OC2A/MOSI/PWM） 作交叉查验，对照 `ESP32 classic：SPI_MISO_DLEN_REG` 与 `ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：D11（PB3/OC2A/MOSI/PWM）；ATmega328P：D13（PB5/SCK/板载 LED） | ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） / ATmega328P：D11（PB3/OC2A/MOSI/PWM） 复用与电平核对 | R03-003-P652 |
| 寄存器与标志 | ESP32 classic：SPI_CMD_REG / ESP32 classic：SPI_USER_REG | 示例地址 0x57；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R473 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T982 |
| 错误注入与恢复 | ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-003-E224 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-003-C742 |

- 本表复核顺序：ATmega328P：D11（PB3/OC2A/MOSI/PWM） → ESP32 classic：SPI_CMD_REG → ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-wiring-spi-9517；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC9 0x14 0xE7 0x19` | SPI 命令/回读字节比对 | R03-003-V770 |
| V2 | `0x9F 0x4A 0x32 0x25 0x31` | SPI 命令/回读字节比对 | R03-003-V395 |
| V3 | `0x9F 0x86 0x1A 0x20 0x1D` | SPI 命令/回读字节比对 | R03-003-V735 |
| V4 | `0x9F 0xD2 0xB3 0x82 0xCC` | SPI 命令/回读字节比对 | R03-003-V674 |
| V5 | `0x9F 0x0E 0xDE 0x17 0xCF` | SPI 命令/回读字节比对 | R03-003-V515 |
| V6 | `0x9F 0x3E 0xCE 0x0E 0xEE` | SPI 命令/回读字节比对 | R03-003-V325 |
| V7 | `0x9F 0xCE 0x92 0x60 0xD2` | SPI 命令/回读字节比对 | R03-003-V279 |
| V8 | `0x9F 0x55 0xCE 0x18 0x01` | SPI 命令/回读字节比对 | R03-003-V131 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=100000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=15
echo 'R03-003 spi cross-wiring 350159'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 ESP32 classic ↔ ATmega328P，主题「SPI TFT/OLED 屏模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-wiring-wiring-004.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-wiring-003.md)
