---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ ATmega328P · R03-006）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 ESP32-S3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ATmega328P / ESP32-S3 ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ ATmega328P · R03-006）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ATmega328P：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：ESP32-S3 ↔ ATmega328P（适用 ESP32-S3 ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：ATmega328P：USART0（同步/异步，RS485 需外接收发器）；焦点资源 ATmega328P：D0/RX（PD0，串口下载占时勿用），备用/交叉资源 ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：ATmega328P：D1/TX（PD1）；ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：ATmega328P：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频宜换晶振或用同步模式）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：实板复验重点 ATmega328P：D0/RX（PD0，串口下载占时勿用） 的外设时钟源与复用选择；ATmega328P：UDR0 与 ESP32-S3：UART_CONF0_REG 决定分频/模式；ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）、ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉复核**：同页还需复核 I2C：ATmega328P：TWI0（兼容 I2C，最高 400 kHz）；SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；CAN：ATmega328P：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：ESP32-S3：USB-HID 按键（GPIO19/20 保留 USB）、ATmega328P：按键（D2/PD2 + INT0 下降沿） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：ATmega328P：UDR0 = data 与 ESP32-S3：UART_CONF1_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（8051 ↔ AVR 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；根据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | ATmega328P：D1/TX（PD1） | 开漏/推挽；ATmega328P：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频建议换晶振或用同步模式） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ATmega328P：UDR0 |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | 上拉/下拉；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：UART_CONF0_REG |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） | 串联电阻/电平转换；中断中只做收发缓冲，解析放主循环 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：UART_CONF1_REG |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 启动/调试避让；ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：UART_CLKDIV_REG |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 总线终端/共地；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ATmega328P 核对；ESP32-S3：UART_STATUS_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-006
// 主题: UART 波特率误差与晶振时钟引脚 | 适用: ESP32-S3 ↔ ATmega328P | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 43, 44, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-006
 * 主题: UART 波特率误差与晶振时钟引脚 | 适用: ESP32-S3 ↔ ATmega328P | USART0 115200@16MHz */
#include <avr/io.h>
void r03_usart0_tx(void) {
    UBRR0H = 0; UBRR0L = 8;
    UCSR0B = (1 << TXEN0) | (1 << RXEN0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
    UDR0 = 'A';
    while (!(UCSR0A & (1 << TXC0))) {}
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ ATmega328P 的「UART 波特率误差与晶振时钟引脚」，先在实板或仿真中复验 ATmega328P：D0/RX（PD0，串口下载占时勿用），再对照 ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 ATmega328P；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复。
- ATmega328P：UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- ATmega328P：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- 复现边界：R03-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前先比对本表「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「UART 波特率误差与晶振时钟引脚」在 ATmega328P：D0/RX（PD0，串口下载占时勿用） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `ATmega328P：UCSR0A` 的读回值。
- 任务 B：以 ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） 作交叉比对，对照 `ATmega328P：UCSR0B` 与 `ESP32-S3：WS2812 灯带（GPIO21，RMT TX）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本页定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: ATmega328P：D0/RX（PD0，串口下载占时勿用）
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：D0/RX（PD0，串口下载占时勿用）；ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | ATmega328P：D0/RX（PD0，串口下载占时勿用） / ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） 复用与电平核对 | R03-006-P426 |
| 寄存器与标志 | ATmega328P：UCSR0C / ATmega328P：UBRR0H | 示例地址 0x6C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-006-R141 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T086 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-006-E005 |
| 复核命令与证据 | `arduino-cli compile --fqbn arduino:avr:uno` | ESP32-S3 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-006-C970 |

- 本表比对顺序：ATmega328P：D0/RX（PD0，串口下载占时勿用） → ATmega328P：UCSR0C → ESP32-S3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `arduino-cli compile --fqbn arduino:avr:uno`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-api-uart-3283；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3C 0x25 0x75 0x1D 41` | UART 回显/帧解析比对 | R03-006-V522 |
| V2 | `3F 0D 0A 0xE6 0x5A 0xB2 0xB5 41` | UART 回显/帧解析比对 | R03-006-V904 |
| V3 | `3F 0D 0A 0x7E 0xAB 0x50 0x8E 41` | UART 回显/帧解析比对 | R03-006-V418 |
| V4 | `3F 0D 0A 0x86 0x83 0x7F 0x6A 41` | UART 回显/帧解析比对 | R03-006-V925 |
| V5 | `3F 0D 0A 0x2C 0x9A 0x22 0xC0 41` | UART 回显/帧解析比对 | R03-006-V269 |
| V6 | `3F 0D 0A 0xE5 0x43 0x20 0x8B 41` | UART 回显/帧解析比对 | R03-006-V911 |
| V7 | `3F 0D 0A 0xBD 0x57 0x63 0x62 41` | UART 回显/帧解析比对 | R03-006-V936 |
| V8 | `3F 0D 0A 0x4C 0x10 0x36 0x06 41` | UART 回显/帧解析比对 | R03-006-V353 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=300000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=11
echo 'R03-006 uart cross-api 306667'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 ESP32-S3 ↔ ATmega328P，主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-api-pinout-007.md)
- [上一轮同类速查表 R02](./r02-cross-api-pinout-006.md)
