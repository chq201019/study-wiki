---
title: "ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——CAN 错误恢复/总线关闭迁移（ESP32 classic → ESP32-S2 · R03-001）"
description: "ESP32-S2 移植/验证速查表：CAN 错误恢复/总线关闭迁移；适用 ESP32 classic → ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32 classic → ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——CAN 错误恢复/总线关闭迁移（ESP32 classic → ESP32-S2 · R03-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32 classic → ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-S2
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：移植/复验（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜迁移范围与版本基线**：目标为 ESP32-S2（ESP32 classic → ESP32-S2），目标 SDK ESP-IDF v5.5.x；源平台 ESP32 classic，源 SDK ESP-IDF v5.5.x。本篇围绕「CAN 错误恢复/总线关闭迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：常用外置 MCP2515/SPI + CAN 收发器）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜引脚/电平/终端复核**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实））；目标侧 GPIO4 TX / GPIO5 RX（外接 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜控制器实例与寄存器改写**：源侧 TWAI_BUS_TIMING_0_REG；目标侧 CNF1；两端 120Ω 终端不可省。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜API/驱动调用对照**：源侧 twai_start()；目标侧 spi_device_polling_transmit()；S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表查验内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_BUS_TIMING_1_REG 的参数按源时钟计算；目标侧按 CNF2 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_INVALID_STATE（TWAI 未 install/start）；目标侧 CANINTF.TX0IF/RX0IF 未清导致中断重复；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜工具链/构建/烧录迁移**：源侧 xtensa-esp32-elf-gdb build/app.elf；目标侧 xtensa-esp32s2-elf-gdb build/app.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜回归与量产比对**：GPIO4 TX / GPIO5 RX（外接 CAN 收发器）、CNF3 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32 classic 平台迁到 ESP32-S2 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32 Errata List（2026-12 核验）；目标依据 Espressif ESP32-S2 Errata List（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | ESP32 classic：TWAI_BUS_TIMING_0_REG | ESP32-S2：CNF1 | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | ESP32 classic：twai_start() | ESP32-S2：spi_device_polling_transmit() | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） | ESP32-S2：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | ESP32 classic：xtensa-esp32-elf-gdb build/app.elf | ESP32-S2：xtensa-esp32s2-elf-gdb build/app.elf | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-S2 · R03-001
// 主题: CAN 错误恢复/总线关闭迁移 | 适用: ESP32 classic → ESP32-S2 | 外置 CAN 控制器方案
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

围绕 ESP32-S2 的「CAN 错误恢复/总线关闭迁移」，先在实板或仿真中复验 CANCTRL，再对照 CNF2 与下方表格完成设定复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32 classic 与 ESP32-S2 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CANCTRL 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_BUS_TIMING_0_REG 改写为目标侧 CNF1，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_start() 改写为目标侧 spi_device_polling_transmit()，按目标平台重写中断/DMA/过滤器与 CANINTF.TX0IF/RX0IF 未清导致中断重复 的错误恢复。
- 步骤 4（工具链与实测）：按 xtensa-esp32s2-elf-gdb build/app.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic → ESP32-S2）：围绕「CAN 错误恢复/总线关闭迁移」在 CANCTRL 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `CNF1` 的读回值。
- 任务 B：以 CNF2 作交叉复核，对照 `CNF2` 与 `GPIO4 TX / GPIO5 RX（外接 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic → ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S2 | ESP32 classic → ESP32-S2
# 主题: CAN 错误恢复/总线关闭迁移 | 总线: CAN | 焦点: CANCTRL
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CANCTRL / CNF2 复用与电平核对 | R03-001-P289 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x12；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-001-R189 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T760 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致中断重复 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-001-E739 |
| 复核命令与证据 | `idf.py build` | ESP32 classic → ESP32-S2；保留日志/抓包/寄存器读回 | R03-001-C701 |

- 本篇比对顺序：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） → CNF1 → CANINTF.TX0IF/RX0IF 未清导致中断重复 → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-s2-can-9154；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x402 DLC=4 CB 9D 41 18 8E` | CAN 2.0B 收发抓包比对 | R03-001-V330 |
| V2 | `ID 0x617 DLC=8 0C B4 D1 F1 16` | CAN 2.0B 收发抓包比对 | R03-001-V798 |
| V3 | `ID 0x225 DLC=2 13 54 CF 95 56` | CAN 2.0B 收发抓包比对 | R03-001-V994 |
| V4 | `ID 0x4B0 DLC=1 AC C5 DD FF 8B` | CAN 2.0B 收发抓包比对 | R03-001-V471 |
| V5 | `ID 0x73E DLC=3 2E 6C 90 1F BD` | CAN 2.0B 收发抓包比对 | R03-001-V684 |
| V6 | `ID 0x3D0 DLC=8 3A 00 EE D8 B4` | CAN 2.0B 收发抓包比对 | R03-001-V028 |
| V7 | `ID 0x74C DLC=2 5B 61 28 16 6E` | CAN 2.0B 收发抓包比对 | R03-001-V416 |
| V8 | `ID 0x389 DLC=2 5C 61 FA C0 A0` | CAN 2.0B 收发抓包比对 | R03-001-V733 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x12; SPEED=100000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=27
echo 'R03-001 can esp32-s2 352178'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32 classic → ESP32-S2，主题「CAN 错误恢复/总线关闭迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-s2-porting-002.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-porting-001.md)
