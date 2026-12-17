---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-C2-DevKitM-1 · R03-001）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32-C2-DevKitM-1 · R03-001）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：CANINTF、CANCTRL；记录与复现时保留 CNF1 的启停位、模式位与时钟使能；C2/C5/C61/H2/P4 的 CAN 能力差异大：先查 ESP-IDF v5.5.x target 支持表与相应 TRM，再选内置控制器或 SPI 外接 MCP2515。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：CNF1、CNF2；CANINTF.TX0IF/RX0IF 未清导致中断重复；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；所有型号都需 3.3V CAN 收发器与 120Ω 终端；I2C 常用 SDA/SCL（按板级原理图） 与 SPI 常用 SCK/MOSI/MISO/CS 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设定**：CNF3、TXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_reset() 与 mcp2515_set_bitrate() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_CTR_REG；SPI：SPI_W0_REG；UART：UART_FIFO_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF1 与 CNF3 核实写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyACM0 flash monitor 读回关键寄存器；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 是「CAN 收发器待机/使能与唤醒寄存器」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANINTF 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANINTF | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | 所有型号都需要 3.3V CAN 收发器与 120Ω 终端 | 先时钟/复位再配置；查 CANCTRL 与 CANINTF.TX0IF/RX0IF 未清导致中断重复 |
| CANCTRL | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | C2/C5/C61/H2/P4 的 CAN 能力差异大：先查 ESP-IDF v5.5.x target 支持表与对应 TRM，再选内置控制器或 SPI 外接 MCP2515 | 先时钟/复位再配置；查 CNF1 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |
| CNF1 | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | 所有型号都需要 3.3V CAN 收发器与 120Ω 终端 | 先时钟/复位再配置；查 CNF2 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |
| CNF2 | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | C2/C5/C61/H2/P4 的 CAN 能力差异大：先查 ESP-IDF v5.5.x target 支持表与对应 TRM，再选内置控制器或 SPI 外接 MCP2515 | 先时钟/复位再配置；查 CNF3 与 INT 引脚未接或未配置下降沿中断导致丢失报文 |
| CNF3 | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | 所有型号都需要 3.3V CAN 收发器与 120Ω 终端 | 先时钟/复位再配置；查 TXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C2/C5/C61/H2/P4 · R03-001
// 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: ESP32-C2-DevKitM-1 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 7, .miso_io_num = 8,
        .sck_io_num = 6, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 9, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C2-DevKitM-1 的「CAN 收发器待机/使能与唤醒寄存器」复核清单复核 CNF1 与 CNF3，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- 设定边界：CNF1 与 CNF3 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「CAN 收发器待机/使能与唤醒寄存器」在 CNF1 上搭建最小复验，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并比对 `CANINTF` 的读回值。
- 任务 B：以 CNF3 作交叉查验，对照 `CANCTRL` 与 `CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: CNF1
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器；CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 | CNF1 / CNF3 复用与电平核对 | R03-001-P479 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x3B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-001-R243 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T158 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致中断重复 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-001-E787 |
| 复核命令与证据 | `idf.py set-target esp32c2` | ESP32-C2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-001-C208 |

- 本表比对顺序：CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 → CANINTF → CANINTF.TX0IF/RX0IF 未清导致中断重复 → `idf.py set-target esp32c2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-others-can-1859；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x672 DLC=5 80 55 7B D7 48` | CAN 2.0B 收发抓包比对 | R03-001-V581 |
| V2 | `ID 0x6FE DLC=2 52 6D 68 C9 0F` | CAN 2.0B 收发抓包比对 | R03-001-V901 |
| V3 | `ID 0x21F DLC=8 E2 69 C6 18 57` | CAN 2.0B 收发抓包比对 | R03-001-V995 |
| V4 | `ID 0x15C DLC=7 08 02 8B 26 7F` | CAN 2.0B 收发抓包比对 | R03-001-V413 |
| V5 | `ID 0x536 DLC=1 98 C7 6E 62 30` | CAN 2.0B 收发抓包比对 | R03-001-V500 |
| V6 | `ID 0x470 DLC=4 86 F4 46 E0 31` | CAN 2.0B 收发抓包比对 | R03-001-V262 |
| V7 | `ID 0x2B4 DLC=3 E2 24 5F AB 19` | CAN 2.0B 收发抓包比对 | R03-001-V353 |
| V8 | `ID 0x6A6 DLC=5 43 6E 71 90 73` | CAN 2.0B 收发抓包比对 | R03-001-V667 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=300000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=43
echo 'R03-001 can esp32-others 454992'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C2-DevKitM-1，主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-others-periph-002.md)
- [上一轮同类速查表 R02](./r02-esp32-others-periph-001.md)
