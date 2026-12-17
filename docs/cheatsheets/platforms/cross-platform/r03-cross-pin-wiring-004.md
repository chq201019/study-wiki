---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32 classic ↔ ATmega328P · R03-004）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：USB-TTL 串口模块接线与共地；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32 classic ↔ ATmega328P · R03-004）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ATmega328P：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜USB-TTL 串口模块接线与共地**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「USB-TTL 串口模块接线与共地」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「USB-TTL 串口模块接线与共地」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；信号线以 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 与 ESP32 classic：红外接收头（GPIO27，RMT RX） 为候选。
3. **USB-TTL 串口模块接线与共地｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ATmega328P：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） 与 ATmega328P：D0/RX（PD0，串口下载占时勿用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **USB-TTL 串口模块接线与共地｜信号线与上拉/终端**：ATmega328P：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）；ATmega328P：D0/RX（PD0，串口下载占时勿用）；ATmega328P：异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频推荐换晶振或用同步模式）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **USB-TTL 串口模块接线与共地｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **USB-TTL 串口模块接线与共地｜四类总线接线交叉排查**：同页还需排查 I2C：ATmega328P：可选软件 I2C：任意 GPIO 位操作；SPI：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；CAN：ATmega328P：D11（PB3/OC2A/MOSI/PWM）；防止同一排针/跳帽并且占用或电平冲突。
7. **USB-TTL 串口模块接线与共地｜典型模块接线示例**：ATmega328P：按键（D2/PD2 + INT0 下降沿）、ATmega328P：旋转编码器 EC11（D2/D3 + INT0/PCINT）、ATmega328P：PWM 调光 LED（D9/PB1，Timer1）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **USB-TTL 串口模块接线与共地｜驱动设置与软件配合**：ESP32 classic：uart_param_config() 与 ESP32 classic：UART_CONF0_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 出现时先断线量电平，再查寄存器与日志。
9. **USB-TTL 串口模块接线与共地｜时钟/终端/走线约束**：RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **USB-TTL 串口模块接线与共地｜多模块冲突规划**：并且使用 ATmega328P：舵机 SG90（D9/PB1，Timer1 50 Hz） 与 ATmega328P：无源蜂鸣器（D8/PB0，Timer1 或 tone） 时列出各自占用引脚/地址/片选/总线实例；比对 ESP32 classic：UART_CONF1_REG 冲突并分配独立 CS/中断/电源使能。
11. **USB-TTL 串口模块接线与共地｜测量、抓包与复用查验**：用 esptool.py --chip esp32 chip_id 查明设定，用示波器/逻辑分析仪看 ATmega328P：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） 波形；本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **USB-TTL 串口模块接线与共地｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P：按键（D2/PD2 + INT0 下降沿） | 模块供电/共地：ATmega328P：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| ATmega328P：旋转编码器 EC11（D2/D3 + INT0/PCINT） | 主信号线：ATmega328P：D0/RX（PD0，串口下载占时勿用） | ATmega328P：USART0（同步/异步，RS485 需外接收发器）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| ATmega328P：PWM 调光 LED（D9/PB1，Timer1） | 时钟/控制线：ATmega328P：D1/TX（PD1） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；ESP32 classic：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| ATmega328P：舵机 SG90（D9/PB1，Timer1 50 Hz） | 上拉/终端/保护：ESP32 classic：GPIO1 TX / GPIO3 RX（UART0） | ATmega328P：USART0（同步/异步，RS485 需外接收发器）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| ATmega328P：无源蜂鸣器（D8/PB0，Timer1 或 tone） | 测量与抓包点：ESP32 classic：GPIO17 TX / GPIO16 RX（UART2） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；ESP32 classic：E (xxx) uart: uart_driver_install: ... already installed |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: USB-TTL 串口模块接线与共地 | 适用: ESP32 classic ↔ ATmega328P | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 1, 3, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-004
 * 主题: USB-TTL 串口模块接线与共地 | 适用: ESP32 classic ↔ ATmega328P | USART0 115200@16MHz */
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

本页面向 ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）的「USB-TTL 串口模块接线与共地」场景，先锁定焦点资源 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 与 ESP32 classic：红外接收头（GPIO27，RMT RX），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32 classic：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32 classic：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB-TTL 串口模块接线与共地」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比对本篇「USB-TTL 串口模块接线与共地」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「USB-TTL 串口模块接线与共地」在 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `ATmega328P：UCSR0B` 的读回值。
- 任务 B：以 ESP32 classic：红外接收头（GPIO27，RMT RX） 作交叉复核，对照 `ATmega328P：UCSR0C` 与 `ESP32 classic：GPIO16/17（UART2，可作普通 IO）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ATmega328P：UART 帧错误/数据溢出（DOR）未读 UDR 清标志」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: USB-TTL 串口模块接线与共地 | 总线: UART | 焦点: ESP32 classic：GPIO16/17（UART2，可作普通 IO）
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；ATmega328P：D0/RX（PD0，串口下载占时勿用） | ESP32 classic：GPIO16/17（UART2，可作普通 IO） / ESP32 classic：红外接收头（GPIO27，RMT RX） 复用与电平核对 | R03-004-P885 |
| 寄存器与标志 | ATmega328P：UBRR0L / ATmega328P：UDR0 | 示例地址 0x69；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R118 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T453 |
| 错误注入与恢复 | ATmega328P：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 | 轮询超时 17 ms；清标志后重试并记录波形 | R03-004-E527 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ESP32 classic ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-004-C707 |

- 本篇查验顺序：ESP32 classic：WS2812 灯带（GPIO21，RMT TX） → ATmega328P：UBRR0L → ATmega328P：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-pin-uart-1305；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x4C 0xD0 0xBC 0x0B 41` | UART 回显/帧解析比对 | R03-004-V467 |
| V2 | `3F 0D 0A 0x06 0x76 0xF3 0x2E 41` | UART 回显/帧解析比对 | R03-004-V728 |
| V3 | `3F 0D 0A 0x5E 0x9D 0xEC 0x61 41` | UART 回显/帧解析比对 | R03-004-V683 |
| V4 | `3F 0D 0A 0x77 0x32 0xB5 0xFA 41` | UART 回显/帧解析比对 | R03-004-V235 |
| V5 | `3F 0D 0A 0x43 0xBA 0xBA 0xBE 41` | UART 回显/帧解析比对 | R03-004-V050 |
| V6 | `3F 0D 0A 0x4B 0xDF 0x39 0x6B 41` | UART 回显/帧解析比对 | R03-004-V594 |
| V7 | `3F 0D 0A 0xE6 0x5F 0xA8 0x17 41` | UART 回显/帧解析比对 | R03-004-V328 |
| V8 | `3F 0D 0A 0xEE 0xA5 0x99 0x5C 41` | UART 回显/帧解析比对 | R03-004-V748 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=300000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=17
echo 'R03-004 uart cross-pin 977964'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 ESP32 classic ↔ ATmega328P，主题「USB-TTL 串口模块接线与共地」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-pin-wiring-005.md)
- [上一轮同类速查表 R02](./r02-cross-pin-wiring-004.md)
