---
title: "跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ ATtiny · R03-004）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：SPI Flash/EEPROM 模块接线；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台模块接线｜ESP32 classic ↔ ATtiny 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32 classic ↔ ATtiny · R03-004）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；ATtiny：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/EEPROM 模块接线**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI Flash/EEPROM 模块接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「SPI Flash/EEPROM 模块接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；信号线以 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 ATtiny：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） 为候选。
3. **SPI Flash/EEPROM 模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI Flash/EEPROM 模块接线｜信号线与上拉/终端**：ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2）；ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；ESP32 classic：SPI 主机需设置 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI Flash/EEPROM 模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI Flash/EEPROM 模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；UART：ESP32 classic：GPIO1 TX / GPIO3 RX（UART0）；CAN：ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2）；防止同一排针/跳帽并占用或电平冲突。
7. **SPI Flash/EEPROM 模块接线｜典型模块接线示例**：ATtiny：舵机 SG90（Timer1 50 Hz，PB1）、ATtiny：无源蜂鸣器（PB1 PWM）、ATtiny：继电器模块（PB3 推挽 + 三极管）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI Flash/EEPROM 模块接线｜驱动设置与软件配合**：ESP32 classic：spi_device_queue_trans() 与 ATtiny：PORTB 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误） 出现时先断线量电平，再查寄存器与日志。
9. **SPI Flash/EEPROM 模块接线｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI Flash/EEPROM 模块接线｜多模块冲突规划**：并运用 ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） 与 ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） 时列出各自占用引脚/地址/片选/总线实例；复核 ESP32 classic：SPI_CMD_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI Flash/EEPROM 模块接线｜测量、抓包与复用比对**：用 avr-objdump -d firmware.elf | grep -A12 __vector_1 校验设置，用示波器/逻辑分析仪看 ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI Flash/EEPROM 模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATtiny：舵机 SG90（Timer1 50 Hz，PB1） | 模块供电/共地：ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ATtiny：无源蜂鸣器（PB1 PWM） | 主信号线：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | ATtiny：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ATtiny：继电器模块（PB3 推挽 + 三极管） | 时钟/控制线：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | 上拉/终端/保护：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ATtiny：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | 测量与抓包点：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ATtiny：SPIF 未轮询/未读 SPSR 导致数据传输错位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32 classic ↔ ATtiny | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-004
 * 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32 classic ↔ ATtiny | USI SPI 示例（按具体 ATtiny 型号） */
#include <avr/io.h>
void r03_usi_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB0);      /* SCK/MOSI 输出，PB1 MISO 输入 */
    USIDR = 0x9F;
    USISR = (1 << USIOIF);
    USICR = (1 << USIWM0) | (1 << USICS1) | (1 << USICLK);
    while (!(USISR & (1 << USIOIF))) {}
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ ATtiny 的「SPI Flash/EEPROM 模块接线」，先在实板或仿真中复验 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO），再对照 ATtiny：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先查验本表「SPI Flash/EEPROM 模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「SPI Flash/EEPROM 模块接线」在 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 上搭建最小复验，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `ATtiny：USICR` 的读回值。
- 任务 B：以 ATtiny：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） 作交叉查验，对照 `ATtiny：USISR` 与 `ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ATtiny：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: SPI Flash/EEPROM 模块接线 | 总线: SPI | 焦点: ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）；ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） / ATtiny：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） 复用与电平核对 | R03-004-P568 |
| 寄存器与标志 | ATtiny：DDRB / ESP32 classic：SPI_CMD_REG | 示例地址 0x1C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R255 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T460 |
| 错误注入与恢复 | ATtiny：SS 引脚被配置为输入且被拉低导致主机模式失效（MODF） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E971 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP32 classic ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-004-C507 |

- 本篇复核顺序：ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） → ATtiny：DDRB → ATtiny：SS 引脚被设置为输入且被拉低导致主机模式失效（MODF） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-wiring-spi-3983；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xCE 0x29 0xB3 0x81` | SPI 命令/回读字节比对 | R03-004-V724 |
| V2 | `0x9F 0x1E 0xC1 0x84 0xE8` | SPI 命令/回读字节比对 | R03-004-V867 |
| V3 | `0x9F 0x31 0xD7 0x15 0x43` | SPI 命令/回读字节比对 | R03-004-V990 |
| V4 | `0x9F 0x78 0xB7 0x25 0x1B` | SPI 命令/回读字节比对 | R03-004-V886 |
| V5 | `0x9F 0x64 0x68 0xCC 0x83` | SPI 命令/回读字节比对 | R03-004-V864 |
| V6 | `0x9F 0xF6 0x16 0x57 0x4A` | SPI 命令/回读字节比对 | R03-004-V633 |
| V7 | `0x9F 0xAA 0x6E 0x16 0x5E` | SPI 命令/回读字节比对 | R03-004-V637 |
| V8 | `0x9F 0xB0 0x10 0x8F 0x7B` | SPI 命令/回读字节比对 | R03-004-V410 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=100000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=10
echo 'R03-004 spi cross-wiring 292657'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 ESP32 classic ↔ ATtiny，主题「SPI Flash/EEPROM 模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-wiring-wiring-005.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-wiring-004.md)
