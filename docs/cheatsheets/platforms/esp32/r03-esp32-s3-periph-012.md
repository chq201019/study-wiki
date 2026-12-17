---
title: "ESP32-S3 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ESP32-S3-DevKitC-1 · R03-012）"
description: "ESP32-S3 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-S3 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（ESP32-S3-DevKitC-1 · R03-012）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0 常作下载/日志）；本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：UART_CONF1_REG、UART_CLKDIV_REG；实板复验重点 UART_STATUS_REG 的启停位、模式位与时钟使能；DMA 可用时开启 UART DMA + IDLE 断帧。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：UART_STATUS_REG、UART_FIFO_REG；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；UART0 默认用于下载与日志，外设通信优先 UART1/UART2；GPIO10–GPIO14（SPI2 常用） 与 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设定**：UART_INT_RAW_REG、UART_CONF0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；uart_set_pin() 与 uart_driver_install() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_SDA_HIGH_PERIOD_REG；SPI：SPI_USER_REG；CAN：TWAI_STATUS_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UART_STATUS_REG 与 UART_INT_RAW_REG 核实写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyACM0 flash monitor 读回关键寄存器；E (xxx) uart: uart_driver_install: ... already installed 是「UART 状态寄存器与 ORE/FE/PE 标志」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UART_CONF1_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UART_CONF1_REG | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 先时钟/复位再配置；查 UART_CLKDIV_REG 与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| UART_CLKDIV_REG | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 必须交叉并共地 | 先时钟/复位再配置；查 UART_STATUS_REG 与 E (xxx) uart: uart_driver_install: ... already installed |
| UART_STATUS_REG | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | RS485 需外接收发器与方向控制引脚 | 先时钟/复位再配置；查 UART_FIFO_REG 与 ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| UART_FIFO_REG | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | DMA 可用时开启 UART DMA + IDLE 断帧 | 先时钟/复位再配置；查 UART_INT_RAW_REG 与 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| UART_INT_RAW_REG | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 先时钟/复位再配置；查 UART_CONF0_REG 与 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-012
// 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 适用: ESP32-S3-DevKitC-1 | TX=GPIO43 RX=GPIO44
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

围绕 ESP32-S3 的「UART 状态寄存器与 ORE/FE/PE 标志」，先在实板或仿真中复验 UART_STATUS_REG，再对照 UART_INT_RAW_REG 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- 复现边界：R03-012 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 UART_STATUS_REG 上搭建最小复验，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并查验 `UART_CLKDIV_REG` 的读回值。
- 任务 B：以 UART_INT_RAW_REG 作交叉查验，对照 `UART_STATUS_REG` 与 `GPIO43 TX / GPIO44 RX（UART0）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「E (xxx) uart: uart_driver_install: ... already installed」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: UART_STATUS_REG
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO43 TX / GPIO44 RX（UART0）；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | UART_STATUS_REG / UART_INT_RAW_REG 复用与电平核对 | R03-012-P385 |
| 寄存器与标志 | UART_FIFO_REG / UART_CONF0_REG | 示例地址 0x11；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-012-R632 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T924 |
| 错误注入与恢复 | UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-012-E971 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3-DevKitC-1；保留日志/抓包/寄存器读回 | R03-012-C778 |

- 本表比对顺序：GPIO43 TX / GPIO44 RX（UART0） → UART_FIFO_REG → UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-esp32-s3-uart-6643；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x7E 0xBB 0x3A 0xA9 41` | UART 回显/帧解析比对 | R03-012-V779 |
| V2 | `3F 0D 0A 0xDE 0x5B 0x82 0x61 41` | UART 回显/帧解析比对 | R03-012-V315 |
| V3 | `3F 0D 0A 0xCB 0x2F 0x1D 0xEA 41` | UART 回显/帧解析比对 | R03-012-V464 |
| V4 | `3F 0D 0A 0xAD 0x33 0x55 0xF0 41` | UART 回显/帧解析比对 | R03-012-V455 |
| V5 | `3F 0D 0A 0xDB 0xB1 0xF9 0x7F 41` | UART 回显/帧解析比对 | R03-012-V149 |
| V6 | `3F 0D 0A 0x17 0xE8 0xA8 0xE8 41` | UART 回显/帧解析比对 | R03-012-V462 |
| V7 | `3F 0D 0A 0x4D 0xB8 0x8D 0xAA 41` | UART 回显/帧解析比对 | R03-012-V982 |
| V8 | `3F 0D 0A 0x31 0x22 0xF6 0xA0 41` | UART 回显/帧解析比对 | R03-012-V294 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=100000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=46
echo 'R03-012 uart esp32-s3 449648'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitC-1，主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-esp32-s3-periph-013.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-periph-012.md)
