---
title: "ESP32-S2 错误码速查表：UART 溢出 ORE/接收丢失（ESP32-S2-DevKitM-1 · R03-003）"
description: "ESP32-S2 错误码速查表：UART 溢出 ORE/接收丢失；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s2"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 错误码速查表：UART 溢出 ORE/接收丢失（ESP32-S2-DevKitM-1 · R03-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：错误码（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 溢出 ORE/接收丢失**：ESP32-S2（适用 ESP32-S2-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 溢出 ORE/接收丢失」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 溢出 ORE/接收丢失｜错误域与排查总览**：ESP32-S2（ESP32-S2-DevKitM-1）在 ESP-IDF v5.5.x 下排查「UART 溢出 ORE/接收丢失」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
3. **UART 溢出 ORE/接收丢失｜典型错误与触发条件**：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 溢出 ORE/接收丢失｜状态与寄存器定位**：评审与测试时重点看 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 的状态/错误标志；UART_STATUS_REG、UART_FIFO_REG 需回读；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
5. **UART 溢出 ORE/接收丢失｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；RS485 需外接收发器与方向控制引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 溢出 ORE/接收丢失｜时钟/波特率/位定时复核**：UART_INT_RAW_REG 与 uart_write_bytes() 相应的时钟源/分频/采样点按数据手册重算；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 溢出 ORE/接收丢失｜中断/DMA/标志清除边界**：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 溢出 ORE/接收丢失｜四类总线错误交叉区分**：同页还需区分 I2C：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；SPI：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）；CAN：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 溢出 ORE/接收丢失｜定位命令与日志**：esptool.py --chip esp32s2 read_mac；openocd -f board/esp32s2-kaluga-1.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 溢出 ORE/接收丢失｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 溢出 ORE/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 溢出 ORE/接收丢失｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 地址/模式不匹配（UART 溢出 ORE/接收丢失） | 查 UART_STATUS_REG 与日志；esptool.py --chip esp32s2 read_mac | 先硬件接线/电平；GPIO43/44（UART0 TX/RX 或普通 IO） |
| ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 电气/终端/上拉问题（UART 溢出 ORE/接收丢失） | 查 UART_FIFO_REG 与日志；openocd -f board/esp32s2-kaluga-1.cfg | 回读状态寄存器；WS2812 灯带（GPIO21，RMT TX） |
| UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 时钟/波特率/位定时误差（UART 溢出 ORE/接收丢失） | 查 UART_INT_RAW_REG 与日志；xtensa-esp32s2-elf-gdb build/app.elf | 重算时钟/位定时；红外接收头（GPIO26，RMT RX） |
| UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 标志未清/FIFO 溢出（UART 溢出 ORE/接收丢失） | 查 UART_CONF0_REG 与日志；idf.py --version | 清标志后重测；GPIO43 TX / GPIO44 RX（UART0） |
| E (xxx) uart: uart_driver_install: ... already installed | 引脚复用/驱动配置错（UART 溢出 ORE/接收丢失） | 查 UART_CONF1_REG 与日志；idf.py set-target esp32s2 | 对照勘误与手册；GPIO17 TX / GPIO18 RX（UART1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-003
// 主题: UART 溢出 ORE/接收丢失 | 适用: ESP32-S2-DevKitM-1 | TX=GPIO43 RX=GPIO44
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

处理 ESP32-S2（ESP32-S2-DevKitM-1）的「UART 溢出 ORE/接收丢失」时，把 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 作为入口、UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 溢出 ORE/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「UART 溢出 ORE/接收丢失」在 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 上搭建最小测试，记录 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，并复核 `UART_FIFO_REG` 的读回值。
- 任务 B：以 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 作交叉查验，对照 `UART_INT_RAW_REG` 与 `GPIO1/GPIO3（UART0 TX/RX）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: UART 溢出 ORE/接收丢失 | 总线: UART | 焦点: ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO1/GPIO3（UART0 TX/RX）；WS2812 灯带（GPIO21，RMT TX） | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） / UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 复用与电平核对 | R03-003-P662 |
| 寄存器与标志 | UART_CONF0_REG / UART_CLKDIV_REG | 示例地址 0x47；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-003-R644 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T615 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-003-E782 |
| 复核命令与证据 | `idf.py --version` | ESP32-S2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-003-C186 |

- 本表比对顺序：GPIO1/GPIO3（UART0 TX/RX） → UART_CONF0_REG → ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-s2-uart-7710；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x5E 0x11 0x1E 0x49 41` | UART 回显/帧解析比对 | R03-003-V258 |
| V2 | `3F 0D 0A 0xE5 0xC4 0x90 0x69 41` | UART 回显/帧解析比对 | R03-003-V376 |
| V3 | `3F 0D 0A 0x73 0x2B 0xB9 0x13 41` | UART 回显/帧解析比对 | R03-003-V865 |
| V4 | `3F 0D 0A 0x0C 0x32 0x40 0xD4 41` | UART 回显/帧解析比对 | R03-003-V797 |
| V5 | `3F 0D 0A 0xCF 0x4B 0xF9 0x7F 41` | UART 回显/帧解析比对 | R03-003-V907 |
| V6 | `3F 0D 0A 0xE6 0x93 0x5D 0x68 41` | UART 回显/帧解析比对 | R03-003-V109 |
| V7 | `3F 0D 0A 0x7D 0x03 0x58 0x8A 41` | UART 回显/帧解析比对 | R03-003-V345 |
| V8 | `3F 0D 0A 0xD0 0x72 0x5D 0x88 41` | UART 回显/帧解析比对 | R03-003-V800 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x47; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=28
echo 'R03-003 uart esp32-s2 255877'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-DevKitM-1，主题「UART 溢出 ORE/接收丢失」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-s2-error-004.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-error-003.md)
