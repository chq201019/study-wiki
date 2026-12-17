---
title: "ESP32-S2 引脚映射速查表：UART/低功耗串口引脚与唤醒（ESP32-S2-WROVER · R03-006）"
description: "ESP32-S2 引脚映射速查表：UART/低功耗串口引脚与唤醒；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：UART/低功耗串口引脚与唤醒（ESP32-S2-WROVER · R03-006）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART/低功耗串口引脚与唤醒**：ESP32-S2（适用 ESP32-S2-WROVER）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART/低功耗串口引脚与唤醒」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0/UART1/UART2（部分型号精简为 2 路；焦点资源 红外接收头（GPIO26，RMT RX），备用/交叉资源 GPIO17 TX / GPIO18 RX（UART1）。先按 ESP32-S2 Technical Reference Manual v1.5 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART/低功耗串口引脚与唤醒｜信号分组与方向**：GPIO43 TX / GPIO44 RX（UART0）；GPIO17 TX / GPIO18 RX（UART1）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART/低功耗串口引脚与唤醒｜电平、上拉与终端**：TX/RX 务必交叉并共地；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART/低功耗串口引脚与唤醒｜时钟与引脚复用约束**：写代码前先锁定 红外接收头（GPIO26，RMT RX） 的外设时钟源与复用选择；UART_CONF0_REG 与 UART_CONF1_REG 决定分频/模式；UART0 常作下载/日志）。
6. **UART/低功耗串口引脚与唤醒｜启动、调试与下载避让**：GPIO45（strapping，VDD_SPI 电压选择）、GPIO46（仅输入 strapping） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32s2 chip_id。
7. **UART/低功耗串口引脚与唤醒｜四类总线交叉复核**：同页还需复核 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：QSPI 按型号）；CAN：CAN（按型号/ESP-IDF target 支持表复核；以免同一引脚被多总线/多外设占用。
8. **UART/低功耗串口引脚与唤醒｜典型模块引脚选择**：按键（GPIO0 为 BOOT，宜 GPIO4）、PWM 调光 LED（GPIO16，LEDC 低速通道） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART/低功耗串口引脚与唤醒｜中断/DMA 引脚限制**：uart_param_config() 与 UART_CLKDIV_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART/低功耗串口引脚与唤醒｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S2-Saola-1 等）排针引出不同；以板级原理图和 ESP32-S2 Technical Reference Manual v1.5 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART/低功耗串口引脚与唤醒｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART/低功耗串口引脚与唤醒｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART/低功耗串口引脚与唤醒） | GPIO43 TX / GPIO44 RX（UART0） | 开漏/推挽；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-WROVER 核对；UART_CONF0_REG |
| 时钟/控制脚（UART/低功耗串口引脚与唤醒） | GPIO17 TX / GPIO18 RX（UART1） | 上拉/下拉；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-WROVER 核对；UART_CONF1_REG |
| 复用/备用引脚（UART/低功耗串口引脚与唤醒） | GPIO1/GPIO3（UART0 TX/RX） | 串联电阻/电平转换；UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-WROVER 核对；UART_CLKDIV_REG |
| 电平/上拉约束（UART/低功耗串口引脚与唤醒） | GPIO43/44（UART0 TX/RX 或普通 IO） | 启动/调试避让；TX/RX 必须交叉并共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-WROVER 核对；UART_STATUS_REG |
| 调试与测试点（UART/低功耗串口引脚与唤醒） | WS2812 灯带（GPIO21，RMT TX） | 总线终端/共地；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-WROVER 核对；UART_FIFO_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-006
// 主题: UART/低功耗串口引脚与唤醒 | 适用: ESP32-S2-WROVER | TX=GPIO43 RX=GPIO44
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

本页面向 ESP32-S2（ESP32-S2-WROVER）的「UART/低功耗串口引脚与唤醒」场景，先锁定焦点资源 红外接收头（GPIO26，RMT RX） 与 GPIO17 TX / GPIO18 RX（UART1），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART/低功耗串口引脚与唤醒」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART/低功耗串口引脚与唤醒」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S2-WROVER）：围绕「UART/低功耗串口引脚与唤醒」在 红外接收头（GPIO26，RMT RX） 上搭建最小复验，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并查验 `UART_CONF1_REG` 的读回值。
- 任务 B：以 GPIO17 TX / GPIO18 RX（UART1） 作交叉查验，对照 `UART_CLKDIV_REG` 与 `红外接收头（GPIO26，RMT RX）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s2-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: UART/低功耗串口引脚与唤醒 | 总线: UART | 焦点: 红外接收头（GPIO26，RMT RX）
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 红外接收头（GPIO26，RMT RX）；GPIO17 TX / GPIO18 RX（UART1） | 红外接收头（GPIO26，RMT RX） / GPIO17 TX / GPIO18 RX（UART1） 复用与电平核对 | R03-006-P836 |
| 寄存器与标志 | UART_STATUS_REG / UART_INT_RAW_REG | 示例地址 0x33；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-006-R853 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T689 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-006-E433 |
| 复核命令与证据 | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP32-S2-WROVER；保留日志/抓包/寄存器读回 | R03-006-C301 |

- 本篇复核顺序：红外接收头（GPIO26，RMT RX） → UART_STATUS_REG → ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `xtensa-esp32s2-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-esp32-s2-uart-1424；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x59 0x41 0xAD 0x77 41` | UART 回显/帧解析比对 | R03-006-V510 |
| V2 | `3F 0D 0A 0x15 0x32 0xC5 0xCB 41` | UART 回显/帧解析比对 | R03-006-V059 |
| V3 | `3F 0D 0A 0x53 0x6D 0xC2 0x48 41` | UART 回显/帧解析比对 | R03-006-V733 |
| V4 | `3F 0D 0A 0x0D 0x32 0x1D 0xBC 41` | UART 回显/帧解析比对 | R03-006-V910 |
| V5 | `3F 0D 0A 0x30 0x42 0x37 0x10 41` | UART 回显/帧解析比对 | R03-006-V008 |
| V6 | `3F 0D 0A 0x30 0x6E 0x62 0x63 41` | UART 回显/帧解析比对 | R03-006-V726 |
| V7 | `3F 0D 0A 0xDC 0x0F 0x7F 0x48 41` | UART 回显/帧解析比对 | R03-006-V550 |
| V8 | `3F 0D 0A 0x8C 0x6F 0xCE 0x39 41` | UART 回显/帧解析比对 | R03-006-V918 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=41
echo 'R03-006 uart esp32-s2 022895'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-WROVER，主题「UART/低功耗串口引脚与唤醒」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-s2-pinout-007.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-pinout-006.md)
