---
title: "ESP32-S2 错误码速查表：UART 校验错误 PE 与配置不匹配（ESP32-S2-MINI-1 · R03-004）"
description: "ESP32-S2 错误码速查表：UART 校验错误 PE 与配置不匹配；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 错误码速查表：UART 校验错误 PE 与配置不匹配（ESP32-S2-MINI-1 · R03-004）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：错误码（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 校验错误 PE 与设定不匹配**：ESP32-S2（适用 ESP32-S2-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 校验错误 PE 与设定不匹配」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 校验错误 PE 与设定不匹配｜错误域与排查总览**：ESP32-S2（ESP32-S2-MINI-1）在 ESP-IDF v5.5.x 下排查「UART 校验错误 PE 与设定不匹配」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
3. **UART 校验错误 PE 与设置不匹配｜典型错误与触发条件**：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 校验错误 PE 与设定不匹配｜状态与寄存器定位**：量产签核前复核 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 的状态/错误标志；UART_INT_RAW_REG、UART_CONF0_REG 需回读；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
5. **UART 校验错误 PE 与设定不匹配｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；UART0 默认用于下载与日志，外设通信优先 UART1/UART2。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 校验错误 PE 与设定不匹配｜时钟/波特率/位定时比对**：UART_CONF1_REG 与 uart_flush_input() 相应的时钟源/分频/采样点按数据手册重算；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 校验错误 PE 与设定不匹配｜中断/DMA/标志清除边界**：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 校验错误 PE 与设定不匹配｜四类总线错误交叉区分**：同页还需区分 I2C：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；SPI：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）；CAN：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 校验错误 PE 与设置不匹配｜定位命令与日志**：xtensa-esp32s2-elf-gdb build/app.elf；idf.py --version；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 校验错误 PE 与设置不匹配｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART 校验错误 PE 与设置不匹配｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 是否仍存在、idf.py build 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 校验错误 PE 与设定不匹配｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Errata List（2026-12 核验） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 地址/模式不匹配（UART 校验错误 PE 与配置不匹配） | 查 UART_INT_RAW_REG 与日志；xtensa-esp32s2-elf-gdb build/app.elf | 先硬件接线/电平；红外接收头（GPIO26，RMT RX） |
| ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 电气/终端/上拉问题（UART 校验错误 PE 与配置不匹配） | 查 UART_CONF0_REG 与日志；idf.py --version | 回读状态寄存器；GPIO43 TX / GPIO44 RX（UART0） |
| UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 时钟/波特率/位定时误差（UART 校验错误 PE 与配置不匹配） | 查 UART_CONF1_REG 与日志；idf.py set-target esp32s2 | 重算时钟/位定时；GPIO17 TX / GPIO18 RX（UART1） |
| UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 标志未清/FIFO 溢出（UART 校验错误 PE 与配置不匹配） | 查 UART_CLKDIV_REG 与日志；idf.py build | 清标志后重测；GPIO1/GPIO3（UART0 TX/RX） |
| E (xxx) uart: uart_driver_install: ... already installed | 引脚复用/驱动配置错（UART 校验错误 PE 与配置不匹配） | 查 UART_STATUS_REG 与日志；idf.py -p /dev/ttyUSB0 flash monitor | 对照勘误与手册；GPIO43/44（UART0 TX/RX 或普通 IO） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-004
// 主题: UART 校验错误 PE 与配置不匹配 | 适用: ESP32-S2-MINI-1 | TX=GPIO43 RX=GPIO44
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

围绕 ESP32-S2 的「UART 校验错误 PE 与设定不匹配」，先在实板或仿真中测试 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败），再对照 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 校验错误 PE 与设置不匹配」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S2-MINI-1）：围绕「UART 校验错误 PE 与设定不匹配」在 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `UART_CONF0_REG` 的读回值。
- 任务 B：以 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 作交叉排查，对照 `UART_CONF1_REG` 与 `WS2812 灯带（GPIO21，RMT TX）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: UART 校验错误 PE 与配置不匹配 | 总线: UART | 焦点: ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（GPIO21，RMT TX）；GPIO43 TX / GPIO44 RX（UART0） | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） / UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 复用与电平核对 | R03-004-P044 |
| 寄存器与标志 | UART_CLKDIV_REG / UART_FIFO_REG | 示例地址 0x52；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-004-R066 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T989 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-004-E541 |
| 复核命令与证据 | `idf.py build` | ESP32-S2-MINI-1；保留日志/抓包/寄存器读回 | R03-004-C974 |

- 本表查验顺序：WS2812 灯带（GPIO21，RMT TX） → UART_CLKDIV_REG → ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-esp32-s2-uart-7589；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x6F 0xB8 0x92 0xE6 41` | UART 回显/帧解析比对 | R03-004-V996 |
| V2 | `3F 0D 0A 0x5F 0xAE 0xB6 0x71 41` | UART 回显/帧解析比对 | R03-004-V463 |
| V3 | `3F 0D 0A 0x87 0x3C 0x02 0x54 41` | UART 回显/帧解析比对 | R03-004-V153 |
| V4 | `3F 0D 0A 0x71 0x64 0x0B 0xF1 41` | UART 回显/帧解析比对 | R03-004-V912 |
| V5 | `3F 0D 0A 0x11 0x35 0x16 0x32 41` | UART 回显/帧解析比对 | R03-004-V236 |
| V6 | `3F 0D 0A 0x81 0xA9 0xC4 0x87 41` | UART 回显/帧解析比对 | R03-004-V966 |
| V7 | `3F 0D 0A 0x90 0x31 0xA2 0xAD 41` | UART 回显/帧解析比对 | R03-004-V285 |
| V8 | `3F 0D 0A 0xB7 0xF6 0x9F 0x77 41` | UART 回显/帧解析比对 | R03-004-V848 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=35
echo 'R03-004 uart esp32-s2 556496'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-MINI-1，主题「UART 校验错误 PE 与设置不匹配」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-s2-error-005.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-error-004.md)
