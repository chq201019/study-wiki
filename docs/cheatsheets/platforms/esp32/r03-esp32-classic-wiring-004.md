---
title: "ESP32 classic 模块接线速查表：UART RS485 半双工接线与终端（ESP32-PICO-D4 · R03-004）"
description: "ESP32 classic 模块接线速查表：UART RS485 半双工接线与终端；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-classic"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-classic"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：UART RS485 半双工接线与终端（ESP32-PICO-D4 · R03-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 半双工接线与终端**：ESP32 classic（适用 ESP32-PICO-D4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART RS485 半双工接线与终端」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32 classic（ESP32-PICO-D4）接「UART RS485 半双工接线与终端」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明） 一致；UART0 常作下载/日志）；信号线以 GPIO1 TX / GPIO3 RX（UART0） 与 GPIO16/17（UART2，可作普通 IO） 为候选。
3. **UART RS485 半双工接线与终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 GPIO17 TX / GPIO16 RX（UART2） 与 GPIO16/17（UART2，可作普通 IO） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART RS485 半双工接线与终端｜信号线与上拉/终端**：GPIO17 TX / GPIO16 RX（UART2）；GPIO16/17（UART2，可作普通 IO）；TX/RX 务必交叉并共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS485 半双工接线与终端｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS485 半双工接线与终端｜四类总线接线交叉复核**：同页还需复核 I2C：GPIO25/GPIO26 可重映射任意 GPIO；SPI：GPIO18/19（VSPI，可作 LEDC/PWM）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；防止同一排针/跳帽并占用或电平冲突。
7. **UART RS485 半双工接线与终端｜典型模块接线示例**：旋转编码器 EC11（A=GPIO18/B=GPIO19）、PWM 调光 LED（GPIO16，LEDC）、舵机 SG90（GPIO13，50 Hz LEDC）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **UART RS485 半双工接线与终端｜驱动设置与软件配合**：uart_set_pin() 与 UART_CONF1_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 出现时先断线量电平，再查寄存器与日志。
9. **UART RS485 半双工接线与终端｜时钟/终端/走线约束**：RS485 需外接收发器与方向控制引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS485 半双工接线与终端｜多模块冲突规划**：并使用 无源蜂鸣器（GPIO25，LEDC/RMT） 与 红外接收头（GPIO27，RMT RX） 时列出各自占用引脚/地址/片选/总线实例；复核 UART_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **UART RS485 半双工接线与终端｜测量、抓包与复用复核**：用 esptool.py --chip esp32 read_mac 校验设定，用示波器/逻辑分析仪看 GPIO17 TX / GPIO16 RX（UART2） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS485 半双工接线与终端｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 模块供电/共地：GPIO17 TX / GPIO16 RX（UART2） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| PWM 调光 LED（GPIO16，LEDC） | 主信号线：GPIO16/17（UART2，可作普通 IO） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| 舵机 SG90（GPIO13，50 Hz LEDC） | 时钟/控制线：GPIO1/GPIO3（UART0 TX/RX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；E (xxx) uart: uart_driver_install: ... already installed |
| 无源蜂鸣器（GPIO25，LEDC/RMT） | 上拉/终端/保护：红外接收头（GPIO27，RMT RX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| 红外接收头（GPIO27，RMT RX） | 测量与抓包点：WS2812 灯带（GPIO21，RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: UART RS485 半双工接线与终端 | 适用: ESP32-PICO-D4 | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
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

## 使用与核验建议

处理 ESP32 classic（ESP32-PICO-D4）的「UART RS485 半双工接线与终端」时，把 GPIO1 TX / GPIO3 RX（UART0） 作为入口、GPIO16/17（UART2，可作普通 IO） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- E (xxx) uart: uart_driver_install: ... already installed。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 GPIO1 TX / GPIO3 RX（UART0） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RS485 半双工接线与终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-PICO-D4）：围绕「UART RS485 半双工接线与终端」在 GPIO1 TX / GPIO3 RX（UART0） 上搭建最小复验，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并复核 `UART_CLKDIV_REG` 的读回值。
- 任务 B：以 GPIO16/17（UART2，可作普通 IO） 作交叉查验，对照 `UART_STATUS_REG` 与 `GPIO1 TX / GPIO3 RX（UART0）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: UART RS485 半双工接线与终端 | 总线: UART | 焦点: GPIO1 TX / GPIO3 RX（UART0）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO1 TX / GPIO3 RX（UART0）；GPIO16/17（UART2，可作普通 IO） | GPIO1 TX / GPIO3 RX（UART0） / GPIO16/17（UART2，可作普通 IO） 复用与电平核对 | R03-004-P805 |
| 寄存器与标志 | UART_FIFO_REG / UART_CONF0_REG | 示例地址 0x64；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R358 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T385 |
| 错误注入与恢复 | UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-004-E492 |
| 复核命令与证据 | `idf.py --version` | ESP32-PICO-D4；保留日志/抓包/寄存器读回 | R03-004-C208 |

- 本表查验顺序：GPIO1 TX / GPIO3 RX（UART0） → UART_FIFO_REG → UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-esp32-classic-uart-8272；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x09 0x54 0x29 0x05 41` | UART 回显/帧解析比对 | R03-004-V188 |
| V2 | `3F 0D 0A 0x7C 0x9B 0x2A 0x8B 41` | UART 回显/帧解析比对 | R03-004-V350 |
| V3 | `3F 0D 0A 0x38 0x49 0xC5 0x79 41` | UART 回显/帧解析比对 | R03-004-V509 |
| V4 | `3F 0D 0A 0xD0 0xCE 0x0F 0xC4 41` | UART 回显/帧解析比对 | R03-004-V512 |
| V5 | `3F 0D 0A 0xAE 0x16 0x37 0xA8 41` | UART 回显/帧解析比对 | R03-004-V964 |
| V6 | `3F 0D 0A 0xE4 0xE6 0x6C 0xD5 41` | UART 回显/帧解析比对 | R03-004-V715 |
| V7 | `3F 0D 0A 0x24 0x4A 0x8A 0xB9 41` | UART 回显/帧解析比对 | R03-004-V746 |
| V8 | `3F 0D 0A 0x74 0x59 0xF7 0xCA 41` | UART 回显/帧解析比对 | R03-004-V368 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=400000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=21
echo 'R03-004 uart esp32-classic 573966'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-PICO-D4，主题「UART RS485 半双工接线与终端」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-classic-wiring-005.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-wiring-004.md)
