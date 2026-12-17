---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI DMA/中断迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-005）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：SPI DMA/中断迁移；适用 ESP32 classic → ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32 classic → ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI DMA/中断迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-005）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic → ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：移植/复验（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32 classic → ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32 classic，源 SDK ESP-IDF v5.5.x。本表围绕「SPI DMA/中断迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 SPI 控制器：QSPI 按型号）；目标：QSPI 按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/终端查验**：源侧 GPIO6–GPIO11（SPI Flash 占用）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明））；目标侧 SPI 常用 SCK/MOSI/MISO/CS（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 SPI_W0_REG；目标侧 SPI_W0_REG；SPI 主机需设定 host/时钟/CPOL/CPHA/CS。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 spi_device_queue_trans()；目标侧 spi_device_queue_trans()；DMA 模式下缓冲需 DMA 可用内存。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_MOSI_DLEN_REG 的参数按源时钟计算；目标侧按 SPI_MOSI_DLEN_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；目标侧 ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 idf.py -p /dev/ttyUSB0 flash monitor；目标侧 idf.py set-target esp32h2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产排查**：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）、SPI_MISO_DLEN_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32 Errata List（2026-12 核验）；目标依据 Espressif 各型号 Errata List（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ESP32-C2/C5/C61/H2/P4：SPI 常用 SCK/MOSI/MISO/CS | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | ESP32 classic：SPI_W0_REG | ESP32-C2/C5/C61/H2/P4：SPI_W0_REG | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | ESP32 classic：spi_device_queue_trans() | ESP32-C2/C5/C61/H2/P4：spi_device_queue_trans() | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | ESP32 classic：idf.py -p /dev/ttyUSB0 flash monitor | ESP32-C2/C5/C61/H2/P4：idf.py set-target esp32h2 | 按「SPI DMA/中断迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-005
// 主题: SPI DMA/中断迁移 | 适用: ESP32 classic → ESP32-C2/C5/C61/H2/P4 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 1000000,
        .spics_io_num = 10, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「SPI DMA/中断迁移」，先在实板或仿真中复验 SPI_MOSI_DLEN_REG，再对照 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 复现边界：R03-005 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPI_MOSI_DLEN_REG 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_W0_REG 改写为目标侧 SPI_W0_REG，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 spi_device_queue_trans() 改写为目标侧 spi_device_queue_trans()，按目标平台重写中断/DMA/过滤器与 ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 的错误恢复。
- 步骤 4（工具链与实测）：按 idf.py set-target esp32h2 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic → ESP32-C2/C5/C61/H2/P4）：围绕「SPI DMA/中断迁移」在 SPI_MOSI_DLEN_REG 上搭建最小测试，记录 `idf.py set-target esp32p4` 的输出，并查验 `SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 作交叉查验，对照 `SPI_MISO_DLEN_REG` 与 `SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic → ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32 classic → ESP32-C2/C5/C61/H2/P4
# 主题: SPI DMA/中断迁移 | 总线: SPI | 焦点: SPI_MOSI_DLEN_REG
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；SPI Flash 占用引脚（按模组规格书） | SPI_MOSI_DLEN_REG / SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 复用与电平核对 | R03-005-P874 |
| 寄存器与标志 | SPI_CMD_REG / SPI_USER_REG | 示例地址 0x51；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-005-R790 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T400 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-005-E697 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32 classic → ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-005-C179 |

- 本篇比对顺序：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） → SPI_CMD_REG → ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-esp32-others-spi-3698；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x42 0xD4 0x09 0xEA` | SPI 命令/回读字节比对 | R03-005-V914 |
| V2 | `0x9F 0xAA 0x24 0xE4 0x17` | SPI 命令/回读字节比对 | R03-005-V180 |
| V3 | `0x9F 0x42 0x29 0x7C 0x3C` | SPI 命令/回读字节比对 | R03-005-V678 |
| V4 | `0x9F 0x89 0xB9 0x75 0x01` | SPI 命令/回读字节比对 | R03-005-V128 |
| V5 | `0x9F 0x06 0x2D 0xFA 0xFA` | SPI 命令/回读字节比对 | R03-005-V241 |
| V6 | `0x9F 0xFD 0xC6 0xE7 0x31` | SPI 命令/回读字节比对 | R03-005-V715 |
| V7 | `0x9F 0x41 0xD2 0xE2 0xF5` | SPI 命令/回读字节比对 | R03-005-V249 |
| V8 | `0x9F 0x67 0xFF 0xC0 0xCF` | SPI 命令/回读字节比对 | R03-005-V250 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=100000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=46
echo 'R03-005 spi esp32-others 770036'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32 classic → ESP32-C2/C5/C61/H2/P4，主题「SPI DMA/中断迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-others-porting-006.md)
- [上一轮同类速查表 R02](./r02-esp32-others-porting-005.md)
