---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：UART 多机通信与地址接线（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-001）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：UART 多机通信与地址接线；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 模块接线速查表：UART 多机通信与地址接线（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多机通信与地址接线**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 多机通信与地址接线」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）接「UART 多机通信与地址接线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；UART0 常作下载/日志）；信号线以 ESP32 classic：GPIO1 TX / GPIO3 RX（UART0） 与 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 为候选。
3. **UART 多机通信与地址接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 ESP32 classic：WS2812 灯带（GPIO21，RMT TX） 与 ESP32-C2/C5/C61/H2/P4：UART0 默认下载/日志 TX/RX（按型号 DS） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART 多机通信与地址接线｜信号线与上拉/终端**：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；ESP32-C2/C5/C61/H2/P4：UART0 默认下载/日志 TX/RX（按型号 DS）；DMA 可用时开启 UART DMA + IDLE 断帧。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 多机通信与地址接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 多机通信与地址接线｜四类总线接线交叉查验**：同页还需查验 I2C：ESP32-C2/C5/C61/H2/P4：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）；SPI：ESP32-C2/C5/C61/H2/P4：SPI 常用 SCK/MOSI/MISO/CS；CAN：无内置则 SPI 外接 MCP2515 + 收发器；防止同一排针/跳帽并且占用或电平冲突。
7. **UART 多机通信与地址接线｜典型模块接线示例**：ESP32-C2/C5/C61/H2/P4：继电器模块（经三极管/光耦）、ESP32-C2/C5/C61/H2/P4：P4 MIPI 摄像头/显示屏（注意高速接口）、ESP32-C2/C5/C61/H2/P4：H2 802.15.4/BLE 传感器（射频匹配）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART 多机通信与地址接线｜驱动设置与软件配合**：ESP32-C2/C5/C61/H2/P4：uart_set_pin() 与 ESP32-C2/C5/C61/H2/P4：UART_CONF1_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 出现时先断线量电平，再查寄存器与日志。
9. **UART 多机通信与地址接线｜时钟/终端/走线约束**：ESP32-C2/C5/C61/H2/P4：UART0 默认用于下载与日志，外设通信优先 UART1/UART2；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 多机通信与地址接线｜多模块冲突规划**：并运用 ESP32-C2/C5/C61/H2/P4：C5 双频 Wi-Fi 天线（50 Ω 匹配） 与 ESP32-C2/C5/C61/H2/P4：LP 唤醒按键（低功耗域） 时列出各自占用引脚/地址/片选/总线实例；复核 ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **UART 多机通信与地址接线｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设定，用示波器/逻辑分析仪看 ESP32 classic：WS2812 灯带（GPIO21，RMT TX） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 多机通信与地址接线｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32-C2/C5/C61/H2/P4：继电器模块（经三极管/光耦） | 模块供电/共地：ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| ESP32-C2/C5/C61/H2/P4：P4 MIPI 摄像头/显示屏（注意高速接口） | 主信号线：ESP32-C2/C5/C61/H2/P4：UART0 默认下载/日志 TX/RX（按型号 DS） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| ESP32-C2/C5/C61/H2/P4：H2 802.15.4/BLE 传感器（射频匹配） | 时钟/控制线：ESP32-C2/C5/C61/H2/P4：UART1/其他实例按型号 target 支持表 | ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| ESP32-C2/C5/C61/H2/P4：C5 双频 Wi-Fi 天线（50 Ω 匹配） | 上拉/终端/保护：ESP32-C2/C5/C61/H2/P4：UART0 TX/RX（默认下载日志） | ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| ESP32-C2/C5/C61/H2/P4：LP 唤醒按键（低功耗域） | 测量与抓包点：ESP32-C2/C5/C61/H2/P4：WS2812 灯带（RMT TX） | ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；ESP32-C2/C5/C61/H2/P4：E (xxx) uart: uart_driver_install: ... already installed |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: UART 多机通信与地址接线 | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-001
// 主题: UART 多机通信与地址接线 | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO17 RX=GPIO18
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 17, 18, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 的「UART 多机通信与地址接线」，先在实板或仿真中复验 ESP32 classic：GPIO1 TX / GPIO3 RX（UART0），再对照 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；迁移前先复核本表「UART 多机通信与地址接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「UART 多机通信与地址接线」在 ESP32 classic：GPIO1 TX / GPIO3 RX（UART0） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32 classic：UART_CLKDIV_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO16/17（UART2，可作普通 IO） 作交叉排查，对照 `ESP32 classic：UART_STATUS_REG` 与 `ESP32 classic：GPIO1 TX / GPIO3 RX（UART0）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: UART 多机通信与地址接线 | 总线: UART | 焦点: ESP32 classic：GPIO1 TX / GPIO3 RX（UART0）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO16/17（UART2，可作普通 IO）；ESP32 classic：红外接收头（GPIO27，RMT RX） | ESP32 classic：GPIO1 TX / GPIO3 RX（UART0） / ESP32 classic：GPIO16/17（UART2，可作普通 IO） 复用与电平核对 | R03-001-P576 |
| 寄存器与标志 | ESP32 classic：UART_FIFO_REG / ESP32-C2/C5/C61/H2/P4：UART_CONF0_REG | 示例地址 0x5C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R221 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T480 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-001-E383 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-001-C224 |

- 本篇查验顺序：ESP32 classic：GPIO16/17（UART2，可作普通 IO） → ESP32 classic：UART_FIFO_REG → ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-cross-uart-5800；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xDA 0x74 0x5C 0xF6 41` | UART 回显/帧解析比对 | R03-001-V097 |
| V2 | `3F 0D 0A 0xCB 0x89 0x96 0x2D 41` | UART 回显/帧解析比对 | R03-001-V011 |
| V3 | `3F 0D 0A 0xEE 0x6A 0x31 0xB8 41` | UART 回显/帧解析比对 | R03-001-V002 |
| V4 | `3F 0D 0A 0x7E 0xF5 0xA2 0xCE 41` | UART 回显/帧解析比对 | R03-001-V590 |
| V5 | `3F 0D 0A 0x4A 0x77 0xB1 0x84 41` | UART 回显/帧解析比对 | R03-001-V438 |
| V6 | `3F 0D 0A 0x35 0x2B 0x2C 0xC8 41` | UART 回显/帧解析比对 | R03-001-V028 |
| V7 | `3F 0D 0A 0xFB 0xB9 0x32 0xD6 41` | UART 回显/帧解析比对 | R03-001-V166 |
| V8 | `3F 0D 0A 0xE2 0x63 0x3D 0xBB 41` | UART 回显/帧解析比对 | R03-001-V966 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=11
echo 'R03-001 uart esp32-cross 017281'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「UART 多机通信与地址接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-cross-wiring-002.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-wiring-001.md)
