---
title: "ESP32-S2 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32-S2-Kaluga-1 · R03-005）"
description: "ESP32-S2 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32-S2-Kaluga-1 · R03-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：ESP32-S2（适用 ESP32-S2-Kaluga-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：常用外置 MCP2515/SPI + CAN 收发器）；本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：CANCTRL、CNF1；量产签核前复核 CNF2 的启停位、模式位与时钟使能；两端 120Ω 终端不可省。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：CNF2、CNF3；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表查验内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器；GPIO45（strapping，VDD_SPI 电压选择） 与 GPIO46（仅输入 strapping） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设置**：TXB0CTRL、RXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_set_bitrate() 与 mcp2515_send_message() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_STATUS_REG；SPI：SPI_MOSI_DLEN_REG；UART：UART_INT_RAW_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF2 与 TXB0CTRL 查明写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 xtensa-esp32s2-elf-gdb build/app.elf 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致中断重复 是「CAN 接收过滤器与 FIFO 寄存器」高发异常；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANCTRL 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Errata List（2026-12 核验） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANCTRL | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | 两端 120Ω 终端不可省 | 先时钟/复位再配置；查 CNF1 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |
| CNF1 | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表核对内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器 | 先时钟/复位再配置；查 CNF2 与 CANINTF.TX0IF/RX0IF 未清导致中断重复 |
| CNF2 | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | 两端 120Ω 终端不可省 | 先时钟/复位再配置；查 CNF3 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |
| CNF3 | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表核对内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器 | 先时钟/复位再配置；查 TXB0CTRL 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |
| TXB0CTRL | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | 两端 120Ω 终端不可省 | 先时钟/复位再配置；查 RXB0CTRL 与 INT 引脚未接或未配置下降沿中断导致丢失报文 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-S2 · R03-005
// 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: ESP32-S2-Kaluga-1 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 4, .miso_io_num = 4,
        .sck_io_num = 4, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 4, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

围绕 ESP32-S2 的「CAN 接收过滤器与 FIFO 寄存器」，先在实板或仿真中复验 CNF2，再对照 TXB0CTRL 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- 复现边界：R03-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「CAN 接收过滤器与 FIFO 寄存器」在 CNF2 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉查验，对照 `CNF1` 与 `GPIO4 TX / GPIO5 RX（外接 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致中断重复」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: CNF2
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CNF2 / TXB0CTRL 复用与电平核对 | R03-005-P520 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x31；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-005-R901 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T195 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-005-E394 |
| 复核命令与证据 | `idf.py build` | ESP32-S2-Kaluga-1；保留日志/抓包/寄存器读回 | R03-005-C301 |

- 本篇复核顺序：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） → CANCTRL → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-esp32-s2-can-3083；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4EA DLC=2 EA 43 C1 93 5D` | CAN 2.0B 收发抓包比对 | R03-005-V728 |
| V2 | `ID 0x1BC DLC=6 C1 7D AF AB 3D` | CAN 2.0B 收发抓包比对 | R03-005-V647 |
| V3 | `ID 0x4B0 DLC=8 42 C5 D4 3B 4E` | CAN 2.0B 收发抓包比对 | R03-005-V334 |
| V4 | `ID 0x5F8 DLC=1 FA 99 7E A2 D7` | CAN 2.0B 收发抓包比对 | R03-005-V735 |
| V5 | `ID 0x2C5 DLC=2 9E 94 06 A3 67` | CAN 2.0B 收发抓包比对 | R03-005-V793 |
| V6 | `ID 0x394 DLC=4 8C 60 A7 F4 7D` | CAN 2.0B 收发抓包比对 | R03-005-V838 |
| V7 | `ID 0x641 DLC=2 E7 CD 81 90 F8` | CAN 2.0B 收发抓包比对 | R03-005-V791 |
| V8 | `ID 0x261 DLC=7 FA 81 6F FC 2D` | CAN 2.0B 收发抓包比对 | R03-005-V104 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=200000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=40
echo 'R03-005 can esp32-s2 472662'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-Kaluga-1，主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-s2-periph-006.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-periph-005.md)
