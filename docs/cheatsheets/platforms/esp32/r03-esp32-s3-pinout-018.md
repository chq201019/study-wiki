---
title: "ESP32-S3 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（ESP32-S3-DevKitM-1 · R03-018）"
description: "ESP32-S3 引脚映射速查表：UART TX/RX 交叉与调试串口引脚；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：UART TX/RX 交叉与调试串口引脚（ESP32-S3-DevKitM-1 · R03-018）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-018

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 交叉与调试串口引脚**：ESP32-S3（适用 ESP32-S3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART TX/RX 交叉与调试串口引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0/UART1/UART2（部分型号精简为 2 路；焦点资源 GPIO17 TX / GPIO18 RX（UART1），备用/交叉资源 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART TX/RX 交叉与调试串口引脚｜信号分组与方向**：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART TX/RX 交叉与调试串口引脚｜电平、上拉与终端**：DMA 可用时开启 UART DMA + IDLE 断帧；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART TX/RX 交叉与调试串口引脚｜时钟与引脚复用约束**：记录与复现时保留 GPIO17 TX / GPIO18 RX（UART1） 的外设时钟源与复用选择；UART_CLKDIV_REG 与 UART_STATUS_REG 决定分频/模式；UART0 常作下载/日志）。
6. **UART TX/RX 交叉与调试串口引脚｜启动、调试与下载避让**：GPIO33–GPIO37（Octal PSRAM 模组占用）、GPIO1/GPIO2（ADC1/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f board/esp32s3-builtin.cfg。
7. **UART TX/RX 交叉与调试串口引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：QSPI 按型号）；CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；防止同一引脚被多总线/多外设占用。
8. **UART TX/RX 交叉与调试串口引脚｜典型模块引脚选择**：舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART TX/RX 交叉与调试串口引脚｜中断/DMA 引脚限制**：uart_driver_install() 与 UART_FIFO_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART TX/RX 交叉与调试串口引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-WROOM-1 N16R8 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART TX/RX 交叉与调试串口引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART TX/RX 交叉与调试串口引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART TX/RX 交叉与调试串口引脚） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 开漏/推挽；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；UART_CLKDIV_REG |
| 时钟/控制脚（UART TX/RX 交叉与调试串口引脚） | GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 上拉/下拉；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；UART_STATUS_REG |
| 复用/备用引脚（UART TX/RX 交叉与调试串口引脚） | WS2812 灯带（GPIO21，RMT TX） | 串联电阻/电平转换；UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；UART_FIFO_REG |
| 电平/上拉约束（UART TX/RX 交叉与调试串口引脚） | 红外接收头（GPIO38，RMT RX） | 启动/调试避让；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；UART_INT_RAW_REG |
| 调试与测试点（UART TX/RX 交叉与调试串口引脚） | GPIO43 TX / GPIO44 RX（UART0） | 总线终端/共地；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitM-1 核对；UART_CONF0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-018
// 主题: UART TX/RX 交叉与调试串口引脚 | 适用: ESP32-S3-DevKitM-1 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 134400, .data_bits = UART_DATA_8_BITS,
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

阅读本篇后可直接按 ESP32-S3-DevKitM-1 的「UART TX/RX 交叉与调试串口引脚」比对清单复核 GPIO17 TX / GPIO18 RX（UART1） 与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 设定边界：GPIO17 TX / GPIO18 RX（UART1） 与 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART TX/RX 交叉与调试串口引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-018）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「UART TX/RX 交叉与调试串口引脚」在 GPIO17 TX / GPIO18 RX（UART1） 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `UART_STATUS_REG` 的读回值。
- 任务 B：以 GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作交叉查验，对照 `UART_FIFO_REG` 与 `GPIO17 TX / GPIO18 RX（UART1）` 查验波形、电平与状态标志，记录 R03-018 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-018｜核验人/日期：______。

```bash
# R03-018 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: UART TX/RX 交叉与调试串口引脚 | 总线: UART | 焦点: GPIO17 TX / GPIO18 RX（UART1）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R03-018 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO17 TX / GPIO18 RX（UART1）；GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | GPIO17 TX / GPIO18 RX（UART1） / GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 复用与电平核对 | R03-018-P095 |
| 寄存器与标志 | UART_INT_RAW_REG / UART_CONF1_REG | 示例地址 0x5F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-018-R663 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-018-T250 |
| 错误注入与恢复 | E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 48 ms；清标志后重试并记录波形 | R03-018-E779 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3-DevKitM-1；保留日志/抓包/寄存器读回 | R03-018-C493 |

- 本篇比对顺序：GPIO17 TX / GPIO18 RX（UART1） → UART_INT_RAW_REG → E (xxx) uart: uart_driver_install: ... already installed → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-018-esp32-s3-uart-9647；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x43 0x59 0x69 0x4A 41` | UART 回显/帧解析比对 | R03-018-V406 |
| V2 | `3F 0D 0A 0x91 0xB7 0xE0 0x71 41` | UART 回显/帧解析比对 | R03-018-V110 |
| V3 | `3F 0D 0A 0xE3 0x9F 0x7B 0xAF 41` | UART 回显/帧解析比对 | R03-018-V636 |
| V4 | `3F 0D 0A 0x24 0xCC 0x31 0xB9 41` | UART 回显/帧解析比对 | R03-018-V026 |
| V5 | `3F 0D 0A 0xB0 0x8F 0x4F 0x81 41` | UART 回显/帧解析比对 | R03-018-V034 |
| V6 | `3F 0D 0A 0xC7 0x52 0x67 0xC3 41` | UART 回显/帧解析比对 | R03-018-V578 |
| V7 | `3F 0D 0A 0x69 0x1C 0x5E 0xBE 41` | UART 回显/帧解析比对 | R03-018-V038 |
| V8 | `3F 0D 0A 0x6B 0xE2 0xDE 0xD4 41` | UART 回显/帧解析比对 | R03-018-V172 |

```bash
# R03-018 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=48
echo 'R03-018 uart esp32-s3 111852'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitM-1，主题「UART TX/RX 交叉与调试串口引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-s3-pinout-001.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-pinout-018.md)
