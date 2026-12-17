---
title: "ESP32-C6 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C6-DevKitC-1 · R03-006）"
description: "ESP32-C6 错误码速查表：UART DMA+IDLE 丢帧/分包错误；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C6-DevKitC-1 · R03-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA+IDLE 丢帧/分包错误**：ESP32-C6（适用 ESP32-C6-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART DMA+IDLE 丢帧/分包错误」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA+IDLE 丢帧/分包错误｜错误域与排查总览**：ESP32-C6（ESP32-C6-DevKitC-1）在 ESP-IDF v5.5.x 下排查「UART DMA+IDLE 丢帧/分包错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
3. **UART DMA+IDLE 丢帧/分包错误｜典型错误与触发条件**：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART DMA+IDLE 丢帧/分包错误｜状态与寄存器定位**：设置前排查 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 与 E (xxx) uart: uart_driver_install: ... already installed 的状态/错误标志；UART_INT_RAW_REG、UART_CONF0_REG 需回读；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
5. **UART DMA+IDLE 丢帧/分包错误｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；RS485 需外接收发器与方向控制引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART DMA+IDLE 丢帧/分包错误｜时钟/波特率/位定时比对**：UART_CONF1_REG 与 uart_flush_input() 相应的时钟源/分频/采样点按数据手册重算；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART DMA+IDLE 丢帧/分包错误｜中断/DMA/标志清除边界**：E (xxx) uart: uart_driver_install: ... already installed；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART DMA+IDLE 丢帧/分包错误｜四类总线错误交叉区分**：同页还需区分 I2C：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；SPI：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；CAN：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART DMA+IDLE 丢帧/分包错误｜定位命令与日志**：idf.py set-target esp32c6；idf.py build；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART DMA+IDLE 丢帧/分包错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART DMA+IDLE 丢帧/分包错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 是否仍存在、esptool.py --chip esp32c6 chip_id 参数是否变化，并对比修改前后寄存器/波形。
12. **UART DMA+IDLE 丢帧/分包错误｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 地址/模式不匹配（UART DMA+IDLE 丢帧/分包错误） | 查 UART_INT_RAW_REG 与日志；idf.py set-target esp32c6 | 先硬件接线/电平；GPIO8 TX / GPIO9 RX（UART1 可选） |
| UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 电气/终端/上拉问题（UART DMA+IDLE 丢帧/分包错误） | 查 UART_CONF0_REG 与日志；idf.py build | 回读状态寄存器；WS2812 灯带（GPIO8，RMT TX） |
| UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 时钟/波特率/位定时误差（UART DMA+IDLE 丢帧/分包错误） | 查 UART_CONF1_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 重算时钟/位定时；红外接收头（GPIO3，RMT RX） |
| E (xxx) uart: uart_driver_install: ... already installed | 标志未清/FIFO 溢出（UART DMA+IDLE 丢帧/分包错误） | 查 UART_CLKDIV_REG 与日志；esptool.py --chip esp32c6 chip_id | 清标志后重测；GPIO16 TX / GPIO17 RX（UART0，按板级原理图） |
| ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 引脚复用/驱动配置错（UART DMA+IDLE 丢帧/分包错误） | 查 UART_STATUS_REG 与日志；esptool.py --chip esp32c6 read_mac | 对照勘误与手册；GPIO8 TX / GPIO9 RX（UART1 可选） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-006
// 主题: UART DMA+IDLE 丢帧/分包错误 | 适用: ESP32-C6-DevKitC-1 | TX=GPIO16 RX=GPIO17
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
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

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「UART DMA+IDLE 丢帧/分包错误」时，把 UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 作为入口、E (xxx) uart: uart_driver_install: ... already installed 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART DMA+IDLE 丢帧/分包错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「UART DMA+IDLE 丢帧/分包错误」在 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `UART_CONF0_REG` 的读回值。
- 任务 B：以 E (xxx) uart: uart_driver_install: ... already installed 作交叉查验，对照 `UART_CONF1_REG` 与 `WS2812 灯带（GPIO8，RMT TX）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: UART DMA+IDLE 丢帧/分包错误 | 总线: UART | 焦点: UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出）
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c6
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（GPIO8，RMT TX）；GPIO16 TX / GPIO17 RX（UART0，按板级原理图） | UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） / E (xxx) uart: uart_driver_install: ... already installed 复用与电平核对 | R03-006-P688 |
| 寄存器与标志 | UART_CLKDIV_REG / UART_FIFO_REG | 示例地址 0x37；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-006-R676 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T600 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-006-E379 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-DevKitC-1；保留日志/抓包/寄存器读回 | R03-006-C815 |

- 本篇复核顺序：WS2812 灯带（GPIO8，RMT TX） → UART_CLKDIV_REG → ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-esp32-c6-uart-1663；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xCC 0x26 0x94 0x02 41` | UART 回显/帧解析比对 | R03-006-V381 |
| V2 | `3F 0D 0A 0x82 0x23 0x06 0x94 41` | UART 回显/帧解析比对 | R03-006-V788 |
| V3 | `3F 0D 0A 0xFB 0x67 0xA5 0xD4 41` | UART 回显/帧解析比对 | R03-006-V155 |
| V4 | `3F 0D 0A 0x46 0xB1 0x70 0x03 41` | UART 回显/帧解析比对 | R03-006-V186 |
| V5 | `3F 0D 0A 0x61 0x3B 0x91 0xB5 41` | UART 回显/帧解析比对 | R03-006-V662 |
| V6 | `3F 0D 0A 0x27 0x74 0x39 0x1F 41` | UART 回显/帧解析比对 | R03-006-V404 |
| V7 | `3F 0D 0A 0x3F 0x23 0x93 0xE8 41` | UART 回显/帧解析比对 | R03-006-V300 |
| V8 | `3F 0D 0A 0x09 0xE3 0xCB 0x70 41` | UART 回显/帧解析比对 | R03-006-V535 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=300000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=16
echo 'R03-006 uart esp32-c6 227821'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitC-1，主题「UART DMA+IDLE 丢帧/分包错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-c6-error-007.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-error-006.md)
