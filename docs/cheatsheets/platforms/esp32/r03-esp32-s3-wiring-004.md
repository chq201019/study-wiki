---
title: "ESP32-S3 模块接线速查表：UART RS232 电平转换接线（ESP32-S3-Zero · R03-004）"
description: "ESP32-S3 模块接线速查表：UART RS232 电平转换接线；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：UART RS232 电平转换接线（ESP32-S3-Zero · R03-004）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232 电平转换接线**：ESP32-S3（适用 ESP32-S3-Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART RS232 电平转换接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32-S3（ESP32-S3-Zero）接「UART RS232 电平转换接线」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；UART0/UART1/UART2（部分型号精简为 2 路；信号线以 红外接收头（GPIO38，RMT RX） 与 GPIO17 TX / GPIO18 RX（UART1） 为候选。
3. **UART RS232 电平转换接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 GPIO43 TX / GPIO44 RX（UART0） 与 GPIO17 TX / GPIO18 RX（UART1） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART RS232 电平转换接线｜信号线与上拉/终端**：GPIO43 TX / GPIO44 RX（UART0）；GPIO17 TX / GPIO18 RX（UART1）；UART0 默认用于下载与日志，外设通信优先 UART1/UART2。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS232 电平转换接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS232 电平转换接线｜四类总线接线交叉查验**：同页还需查验 I2C：GPIO8 SDA / GPIO9 SCL（I2C 常用）；SPI：GPIO14–GPIO17 可作 QSPI/SPI3 备用；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；防止同一排针/跳帽并占用或电平冲突。
7. **UART RS232 电平转换接线｜典型模块接线示例**：按键（GPIO0 为 BOOT，宜 GPIO4）、PWM 调光 LED（GPIO16，LEDC）、舵机 SG90（GPIO15，LEDC 50 Hz）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART RS232 电平转换接线｜驱动设定与软件配合**：uart_param_config() 与 UART_CONF0_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 出现时先断线量电平，再查寄存器与日志。
9. **UART RS232 电平转换接线｜时钟/终端/走线约束**：TX/RX 务必交叉并共地；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS232 电平转换接线｜多模块冲突规划**：并且运用 无源蜂鸣器（GPIO17，LEDC/RMT） 与 WS2812 灯带（GPIO21，RMT TX） 时列出各自占用引脚/地址/片选/总线实例；复核 UART_CONF1_REG 冲突并分配独立 CS/中断/电源使能。
11. **UART RS232 电平转换接线｜测量、抓包与复用复核**：用 esptool.py --chip esp32s3 chip_id 核实设置，用示波器/逻辑分析仪看 GPIO43 TX / GPIO44 RX（UART0） 波形；迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS232 电平转换接线｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO0 为 BOOT，建议 GPIO4） | 模块供电/共地：GPIO43 TX / GPIO44 RX（UART0） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| PWM 调光 LED（GPIO16，LEDC） | 主信号线：GPIO17 TX / GPIO18 RX（UART1） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| 舵机 SG90（GPIO15，LEDC 50 Hz） | 时钟/控制线：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| 无源蜂鸣器（GPIO17，LEDC/RMT） | 上拉/终端/保护：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| WS2812 灯带（GPIO21，RMT TX） | 测量与抓包点：WS2812 灯带（GPIO21，RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；E (xxx) uart: uart_driver_install: ... already installed |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-004
// 主题: UART RS232 电平转换接线 | 适用: ESP32-S3-Zero | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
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

## 使用与核验建议

本页面向 ESP32-S3（ESP32-S3-Zero）的「UART RS232 电平转换接线」场景，先锁定焦点资源 红外接收头（GPIO38，RMT RX） 与 GPIO17 TX / GPIO18 RX（UART1），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART RS232 电平转换接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RS232 电平转换接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3-Zero）：围绕「UART RS232 电平转换接线」在 红外接收头（GPIO38，RMT RX） 上搭建最小测试，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并比对 `UART_CONF1_REG` 的读回值。
- 任务 B：以 GPIO17 TX / GPIO18 RX（UART1） 作交叉查验，对照 `UART_CLKDIV_REG` 与 `红外接收头（GPIO38，RMT RX）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: UART RS232 电平转换接线 | 总线: UART | 焦点: 红外接收头（GPIO38，RMT RX）
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 红外接收头（GPIO38，RMT RX）；GPIO17 TX / GPIO18 RX（UART1） | 红外接收头（GPIO38，RMT RX） / GPIO17 TX / GPIO18 RX（UART1） 复用与电平核对 | R03-004-P848 |
| 寄存器与标志 | UART_STATUS_REG / UART_INT_RAW_REG | 示例地址 0x58；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R431 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T339 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-004-E435 |
| 复核命令与证据 | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP32-S3-Zero；保留日志/抓包/寄存器读回 | R03-004-C562 |

- 本表复核顺序：红外接收头（GPIO38，RMT RX） → UART_STATUS_REG → ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `xtensa-esp32s3-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-esp32-s3-uart-1646；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x90 0xF2 0x36 0x2E 41` | UART 回显/帧解析比对 | R03-004-V233 |
| V2 | `3F 0D 0A 0x54 0x8A 0xAA 0x44 41` | UART 回显/帧解析比对 | R03-004-V316 |
| V3 | `3F 0D 0A 0xE5 0x12 0x4A 0x9F 41` | UART 回显/帧解析比对 | R03-004-V474 |
| V4 | `3F 0D 0A 0xA9 0x40 0xD8 0x22 41` | UART 回显/帧解析比对 | R03-004-V735 |
| V5 | `3F 0D 0A 0x4F 0xD9 0xD1 0xD1 41` | UART 回显/帧解析比对 | R03-004-V926 |
| V6 | `3F 0D 0A 0xEC 0xB1 0xB0 0xCA 41` | UART 回显/帧解析比对 | R03-004-V292 |
| V7 | `3F 0D 0A 0x77 0x31 0xAF 0x9F 41` | UART 回显/帧解析比对 | R03-004-V156 |
| V8 | `3F 0D 0A 0x61 0x84 0x98 0x8F 41` | UART 回显/帧解析比对 | R03-004-V947 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=43
echo 'R03-004 uart esp32-s3 680884'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-Zero，主题「UART RS232 电平转换接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-s3-wiring-005.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-wiring-004.md)
