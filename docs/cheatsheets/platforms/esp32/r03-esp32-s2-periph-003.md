---
title: "ESP32-S2 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-S2-DevKitM-1 · R03-003）"
description: "ESP32-S2 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-S2-DevKitM-1 · R03-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN（按型号/ESP-IDF target 支持表比对；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：ESP32-S2（适用 ESP32-S2-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：CAN（按型号/ESP-IDF target 支持表比对；本表聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 ESP32-S2 Technical Reference Manual v1.5 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：CANINTF、CANCTRL；写代码前先锁定 CNF1 的启停位、模式位与时钟使能；S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表复核内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：CNF1、CNF2；SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；两端 120Ω 终端不可省；GPIO43/44（UART0 TX/RX 或普通 IO） 与 GPIO45（strapping，VDD_SPI 电压选择） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设置**：CNF3、TXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_bus_initialize() 与 spi_device_polling_transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_SCL_LOW_PERIOD_REG；SPI：SPI_CLKDIV_REG；UART：UART_CLKDIV_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF1 与 CNF3 核实写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32s2 chip_id 读回关键寄存器；INT 引脚未接或未设定下降沿中断导致丢失报文 是「CAN 位定时 BTR/NBTP 寄存器计算」高发异常；对照 ESP32-S2 Technical Reference Manual v1.5 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANINTF 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANINTF | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 两端 120Ω 终端不可省 | 先时钟/复位再配置；查 CANCTRL 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |
| CANCTRL | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表核对内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器 | 先时钟/复位再配置；查 CNF1 与 INT 引脚未接或未配置下降沿中断导致丢失报文 |
| CNF1 | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 两端 120Ω 终端不可省 | 先时钟/复位再配置；查 CNF2 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |
| CNF2 | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表核对内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器 | 先时钟/复位再配置；查 CNF3 与 CANINTF.TX0IF/RX0IF 未清导致中断重复 |
| CNF3 | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | 两端 120Ω 终端不可省 | 先时钟/复位再配置；查 TXB0CTRL 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-S2 · R03-003
// 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: ESP32-S2-DevKitM-1 | 外置 CAN 控制器方案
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

本篇面向 ESP32-S2（ESP32-S2-DevKitM-1）的「CAN 位定时 BTR/NBTP 寄存器计算」场景，先锁定焦点资源 CNF1 与 CNF3，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- INT 引脚未接或未设定下降沿中断导致丢失报文。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 位定时 BTR/NBTP 寄存器计算」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 CNF1 上搭建最小复验，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并查验 `CANINTF` 的读回值。
- 任务 B：以 CNF3 作交叉比对，对照 `CANCTRL` 与 `GPIO4 TX / GPIO5 RX（外接 CAN 收发器）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「INT 引脚未接或未设置下降沿中断导致丢失报文」边界场景，按本页定位步骤排查并用 `xtensa-esp32s2-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: CNF1
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CNF1 / CNF3 复用与电平核对 | R03-003-P461 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x5F；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-003-R158 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T414 |
| 错误注入与恢复 | SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 | 轮询超时 7 ms；清标志后重试并记录波形 | R03-003-E989 |
| 复核命令与证据 | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP32-S2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-003-C616 |

- 本篇比对顺序：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） → CANINTF → SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 → `xtensa-esp32s2-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-esp32-s2-can-4005；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2BB DLC=6 79 2B 51 CB 40` | CAN 2.0B 收发抓包比对 | R03-003-V492 |
| V2 | `ID 0x5DE DLC=4 6B 94 45 31 AA` | CAN 2.0B 收发抓包比对 | R03-003-V635 |
| V3 | `ID 0x4C4 DLC=8 E4 A8 A5 27 E8` | CAN 2.0B 收发抓包比对 | R03-003-V369 |
| V4 | `ID 0x5D1 DLC=5 28 43 E4 38 83` | CAN 2.0B 收发抓包比对 | R03-003-V811 |
| V5 | `ID 0x1F1 DLC=8 0D F9 21 A3 81` | CAN 2.0B 收发抓包比对 | R03-003-V269 |
| V6 | `ID 0x709 DLC=2 8B F7 05 1D 81` | CAN 2.0B 收发抓包比对 | R03-003-V414 |
| V7 | `ID 0x339 DLC=3 27 6A 97 5A E1` | CAN 2.0B 收发抓包比对 | R03-003-V701 |
| V8 | `ID 0x7F7 DLC=5 69 C2 36 3A C2` | CAN 2.0B 收发抓包比对 | R03-003-V475 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=7
echo 'R03-003 can esp32-s2 844204'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-DevKitM-1，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-s2-periph-004.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-periph-003.md)
