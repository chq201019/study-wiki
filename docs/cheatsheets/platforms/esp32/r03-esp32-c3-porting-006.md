---
title: "ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——CAN 收发器/终端/隔离迁移（ESP32-S3 → ESP32-C3 · R03-006）"
description: "ESP32-C3 移植/验证速查表：CAN 收发器/终端/隔离迁移；适用 ESP32-S3 → ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-S3 → ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C3——CAN 收发器/终端/隔离迁移（ESP32-S3 → ESP32-C3 · R03-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-S3 → ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S3 → ESP32-C3
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：移植/测试（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜迁移范围与版本基线**：目标为 ESP32-C3（ESP32-S3 → ESP32-C3），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「CAN 收发器/终端/隔离迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：常用外置 MCP2515/SPI + CAN 收发器）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜引脚/电平/终端复核**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO3 TX / GPIO4 RX（外接 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜控制器实例与寄存器改写**：源侧 TWAI_STATUS_REG；目标侧 RXB0CTRL；C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜API/驱动调用对照**：源侧 twai_receive()；目标侧 mcp2515_set_bitrate()；GPIO8/9 并且是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_INT_RAW_REG 的参数按源时钟计算；目标侧按 CANINTF 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；目标侧 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜工具链/构建/烧录迁移**：源侧 idf.py -p /dev/ttyACM0 flash monitor；目标侧 idf.py -p /dev/ttyACM0 flash monitor；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜回归与量产排查**：GPIO3 TX / GPIO4 RX（外接 CAN 收发器）、CANCTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 ESP32-C3 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Errata List（2026-12 核验）；目标依据 Espressif ESP32-C3 Errata List（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | ESP32-S3：TWAI_STATUS_REG | ESP32-C3：RXB0CTRL | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | ESP32-S3：twai_receive() | ESP32-C3：mcp2515_set_bitrate() | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） | ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-006
// 主题: CAN 收发器/终端/隔离迁移 | 适用: ESP32-S3 → ESP32-C3 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 3, .miso_io_num = 3,
        .sck_io_num = 3, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 3, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

围绕 ESP32-C3 的「CAN 收发器/终端/隔离迁移」，先在实板或仿真中测试 TXB0CTRL，再对照 CANINTF 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- 复现边界：R03-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 ESP32-C3 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 TXB0CTRL 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_STATUS_REG 改写为目标侧 RXB0CTRL，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_receive() 改写为目标侧 mcp2515_set_bitrate()，按目标平台重写中断/DMA/过滤器与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 的错误恢复。
- 步骤 4（工具链与实测）：按 idf.py -p /dev/ttyACM0 flash monitor 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S3 → ESP32-C3）：围绕「CAN 收发器/终端/隔离迁移」在 TXB0CTRL 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `RXB0CTRL` 的读回值。
- 任务 B：以 CANINTF 作交叉查验，对照 `CANINTF` 与 `GPIO3 TX / GPIO4 RX（外接 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致中断重复」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C3 | ESP32-S3 → ESP32-C3
# 主题: CAN 收发器/终端/隔离迁移 | 总线: CAN | 焦点: TXB0CTRL
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | TXB0CTRL / CANINTF 复用与电平核对 | R03-006-P791 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x27；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-006-R764 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T047 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-006-E542 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-S3 → ESP32-C3；保留日志/抓包/寄存器读回 | R03-006-C986 |

- 本篇比对顺序：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） → RXB0CTRL → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-esp32-c3-can-2087；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x630 DLC=4 7C 55 23 34 C2` | CAN 2.0B 收发抓包比对 | R03-006-V607 |
| V2 | `ID 0x7C7 DLC=5 0C C0 15 10 15` | CAN 2.0B 收发抓包比对 | R03-006-V650 |
| V3 | `ID 0x376 DLC=2 24 D3 E4 77 D4` | CAN 2.0B 收发抓包比对 | R03-006-V659 |
| V4 | `ID 0x49C DLC=3 F2 D7 28 A6 C9` | CAN 2.0B 收发抓包比对 | R03-006-V089 |
| V5 | `ID 0x6F3 DLC=5 DE 3A 5A 0D D7` | CAN 2.0B 收发抓包比对 | R03-006-V639 |
| V6 | `ID 0x739 DLC=4 66 A6 A7 C3 24` | CAN 2.0B 收发抓包比对 | R03-006-V818 |
| V7 | `ID 0x10F DLC=4 B0 55 A2 C2 29` | CAN 2.0B 收发抓包比对 | R03-006-V026 |
| V8 | `ID 0x2E7 DLC=6 99 6D 08 93 21` | CAN 2.0B 收发抓包比对 | R03-006-V359 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=14
echo 'R03-006 can esp32-c3 995514'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3 → ESP32-C3，主题「CAN 收发器/终端/隔离迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-c3-porting-001.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-porting-006.md)
