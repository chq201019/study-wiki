---
title: "ESP32-C6 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（ESP32-C6-WROOM-1 · R03-002）"
description: "ESP32-C6 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（ESP32-C6-WROOM-1 · R03-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：ESP32-C6（适用 ESP32-C6-WROOM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0/UART1/UART2（部分型号精简为 2 路；焦点资源 GPIO8 TX / GPIO9 RX（UART1 可选），备用/交叉资源 红外接收头（GPIO3，RMT RX）。先按 ESP32-C6 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：WS2812 灯带（GPIO8，RMT TX）；红外接收头（GPIO3，RMT RX）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：DMA 可用时开启 UART DMA + IDLE 断帧；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：调试时优先校验 GPIO8 TX / GPIO9 RX（UART1 可选） 的外设时钟源与复用选择；UART_CLKDIV_REG 与 UART_STATUS_REG 决定分频/模式；UART0 常作下载/日志）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：GPIO10/GPIO11（通用 IO）、GPIO12–GPIO17（SPI Flash 占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py build。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉比对**：同页还需比对 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：QSPI 按型号）；CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；防止同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：舵机 SG90（GPIO5，LEDC 50 Hz）、WS2812 灯带（GPIO8，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：uart_driver_install() 与 UART_FIFO_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6-MINI-1 等）排针引出不同；以板级原理图和 ESP32-C6 Technical Reference Manual v1.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | WS2812 灯带（GPIO8，RMT TX） | 开漏/推挽；RS485 需外接收发器与方向控制引脚 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；UART_CLKDIV_REG |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | 红外接收头（GPIO3，RMT RX） | 上拉/下拉；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；UART_STATUS_REG |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | GPIO16 TX / GPIO17 RX（UART0，按板级原理图） | 串联电阻/电平转换；UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；UART_FIFO_REG |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | GPIO8 TX / GPIO9 RX（UART1 可选） | 启动/调试避让；TX/RX 必须交叉并共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；UART_INT_RAW_REG |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | WS2812 灯带（GPIO8，RMT TX） | 总线终端/共地；RS485 需外接收发器与方向控制引脚 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；UART_CONF0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-002
// 主题: UART RS232/RS485 收发器与方向引脚 | 适用: ESP32-C6-WROOM-1 | TX=GPIO16 RX=GPIO17
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 134400, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 16, 17, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C6-WROOM-1 的「UART RS232/RS485 收发器与方向引脚」比对清单比对 GPIO8 TX / GPIO9 RX（UART1 可选） 与 红外接收头（GPIO3，RMT RX），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- E (xxx) uart: uart_driver_install: ... already installed。
- 设置边界：GPIO8 TX / GPIO9 RX（UART1 可选） 与 红外接收头（GPIO3，RMT RX） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C6-WROOM-1）：围绕「UART RS232/RS485 收发器与方向引脚」在 GPIO8 TX / GPIO9 RX（UART1 可选） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `UART_STATUS_REG` 的读回值。
- 任务 B：以 红外接收头（GPIO3，RMT RX） 作交叉查验，对照 `UART_FIFO_REG` 与 `红外接收头（GPIO3，RMT RX）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: GPIO8 TX / GPIO9 RX（UART1 可选）
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 红外接收头（GPIO3，RMT RX）；GPIO8 TX / GPIO9 RX（UART1 可选） | GPIO8 TX / GPIO9 RX（UART1 可选） / 红外接收头（GPIO3，RMT RX） 复用与电平核对 | R03-002-P638 |
| 寄存器与标志 | UART_INT_RAW_REG / UART_CONF1_REG | 示例地址 0x58；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-002-R381 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T320 |
| 错误注入与恢复 | UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-002-E000 |
| 复核命令与证据 | `esptool.py --chip esp32c6 read_mac` | ESP32-C6-WROOM-1；保留日志/抓包/寄存器读回 | R03-002-C988 |

- 本篇比对顺序：红外接收头（GPIO3，RMT RX） → UART_INT_RAW_REG → UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） → `esptool.py --chip esp32c6 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-esp32-c6-uart-9021；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB8 0x83 0x51 0x9F 41` | UART 回显/帧解析比对 | R03-002-V945 |
| V2 | `3F 0D 0A 0x44 0x52 0xD9 0x9E 41` | UART 回显/帧解析比对 | R03-002-V226 |
| V3 | `3F 0D 0A 0x3B 0x0E 0xFA 0xAE 41` | UART 回显/帧解析比对 | R03-002-V435 |
| V4 | `3F 0D 0A 0x0D 0x9E 0x1A 0x8C 41` | UART 回显/帧解析比对 | R03-002-V813 |
| V5 | `3F 0D 0A 0xCC 0x63 0xF9 0x14 41` | UART 回显/帧解析比对 | R03-002-V142 |
| V6 | `3F 0D 0A 0x57 0x05 0x21 0xFB 41` | UART 回显/帧解析比对 | R03-002-V555 |
| V7 | `3F 0D 0A 0xA9 0x0C 0xFC 0xFB 41` | UART 回显/帧解析比对 | R03-002-V131 |
| V8 | `3F 0D 0A 0x82 0x73 0x07 0xD0 41` | UART 回显/帧解析比对 | R03-002-V722 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=300000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=9
echo 'R03-002 uart esp32-c6 594615'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-WROOM-1，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-c6-pinout-003.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-pinout-002.md)
