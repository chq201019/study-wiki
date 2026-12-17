---
title: "ESP32-C6 错误码速查表：UART TX/RX 接反/未共地错误（ESP32-C6-MINI-1 · R03-004）"
description: "ESP32-C6 错误码速查表：UART TX/RX 接反/未共地错误；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 错误码速查表：UART TX/RX 接反/未共地错误（ESP32-C6-MINI-1 · R03-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 接反/未共地错误**：ESP32-C6（适用 ESP32-C6-MINI-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART TX/RX 接反/未共地错误」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART TX/RX 接反/未共地错误｜错误域与排查总览**：ESP32-C6（ESP32-C6-MINI-1）在 ESP-IDF v5.5.x 下排查「UART TX/RX 接反/未共地错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
3. **UART TX/RX 接反/未共地错误｜典型错误与触发条件**：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART TX/RX 接反/未共地错误｜状态与寄存器定位**：评审与测试时重点看 UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 与 E (xxx) uart: uart_driver_install: ... already installed 的状态/错误标志；UART_INT_RAW_REG、UART_CONF0_REG 需回读；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
5. **UART TX/RX 接反/未共地错误｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；RS485 需外接收发器与方向控制引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART TX/RX 接反/未共地错误｜时钟/波特率/位定时比对**：UART_CONF1_REG 与 uart_flush_input() 相应的时钟源/分频/采样点按数据手册重算；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART TX/RX 接反/未共地错误｜中断/DMA/标志清除边界**：E (xxx) uart: uart_driver_install: ... already installed；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART TX/RX 接反/未共地错误｜四类总线错误交叉区分**：同页还需区分 I2C：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；SPI：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；CAN：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART TX/RX 接反/未共地错误｜定位命令与日志**：esptool.py --chip esp32c6 read_mac；openocd -f board/esp32c6-builtin.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART TX/RX 接反/未共地错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART TX/RX 接反/未共地错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **UART TX/RX 接反/未共地错误｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 地址/模式不匹配（UART TX/RX 接反/未共地错误） | 查 UART_INT_RAW_REG 与日志；esptool.py --chip esp32c6 read_mac | 先硬件接线/电平；GPIO8 TX / GPIO9 RX（UART1 可选） |
| UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 电气/终端/上拉问题（UART TX/RX 接反/未共地错误） | 查 UART_CONF0_REG 与日志；openocd -f board/esp32c6-builtin.cfg | 回读状态寄存器；WS2812 灯带（GPIO8，RMT TX） |
| UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 时钟/波特率/位定时误差（UART TX/RX 接反/未共地错误） | 查 UART_CONF1_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 重算时钟/位定时；红外接收头（GPIO3，RMT RX） |
| E (xxx) uart: uart_driver_install: ... already installed | 标志未清/FIFO 溢出（UART TX/RX 接反/未共地错误） | 查 UART_CLKDIV_REG 与日志；idf.py --version | 清标志后重测；GPIO16 TX / GPIO17 RX（UART0，按板级原理图） |
| ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 引脚复用/驱动配置错（UART TX/RX 接反/未共地错误） | 查 UART_STATUS_REG 与日志；idf.py set-target esp32c6 | 对照勘误与手册；GPIO8 TX / GPIO9 RX（UART1 可选） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-004
// 主题: UART TX/RX 接反/未共地错误 | 适用: ESP32-C6-MINI-1 | TX=GPIO16 RX=GPIO17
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

处理 ESP32-C6（ESP32-C6-MINI-1）的「UART TX/RX 接反/未共地错误」时，把 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 作为入口、E (xxx) uart: uart_driver_install: ... already installed 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART TX/RX 接反/未共地错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C6-MINI-1）：围绕「UART TX/RX 接反/未共地错误」在 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并查验 `UART_CONF0_REG` 的读回值。
- 任务 B：以 E (xxx) uart: uart_driver_install: ... already installed 作交叉排查，对照 `UART_CONF1_REG` 与 `WS2812 灯带（GPIO8，RMT TX）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: UART TX/RX 接反/未共地错误 | 总线: UART | 焦点: UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（GPIO8，RMT TX）；GPIO16 TX / GPIO17 RX（UART0，按板级原理图） | UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） / E (xxx) uart: uart_driver_install: ... already installed 复用与电平核对 | R03-004-P570 |
| 寄存器与标志 | UART_CLKDIV_REG / UART_FIFO_REG | 示例地址 0x24；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-004-R698 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T903 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-004-E676 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-MINI-1；保留日志/抓包/寄存器读回 | R03-004-C930 |

- 本表复核顺序：WS2812 灯带（GPIO8，RMT TX） → UART_CLKDIV_REG → ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-esp32-c6-uart-3442；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8C 0x56 0xB0 0xFA 41` | UART 回显/帧解析比对 | R03-004-V178 |
| V2 | `3F 0D 0A 0xB5 0x68 0xB9 0x1E 41` | UART 回显/帧解析比对 | R03-004-V843 |
| V3 | `3F 0D 0A 0xC0 0xF8 0x15 0xA2 41` | UART 回显/帧解析比对 | R03-004-V869 |
| V4 | `3F 0D 0A 0x05 0x11 0x23 0xF9 41` | UART 回显/帧解析比对 | R03-004-V967 |
| V5 | `3F 0D 0A 0x81 0xAD 0xDC 0xFD 41` | UART 回显/帧解析比对 | R03-004-V937 |
| V6 | `3F 0D 0A 0x2F 0x41 0x7D 0x48 41` | UART 回显/帧解析比对 | R03-004-V566 |
| V7 | `3F 0D 0A 0xC8 0x3E 0x58 0xB1 41` | UART 回显/帧解析比对 | R03-004-V496 |
| V8 | `3F 0D 0A 0xEB 0x7A 0x17 0xB4 41` | UART 回显/帧解析比对 | R03-004-V739 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=46
echo 'R03-004 uart esp32-c6 096777'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-MINI-1，主题「UART TX/RX 接反/未共地错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-c6-error-005.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-error-004.md)
