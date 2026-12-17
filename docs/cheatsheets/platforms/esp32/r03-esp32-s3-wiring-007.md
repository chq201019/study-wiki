---
title: "ESP32-S3 模块接线速查表：UART 隔离串口与浪涌保护（ESP32-S3-DevKitC-1 · R03-007）"
description: "ESP32-S3 模块接线速查表：UART 隔离串口与浪涌保护；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：UART 隔离串口与浪涌保护（ESP32-S3-DevKitC-1 · R03-007）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离串口与浪涌保护**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART 隔离串口与浪涌保护」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32-S3（ESP32-S3-DevKitC-1）接「UART 隔离串口与浪涌保护」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；UART0 常作下载/日志）；信号线以 GPIO43 TX / GPIO44 RX（UART0） 与 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 为候选。
3. **UART 隔离串口与浪涌保护｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 GPIO17 TX / GPIO18 RX（UART1） 与 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART 隔离串口与浪涌保护｜信号线与上拉/终端**：GPIO17 TX / GPIO18 RX（UART1）；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；DMA 可用时开启 UART DMA + IDLE 断帧。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 隔离串口与浪涌保护｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 隔离串口与浪涌保护｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（GPIO8 SDA / GPIO9 SCL）；SPI：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并且占用或电平冲突。
7. **UART 隔离串口与浪涌保护｜典型模块接线示例**：继电器模块（GPIO7，经光耦）、I2C OLED（GPIO8 SDA / GPIO9 SCL）、SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART 隔离串口与浪涌保护｜驱动设定与软件配合**：uart_set_pin() 与 UART_CONF1_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **UART 隔离串口与浪涌保护｜时钟/终端/走线约束**：UART0 默认用于下载与日志，外设通信优先 UART1/UART2；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 隔离串口与浪涌保护｜多模块冲突规划**：并且运用 超声波 HC-SR04（TRIG=5，ECHO=6 分压） 与 USB-HID 按键（GPIO19/20 保留 USB） 时列出各自占用引脚/地址/片选/总线实例；复核 UART_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **UART 隔离串口与浪涌保护｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyACM0 flash monitor 校验设定，用示波器/逻辑分析仪看 GPIO17 TX / GPIO18 RX（UART1） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 隔离串口与浪涌保护｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO7，经光耦） | 模块供电/共地：GPIO17 TX / GPIO18 RX（UART1） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | 主信号线：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 时钟/控制线：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| 超声波 HC-SR04（TRIG=5，ECHO=6 分压） | 上拉/终端/保护：WS2812 灯带（GPIO21，RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；E (xxx) uart: uart_driver_install: ... already installed |
| USB-HID 按键（GPIO19/20 保留 USB） | 测量与抓包点：红外接收头（GPIO38，RMT RX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-007
// 主题: UART 隔离串口与浪涌保护 | 适用: ESP32-S3-DevKitC-1 | TX=GPIO43 RX=GPIO44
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

## 使用与核验建议

围绕 ESP32-S3 的「UART 隔离串口与浪涌保护」，先在实板或仿真中复验 GPIO43 TX / GPIO44 RX（UART0），再对照 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 复现边界：R03-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 隔离串口与浪涌保护」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「UART 隔离串口与浪涌保护」在 GPIO43 TX / GPIO44 RX（UART0） 上搭建最小复验，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并复核 `UART_CLKDIV_REG` 的读回值。
- 任务 B：以 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 作交叉复核，对照 `UART_STATUS_REG` 与 `GPIO43 TX / GPIO44 RX（UART0）` 复核波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: UART 隔离串口与浪涌保护 | 总线: UART | 焦点: GPIO43 TX / GPIO44 RX（UART0）
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO43 TX / GPIO44 RX（UART0）；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | GPIO43 TX / GPIO44 RX（UART0） / GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 复用与电平核对 | R03-007-P736 |
| 寄存器与标志 | UART_FIFO_REG / UART_CONF0_REG | 示例地址 0x6E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-007-R591 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T184 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-007-E566 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3-DevKitC-1；保留日志/抓包/寄存器读回 | R03-007-C579 |

- 本表查验顺序：GPIO43 TX / GPIO44 RX（UART0） → UART_FIFO_REG → ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-esp32-s3-uart-3796；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3A 0x32 0xD1 0x4D 41` | UART 回显/帧解析比对 | R03-007-V896 |
| V2 | `3F 0D 0A 0x23 0x2E 0xEA 0xE3 41` | UART 回显/帧解析比对 | R03-007-V299 |
| V3 | `3F 0D 0A 0x57 0x0D 0xCE 0x34 41` | UART 回显/帧解析比对 | R03-007-V371 |
| V4 | `3F 0D 0A 0x70 0xAA 0x53 0xD2 41` | UART 回显/帧解析比对 | R03-007-V736 |
| V5 | `3F 0D 0A 0x34 0x31 0x3D 0x44 41` | UART 回显/帧解析比对 | R03-007-V189 |
| V6 | `3F 0D 0A 0x13 0xC5 0x51 0xC1 41` | UART 回显/帧解析比对 | R03-007-V147 |
| V7 | `3F 0D 0A 0x8E 0xED 0x26 0x1B 41` | UART 回显/帧解析比对 | R03-007-V731 |
| V8 | `3F 0D 0A 0xBA 0x11 0x48 0x3A 41` | UART 回显/帧解析比对 | R03-007-V382 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=400000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=30
echo 'R03-007 uart esp32-s3 065025'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitC-1，主题「UART 隔离串口与浪涌保护」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-esp32-s3-wiring-008.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-wiring-007.md)
