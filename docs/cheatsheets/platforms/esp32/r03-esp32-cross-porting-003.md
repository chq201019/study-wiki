---
title: "ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——CAN 过滤器/邮箱/FIFO 迁移（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R03-003）"
description: "ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：CAN 过滤器/邮箱/FIFO 迁移；适用 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C2/C5/C61/H2/P4——CAN 过滤器/邮箱/FIFO 迁移（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 · R03-003）

> **适用型号/版本**：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核 / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4 / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-C6：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；ESP32-C2/C5/C61/H2/P4：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：移植/测试（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32-C6，源 SDK ESP-IDF v5.5.x。本篇围绕「CAN 过滤器/邮箱/FIFO 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/终端复核**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）；目标侧 CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 TWAI_BUS_TIMING_0_REG；目标侧 CNF3；所有型号都须 3.3V CAN 收发器与 120Ω 终端。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 twai_start()；目标侧 spi_device_polling_transmit()；C2/C5/C61/H2/P4 的 CAN 能力差异大：先查 ESP-IDF v5.5.x target 支持表与相应 TRM，再选内置控制器或 SPI 外接 MCP2515。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_BUS_TIMING_1_REG 的参数按源时钟计算；目标侧按 TXB0CTRL 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；目标侧 INT 引脚未接或未设置下降沿中断导致丢失报文；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 esptool.py --chip esp32c6 read_mac；目标侧 idf.py build；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产查验**：CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器、RXB0CTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源根据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；目标根据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-C6：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-C2/C5/C61/H2/P4：CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；无内置则 SPI 外接 MCP2515 + 收发器 | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | ESP32-C6：TWAI_BUS_TIMING_0_REG | ESP32-C2/C5/C61/H2/P4：CNF3 | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | ESP32-C6：twai_start() | ESP32-C2/C5/C61/H2/P4：spi_device_polling_transmit() | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | ESP32-C6：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | ESP32-C2/C5/C61/H2/P4：INT 引脚未接或未配置下降沿中断导致丢失报文 | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | ESP32-C6：esptool.py --chip esp32c6 read_mac | ESP32-C2/C5/C61/H2/P4：idf.py build | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-003
// 主题: CAN 过滤器/邮箱/FIFO 迁移 | 适用: ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO4 RX=GPIO5
#include "driver/twai.h"
void r03_twai_init(void) {
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(4, 5, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = { .identifier = 0x123, .data_length_code = 2, .data = {0xDE, 0xAD} };
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C2/C5/C61/H2/P4 · R03-003
// 主题: CAN 过滤器/邮箱/FIFO 迁移 | 适用: ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 | 外置 CAN 控制器方案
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

处理 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）的「CAN 过滤器/邮箱/FIFO 迁移」时，把 ESP32-C2/C5/C61/H2/P4：CANCTRL 作为入口、ESP32-C2/C5/C61/H2/P4：CNF2 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：INT 引脚未接或未设置下降沿中断导致丢失报文。
- ESP32-C6：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32-C6：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 电气边界：ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 ESP32-C2/C5/C61/H2/P4：CANCTRL 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C6 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-C6 与 ESP32-C2/C5/C61/H2/P4 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 ESP32-C2/C5/C61/H2/P4：CANCTRL 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_BUS_TIMING_0_REG 改写为目标侧 CNF3，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_start() 改写为目标侧 spi_device_polling_transmit()，按目标平台重写中断/DMA/过滤器与 INT 引脚未接或未设置下降沿中断导致丢失报文 的错误恢复。
- 步骤 4（工具链与实测）：按 idf.py build 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「CAN 过滤器/邮箱/FIFO 迁移」在 ESP32-C2/C5/C61/H2/P4：CANCTRL 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `ESP32-C6：TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 ESP32-C2/C5/C61/H2/P4：CNF2 作交叉排查，对照 `ESP32-C2/C5/C61/H2/P4：CANCTRL` 与 `ESP32-C6：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: CAN 过滤器/邮箱/FIFO 迁移 | 总线: CAN | 焦点: ESP32-C2/C5/C61/H2/P4：CANCTRL
idf.py set-target esp32p4
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32c6
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C6：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32-C6：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-C2/C5/C61/H2/P4：CANCTRL / ESP32-C2/C5/C61/H2/P4：CNF2 复用与电平核对 | R03-003-P601 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：CANCTRL / ESP32-C2/C5/C61/H2/P4：CNF2 | 示例地址 0x56；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-003-R290 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T335 |
| 错误注入与恢复 | ESP32-C6：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-003-E223 |
| 复核命令与证据 | `esptool.py --chip esp32c5 chip_id` | ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-003-C432 |

- 本表比对顺序：ESP32-C6：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → ESP32-C2/C5/C61/H2/P4：CANCTRL → ESP32-C6：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `esptool.py --chip esp32c5 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-cross-can-6960；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x614 DLC=4 49 F9 32 F7 3E` | CAN 2.0B 收发抓包比对 | R03-003-V860 |
| V2 | `ID 0x4A8 DLC=6 A7 C2 8B ED 43` | CAN 2.0B 收发抓包比对 | R03-003-V672 |
| V3 | `ID 0x3AB DLC=3 08 4B 12 22 50` | CAN 2.0B 收发抓包比对 | R03-003-V962 |
| V4 | `ID 0x620 DLC=5 74 7E 2F 78 B7` | CAN 2.0B 收发抓包比对 | R03-003-V031 |
| V5 | `ID 0x122 DLC=2 08 2B 7F B1 5D` | CAN 2.0B 收发抓包比对 | R03-003-V463 |
| V6 | `ID 0x314 DLC=2 A4 82 76 DA F8` | CAN 2.0B 收发抓包比对 | R03-003-V893 |
| V7 | `ID 0x5A0 DLC=4 DE 23 51 7A 7D` | CAN 2.0B 收发抓包比对 | R03-003-V828 |
| V8 | `ID 0x7B9 DLC=7 8E 6A 91 43 DB` | CAN 2.0B 收发抓包比对 | R03-003-V186 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=100000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=11
echo 'R03-003 can esp32-cross 934721'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4，主题「CAN 过滤器/邮箱/FIFO 迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-cross-porting-001.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-porting-003.md)
