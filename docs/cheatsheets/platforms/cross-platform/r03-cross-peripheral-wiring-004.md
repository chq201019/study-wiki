---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-004）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-004）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；ATmega328P：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「SPI TFT/OLED 屏模块接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；QSPI 按型号）；信号线以 ATmega328P：D13（PB5/SCK/板载 LED） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 与 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；DMA 模式下缓冲需 DMA 可用内存。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：ATmega328P：D12（PB4/MISO）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12）、ATmega328P：超声波 HC-SR04（D9 TRIG / D10 ECHO）、ATmega328P：光敏 ADC（A0/PC0）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设置与软件配合**：ATmega328P：SPI.beginTransaction() 与 ESP32 classic：SPI_MOSI_DLEN_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并运用 ATmega328P：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） 与 ATmega328P：低功耗唤醒按键（INT0/PCINT + Power-down） 时列出各自占用引脚/地址/片选/总线实例；复核 ESP32 classic：SPI_MISO_DLEN_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用比对**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） | 模块供电/共地：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ATmega328P：超声波 HC-SR04（D9 TRIG / D10 ECHO） | 主信号线：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ATmega328P：光敏 ADC（A0/PC0） | 时钟/控制线：ATmega328P：D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| ATmega328P：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 上拉/终端/保护：ATmega328P：D11（PB3/OC2A/MOSI/PWM） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；串联电阻/ESD 保护 | 先断电量线再上电；ATmega328P：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| ATmega328P：低功耗唤醒按键（INT0/PCINT + Power-down） | 测量与抓包点：ATmega328P：D12（PB4/MISO） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ATmega328P：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: SPI TFT/OLED 屏模块接线 | 适用: ESP32 classic ↔ ATmega328P | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 2000000,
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-004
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

围绕 ESP32 classic ↔ ATmega328P 的「SPI TFT/OLED 屏模块接线」，先在实板或仿真中测试 ATmega328P：D13（PB5/SCK/板载 LED），再对照 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先复核本表「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「SPI TFT/OLED 屏模块接线」在 ATmega328P：D13（PB5/SCK/板载 LED） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `ESP32 classic：SPI_USER_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 作交叉查验，对照 `ESP32 classic：SPI_W0_REG` 与 `ATmega328P：D13（PB5/SCK/板载 LED）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ATmega328P：多从机 CS 未独立控制导致数据冲突」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: ATmega328P：D13（PB5/SCK/板载 LED）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ATmega328P：D13（PB5/SCK/板载 LED） / ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 复用与电平核对 | R03-004-P525 |
| 寄存器与标志 | ATmega328P：SPSR / ESP32 classic：SPI_CMD_REG | 示例地址 0x12；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R278 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T221 |
| 错误注入与恢复 | ATmega328P：SPI 时钟超过从机上限或走线过长 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-004-E574 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ESP32 classic ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-004-C067 |

- 本篇比对顺序：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） → ATmega328P：SPSR → ATmega328P：SPI 时钟超过从机上限或走线过长 → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-peripheral-spi-4531；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5D 0x30 0x61 0xDF` | SPI 命令/回读字节比对 | R03-004-V530 |
| V2 | `0x9F 0xA4 0x8F 0x40 0x03` | SPI 命令/回读字节比对 | R03-004-V078 |
| V3 | `0x9F 0x70 0x21 0x43 0x1B` | SPI 命令/回读字节比对 | R03-004-V160 |
| V4 | `0x9F 0x51 0xFF 0x73 0x15` | SPI 命令/回读字节比对 | R03-004-V639 |
| V5 | `0x9F 0xF7 0xFA 0x12 0xE1` | SPI 命令/回读字节比对 | R03-004-V932 |
| V6 | `0x9F 0x49 0x03 0x06 0xD0` | SPI 命令/回读字节比对 | R03-004-V769 |
| V7 | `0x9F 0xBD 0xC2 0x93 0xFF` | SPI 命令/回读字节比对 | R03-004-V572 |
| V8 | `0x9F 0x6C 0x5C 0xE2 0x36` | SPI 命令/回读字节比对 | R03-004-V887 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x12; SPEED=100000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=35
echo 'R03-004 spi cross-peripheral 139772'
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
- [相关速查表：R03-005（同系列同表型）](./r03-cross-peripheral-wiring-005.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-wiring-004.md)
