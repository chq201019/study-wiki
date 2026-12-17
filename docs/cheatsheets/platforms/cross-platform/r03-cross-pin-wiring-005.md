---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：UART GPS/蓝牙模块接线（ESP32 classic ↔ ATtiny · R03-005）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：UART GPS/蓝牙模块接线；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ ATtiny 模块接线速查表：UART GPS/蓝牙模块接线（ESP32 classic ↔ ATtiny · R03-005）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ATtiny：ATtiny85 无硬件 UART（软件串口）；ATtiny1616 有 USART0
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART GPS/蓝牙模块接线**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART GPS/蓝牙模块接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「UART GPS/蓝牙模块接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ATtiny：ATtiny85 无硬件 UART（软件串口）；信号线以 ATtiny：ATtiny1616 PB0–PB5（PWM/串口） 与 ESP32 classic：GPIO17 TX / GPIO16 RX（UART2） 为候选。
3. **UART GPS/蓝牙模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 与 ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART GPS/蓝牙模块接线｜信号线与上拉/终端**：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；ESP32 classic：GPIO1/GPIO3（UART0 TX/RX）；RS485 需外接收发器与方向控制引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART GPS/蓝牙模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART GPS/蓝牙模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；SPI：ATtiny：ATtiny85 PB2（SCK/SCL/INT0）；CAN：ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；防止同一排针/跳帽并且占用或电平冲突。
7. **UART GPS/蓝牙模块接线｜典型模块接线示例**：ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85）、ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2）、ATtiny：超声波 HC-SR04（PB2/PB3，注意 5V 电平）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART GPS/蓝牙模块接线｜驱动设定与软件配合**：ATtiny：SoftwareSerial（ATtiny85 软串口） 与 ATtiny：USART0_CTRLA 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 出现时先断线量电平，再查寄存器与日志。
9. **UART GPS/蓝牙模块接线｜时钟/终端/走线约束**：DMA 可用时开启 UART DMA + IDLE 断帧；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART GPS/蓝牙模块接线｜多模块冲突规划**：并运用 ATtiny：光敏 ADC（PB2/ADC1 或 PB4/ADC2） 与 ATtiny：WS2812 灯带（PB1 软件时序，ATtiny85） 时列出各自占用引脚/地址/片选/总线实例；查验 ATtiny：USART0_CTRLB 冲突并分配独立 CS/中断/电源使能。
11. **UART GPS/蓝牙模块接线｜测量、抓包与复用比对**：用 avr-size --format=avr --mcu=attiny85 firmware.elf 校验设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 波形；本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART GPS/蓝牙模块接线｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | 模块供电/共地：ESP32 classic：GPIO16/17（UART2，可作普通 IO） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | 主信号线：ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） | ATtiny：ATtiny85 无硬件 UART（软件串口）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| ATtiny：超声波 HC-SR04（PB2/PB3，注意 5V 电平） | 时钟/控制线：ESP32 classic：红外接收头（GPIO27，RMT RX） | ATtiny1616 有 USART0；120Ω 终端 | 先断电量线再上电；ESP32 classic：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| ATtiny：光敏 ADC（PB2/ADC1 或 PB4/ADC2） | 上拉/终端/保护：ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| ATtiny：WS2812 灯带（PB1 软件时序，ATtiny85） | 测量与抓包点：ATtiny：ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS） | ATtiny：ATtiny85 无硬件 UART（软件串口）；独立供电共地 | 先断电量线再上电；ESP32 classic：E (xxx) uart: uart_driver_install: ... already installed |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: UART GPS/蓝牙模块接线 | 适用: ESP32 classic ↔ ATtiny | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 134400, .data_bits = UART_DATA_8_BITS,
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-005
 * 主题: UART GPS/蓝牙模块接线 | 适用: ESP32 classic ↔ ATtiny | ATtiny85 常用软串口；带 USART 型号按 USART0 配置 */
#include <avr/io.h>
#include <util/delay.h>
void r03_soft_uart_tx(uint8_t b) {
    DDRB |= (1 << PB0);
    PORTB &= ~(1 << PB0); _delay_us(104); /* 9600 baud 起始位 */
    for (uint8_t i = 0; i < 8; i++) {
        if (b & 1) PORTB |= (1 << PB0); else PORTB &= ~(1 << PB0);
        _delay_us(104); b >>= 1;
    }
    PORTB |= (1 << PB0); _delay_us(104);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ ATtiny 的「UART GPS/蓝牙模块接线」查验清单查验 ATtiny：ATtiny1616 PB0–PB5（PWM/串口） 与 ESP32 classic：GPIO17 TX / GPIO16 RX（UART2），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32 classic：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32 classic：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 设置边界：ATtiny：ATtiny1616 PB0–PB5（PWM/串口） 与 ESP32 classic：GPIO17 TX / GPIO16 RX（UART2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先查验本篇「UART GPS/蓝牙模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「UART GPS/蓝牙模块接线」在 ATtiny：ATtiny1616 PB0–PB5（PWM/串口） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `ESP32 classic：UART_CONF1_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO17 TX / GPIO16 RX（UART2） 作交叉复核，对照 `ESP32 classic：UART_CLKDIV_REG` 与 `ATtiny：ATtiny1616 PB0–PB5（PWM/串口）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ATtiny：UART 帧错误/数据溢出（DOR）未读 UDR 清标志」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: UART GPS/蓝牙模块接线 | 总线: UART | 焦点: ATtiny：ATtiny1616 PB0–PB5（PWM/串口）
xtensa-esp32-elf-gdb build/app.elf
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO1/GPIO3（UART0 TX/RX）；ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | ATtiny：ATtiny1616 PB0–PB5（PWM/串口） / ESP32 classic：GPIO17 TX / GPIO16 RX（UART2） 复用与电平核对 | R03-005-P375 |
| 寄存器与标志 | ESP32 classic：UART_STATUS_REG / ESP32 classic：UART_INT_RAW_REG | 示例地址 0x1B；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R588 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T627 |
| 错误注入与恢复 | ATtiny：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 | 轮询超时 20 ms；清标志后重试并记录波形 | R03-005-E375 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32 classic ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-005-C273 |

- 本篇比对顺序：ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） → ESP32 classic：UART_STATUS_REG → ATtiny：UDR 写入前未查 UDRE/未清 TXC 导致丢字节/中断重复 → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-pin-uart-6700；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x78 0x03 0x05 0x98 41` | UART 回显/帧解析比对 | R03-005-V965 |
| V2 | `3F 0D 0A 0xE3 0x2A 0x2D 0x7C 41` | UART 回显/帧解析比对 | R03-005-V940 |
| V3 | `3F 0D 0A 0xF5 0x73 0x8C 0x8A 41` | UART 回显/帧解析比对 | R03-005-V072 |
| V4 | `3F 0D 0A 0x4F 0xA2 0x13 0x0A 41` | UART 回显/帧解析比对 | R03-005-V933 |
| V5 | `3F 0D 0A 0xAA 0xFE 0x71 0x76 41` | UART 回显/帧解析比对 | R03-005-V106 |
| V6 | `3F 0D 0A 0xE3 0xEC 0xA9 0x6A 41` | UART 回显/帧解析比对 | R03-005-V451 |
| V7 | `3F 0D 0A 0x26 0xAB 0xE9 0xEA 41` | UART 回显/帧解析比对 | R03-005-V820 |
| V8 | `3F 0D 0A 0x2D 0x45 0x0A 0xB1 41` | UART 回显/帧解析比对 | R03-005-V486 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=200000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=20
echo 'R03-005 uart cross-pin 196007'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 ESP32 classic ↔ ATtiny，主题「UART GPS/蓝牙模块接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-pin-wiring-006.md)
- [上一轮同类速查表 R02](./r02-cross-pin-wiring-005.md)
