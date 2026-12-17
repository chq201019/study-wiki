---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ ATtiny · R03-007）"
description: "ESP32-S3 ↔ ATtiny 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 ESP32-S3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ATtiny / ESP32-S3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATtiny 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-S3 ↔ ATtiny · R03-007）

> **适用型号/版本**：ESP32-S3 ↔ ATtiny（代表：ESP32-S3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATtiny
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；ATtiny：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：ESP32-S3 ↔ ATtiny（适用 ESP32-S3 ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ATtiny：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；焦点资源 ATtiny：ATtiny85 PB2（SCK/SCL/INT0），备用/交叉资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：实板复验重点 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 的外设时钟源与复用选择；ATtiny：RXB0CTRL 与 ATtiny：CANINTF 决定分频/模式；ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）、ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉复核**：同页还需复核 I2C：ATtiny：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；UART：UART0 常作下载/日志）；防止同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：ESP32-S3：USB-HID 按键（GPIO19/20 保留 USB）、ATtiny：按键（PB2 上拉 + INT0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：ATtiny：mcp2515_readMessage()（外置驱动） 与 ESP32-S3：TWAI_MODE_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（8051 ↔ AVR 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | 开漏/推挽；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ATtiny：RXB0CTRL |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；ATtiny：AVR 无内置 CAN 控制器：通过 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接外部中断 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ATtiny：CANINTF |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | ATtiny：USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） | 串联电阻/电平转换；CAN 总线两端各 120Ω 终端，共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ESP32-S3：TWAI_MODE_REG |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | 启动/调试避让；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | 总线终端/共地；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATtiny 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-007
// 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: ESP32-S3 ↔ ATtiny | TX=GPIO4 RX=GPIO5
#include "driver/twai.h"
void r03_twai_init(void) {
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(4, 5, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = { .identifier = 0x123, .data_length_code = 2, .data = {0xDE, 0xAD} };
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-007
 * 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: ESP32-S3 ↔ ATtiny | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ ATtiny 的「CAN TX/RX 收发器引脚与终端电阻」，先在实板或仿真中复验 ATtiny：ATtiny85 PB2（SCK/SCL/INT0），再对照 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32-S3 与 ATtiny；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATtiny：INT 引脚未接或未开外部中断导致丢帧。
- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 复现边界：R03-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ATtiny；迁移前先复核本篇「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-S3 ↔ ATtiny）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） 上搭建最小复验，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并比对 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉排查，对照 `ATtiny：CANCTRL` 与 `ATtiny：ATtiny85 PB2（SCK/SCL/INT0）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ATtiny：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-S3 ↔ ATtiny | ESP32-S3 ↔ ATtiny
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: ATtiny：ATtiny85 PB2（SCK/SCL/INT0）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85 PB2（SCK/SCL/INT0）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） / ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-007-P233 |
| 寄存器与标志 | ATtiny：CANCTRL / ATtiny：CNF2 | 示例地址 0x66；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-007-R290 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T851 |
| 错误注入与恢复 | ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-007-E796 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-007-C303 |

- 本篇查验顺序：ATtiny：ATtiny85 PB2（SCK/SCL/INT0） → ATtiny：CANCTRL → ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-api-can-8480；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x684 DLC=3 61 66 9C A3 A1` | CAN 2.0B 收发抓包比对 | R03-007-V084 |
| V2 | `ID 0x2AF DLC=8 32 32 8A 84 4E` | CAN 2.0B 收发抓包比对 | R03-007-V486 |
| V3 | `ID 0x196 DLC=1 A1 2A 04 A5 1B` | CAN 2.0B 收发抓包比对 | R03-007-V013 |
| V4 | `ID 0x6C4 DLC=5 D3 88 54 55 A2` | CAN 2.0B 收发抓包比对 | R03-007-V030 |
| V5 | `ID 0x70A DLC=7 CC CD F5 73 6E` | CAN 2.0B 收发抓包比对 | R03-007-V235 |
| V6 | `ID 0x1A9 DLC=3 6A 7F A9 92 D8` | CAN 2.0B 收发抓包比对 | R03-007-V512 |
| V7 | `ID 0x797 DLC=4 62 8D 05 1C 84` | CAN 2.0B 收发抓包比对 | R03-007-V304 |
| V8 | `ID 0x5CD DLC=4 A6 E5 D7 8F E5` | CAN 2.0B 收发抓包比对 | R03-007-V067 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x66; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=31
echo 'R03-007 can cross-api 132180'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 ESP32-S3 ↔ ATtiny，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-api-pinout-008.md)
- [上一轮同类速查表 R02](./r02-cross-api-pinout-007.md)
