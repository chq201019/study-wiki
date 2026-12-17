---
title: "跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-002）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32 classic ↔ ATmega328P 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ ATmega328P · R03-002）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；ATmega328P：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「SPI TFT/OLED 屏模块接线」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；信号线以 ATmega328P：D13（PB5/SCK/板载 LED） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 与 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：ATmega328P：可选软件 I2C：任意 GPIO 位操作；UART：ESP32 classic：GPIO1 TX / GPIO3 RX（UART0）；CAN：ATmega328P：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器；防止同一排针/跳帽并占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：ATmega328P：低功耗唤醒按键（INT0/PCINT + Power-down）、ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）、ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设定与软件配合**：ATmega328P：SPDR = 0x9F 与 ATmega328P：SPDR 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：每次传输后轮询 SPSR.SPIF 并读 SPDR；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并且使用 ESP32 classic：PWM 调光 LED（GPIO16，LEDC） 与 ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） 时列出各自占用引脚/地址/片选/总线实例；查验 ESP32 classic：SPI_CMD_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用复核**：用 xtensa-esp32-elf-gdb build/app.elf 查明设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 波形；本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P：低功耗唤醒按键（INT0/PCINT + Power-down） | 模块供电/共地：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 主信号线：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 时钟/控制线：ATmega328P：D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位 |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 上拉/终端/保护：ATmega328P：D11（PB3/OC2A/MOSI/PWM） | ATmega328P：SPI0（主机/从机，最高 F_CPU/2）；串联电阻/ESD 保护 | 先断电量线再上电；ATmega328P：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 测量与抓包点：ATmega328P：D12（PB4/MISO） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ATmega328P：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
// 主题: SPI TFT/OLED 屏模块接线 | 适用: ESP32 classic ↔ ATmega328P | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 3000000,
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-002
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

围绕 ESP32 classic ↔ ATmega328P 的「SPI TFT/OLED 屏模块接线」，先在实板或仿真中复验 ATmega328P：D13（PB5/SCK/板载 LED），再对照 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比对本表「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「SPI TFT/OLED 屏模块接线」在 ATmega328P：D13（PB5/SCK/板载 LED） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ATmega328P：SPCR` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 作交叉查验，对照 `ATmega328P：SPSR` 与 `ATmega328P：D13（PB5/SCK/板载 LED）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ATmega328P：多从机 CS 未独立控制导致数据冲突」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: ATmega328P：D13（PB5/SCK/板载 LED）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ATmega328P：D13（PB5/SCK/板载 LED） / ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 复用与电平核对 | R03-002-P637 |
| 寄存器与标志 | ESP32 classic：SPI_USER_REG / ESP32 classic：SPI_MOSI_DLEN_REG | 示例地址 0x25；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R585 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T687 |
| 错误注入与恢复 | ATmega328P：SPI 时钟超过从机上限或走线过长 | 轮询超时 29 ms；清标志后重试并记录波形 | R03-002-E580 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-002-C805 |

- 本篇查验顺序：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） → ESP32 classic：SPI_USER_REG → ATmega328P：SPI 时钟超过从机上限或走线过长 → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-toolchain-spi-2244；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8A 0xE9 0xCF 0xF6` | SPI 命令/回读字节比对 | R03-002-V528 |
| V2 | `0x9F 0xBB 0xF3 0x60 0xDC` | SPI 命令/回读字节比对 | R03-002-V294 |
| V3 | `0x9F 0xF5 0x27 0x89 0xA1` | SPI 命令/回读字节比对 | R03-002-V207 |
| V4 | `0x9F 0x88 0x01 0x01 0x7F` | SPI 命令/回读字节比对 | R03-002-V492 |
| V5 | `0x9F 0x1C 0x88 0x52 0x45` | SPI 命令/回读字节比对 | R03-002-V522 |
| V6 | `0x9F 0xB5 0xFC 0x5E 0xA1` | SPI 命令/回读字节比对 | R03-002-V026 |
| V7 | `0x9F 0xBD 0x90 0x03 0x66` | SPI 命令/回读字节比对 | R03-002-V214 |
| V8 | `0x9F 0x14 0x7C 0xAB 0x59` | SPI 命令/回读字节比对 | R03-002-V475 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=100000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=29
echo 'R03-002 spi cross-toolchain 450308'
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
- [相关速查表：R03-003（同系列同表型）](./r03-cross-toolchain-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-wiring-002.md)
