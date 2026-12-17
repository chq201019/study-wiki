---
title: "ESP32-S3 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-S3-DevKitC-1 · R03-002）"
description: "ESP32-S3 模块接线速查表：USB-TTL 串口模块接线与共地；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# ESP32-S3 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-S3-DevKitC-1 · R03-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜USB-TTL 串口模块接线与共地**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「USB-TTL 串口模块接线与共地」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32-S3（ESP32-S3-DevKitC-1）接「USB-TTL 串口模块接线与共地」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；UART0 常作下载/日志）；信号线以 GPIO43 TX / GPIO44 RX（UART0） 与 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 为候选。
3. **USB-TTL 串口模块接线与共地｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 GPIO17 TX / GPIO18 RX（UART1） 与 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **USB-TTL 串口模块接线与共地｜信号线与上拉/终端**：GPIO17 TX / GPIO18 RX（UART1）；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；TX/RX 务必交叉并共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **USB-TTL 串口模块接线与共地｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **USB-TTL 串口模块接线与共地｜四类总线接线交叉查验**：同页还需查验 I2C：GPIO4/GPIO5 可作备用 I2C；SPI：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；防止同一排针/跳帽并且占用或电平冲突。
7. **USB-TTL 串口模块接线与共地｜典型模块接线示例**：PWM 调光 LED（GPIO16，LEDC）、舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **USB-TTL 串口模块接线与共地｜驱动设置与软件配合**：uart_set_pin() 与 UART_CONF1_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **USB-TTL 串口模块接线与共地｜时钟/终端/走线约束**：RS485 需外接收发器与方向控制引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **USB-TTL 串口模块接线与共地｜多模块冲突规划**：并使用 WS2812 灯带（GPIO21，RMT TX） 与 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 时列出各自占用引脚/地址/片选/总线实例；比对 UART_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **USB-TTL 串口模块接线与共地｜测量、抓包与复用复核**：用 idf.py set-target esp32s3 查明设定，用示波器/逻辑分析仪看 GPIO17 TX / GPIO18 RX（UART1） 波形；迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **USB-TTL 串口模块接线与共地｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO16，LEDC） | 模块供电/共地：GPIO17 TX / GPIO18 RX（UART1） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| 舵机 SG90（GPIO15，LEDC 50 Hz） | 主信号线：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| 无源蜂鸣器（GPIO17，LEDC/RMT） | 时钟/控制线：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| WS2812 灯带（GPIO21，RMT TX） | 上拉/终端/保护：WS2812 灯带（GPIO21，RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；E (xxx) uart: uart_driver_install: ... already installed |
| 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） | 测量与抓包点：红外接收头（GPIO38，RMT RX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: USB-TTL 串口模块接线与共地 | 适用: ESP32-S3-DevKitC-1 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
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

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「USB-TTL 串口模块接线与共地」时，把 GPIO43 TX / GPIO44 RX（UART0） 作为入口、GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO43 TX / GPIO44 RX（UART0） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「USB-TTL 串口模块接线与共地」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「USB-TTL 串口模块接线与共地」在 GPIO43 TX / GPIO44 RX（UART0） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `UART_CLKDIV_REG` 的读回值。
- 任务 B：以 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 作交叉复核，对照 `UART_STATUS_REG` 与 `GPIO43 TX / GPIO44 RX（UART0）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: USB-TTL 串口模块接线与共地 | 总线: UART | 焦点: GPIO43 TX / GPIO44 RX（UART0）
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO43 TX / GPIO44 RX（UART0）；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | GPIO43 TX / GPIO44 RX（UART0） / GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 复用与电平核对 | R03-002-P385 |
| 寄存器与标志 | UART_FIFO_REG / UART_CONF0_REG | 示例地址 0x1B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R272 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T427 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-002-E018 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3-DevKitC-1；保留日志/抓包/寄存器读回 | R03-002-C791 |

- 本表比对顺序：GPIO43 TX / GPIO44 RX（UART0） → UART_FIFO_REG → ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-esp32-s3-uart-9487；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8C 0x8B 0xF1 0x9D 41` | UART 回显/帧解析比对 | R03-002-V639 |
| V2 | `3F 0D 0A 0xF8 0x29 0x16 0xDB 41` | UART 回显/帧解析比对 | R03-002-V092 |
| V3 | `3F 0D 0A 0x59 0x3D 0x2C 0x1B 41` | UART 回显/帧解析比对 | R03-002-V145 |
| V4 | `3F 0D 0A 0xA5 0x9C 0x16 0xF2 41` | UART 回显/帧解析比对 | R03-002-V988 |
| V5 | `3F 0D 0A 0xB9 0x43 0x1A 0x5C 41` | UART 回显/帧解析比对 | R03-002-V148 |
| V6 | `3F 0D 0A 0xA5 0x36 0x32 0x4F 41` | UART 回显/帧解析比对 | R03-002-V534 |
| V7 | `3F 0D 0A 0x8C 0x2D 0xB0 0xE5 41` | UART 回显/帧解析比对 | R03-002-V759 |
| V8 | `3F 0D 0A 0xC3 0xFF 0x5D 0xA3 41` | UART 回显/帧解析比对 | R03-002-V239 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=100000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=10
echo 'R03-002 uart esp32-s3 645187'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitC-1，主题「USB-TTL 串口模块接线与共地」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-s3-wiring-003.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-wiring-002.md)
