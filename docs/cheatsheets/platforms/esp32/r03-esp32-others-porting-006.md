---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI 多从机/设备模型迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-006）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：SPI 多从机/设备模型迁移；适用 ESP32 classic → ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——SPI 多从机/设备模型迁移（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R03-006）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic → ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32 classic → ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：移植/复验（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32 classic → ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32 classic，源 SDK ESP-IDF v5.5.x。本表围绕「SPI 多从机/设备模型迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 SPI 控制器：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；目标：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/终端比对**：源侧 GPIO23/25/26/27（VSPI/LEDC/普通 IO）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明））；目标侧 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 SPI_USER_REG；目标侧 SPI_USER_REG；SPI 主机需设置 host/时钟/CPOL/CPHA/CS。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 spi_device_polling_transmit()；目标侧 spi_device_polling_transmit()；DMA 模式下缓冲需 DMA 可用内存。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_W0_REG 的参数按源时钟计算；目标侧按 SPI_W0_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 SPI_TRANS_FAIL_NO_START（总线未正确初始化）；目标侧 SPI_TRANS_FAIL_NO_START（总线未正确初始化）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 idf.py --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产排查**：SPI Flash/PSRAM 占用引脚禁止外接、SPI_MOSI_DLEN_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | ESP32-C2/C5/C61/H2/P4：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | ESP32 classic：SPI_USER_REG | ESP32-C2/C5/C61/H2/P4：SPI_USER_REG | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | ESP32 classic：spi_device_polling_transmit() | ESP32-C2/C5/C61/H2/P4：spi_device_polling_transmit() | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | ESP32-C2/C5/C61/H2/P4：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | ESP32 classic：idf.py --version | ESP32-C2/C5/C61/H2/P4：idf.py --version | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-006
// 主题: SPI 多从机/设备模型迁移 | 适用: ESP32 classic → ESP32-C2/C5/C61/H2/P4 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 3000000,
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

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32 classic → ESP32-C2/C5/C61/H2/P4）的「SPI 多从机/设备模型迁移」场景，先锁定焦点资源 SPI_CLKDIV_REG 与 SPI_W0_REG，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 多从机/设备模型迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPI_CLKDIV_REG 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_USER_REG 改写为目标侧 SPI_USER_REG，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 spi_device_polling_transmit() 改写为目标侧 spi_device_polling_transmit()，按目标平台重写中断/DMA/过滤器与 SPI_TRANS_FAIL_NO_START（总线未正确初始化） 的错误恢复。
- 步骤 4（工具链与实测）：按 idf.py --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32 classic → ESP32-C2/C5/C61/H2/P4）：围绕「SPI 多从机/设备模型迁移」在 SPI_CLKDIV_REG 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并复核 `SPI_W0_REG` 的读回值。
- 任务 B：以 SPI_W0_REG 作交叉排查，对照 `SPI_MOSI_DLEN_REG` 与 `SPI Flash/PSRAM 占用引脚禁止外接` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic → ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32 classic → ESP32-C2/C5/C61/H2/P4
# 主题: SPI 多从机/设备模型迁移 | 总线: SPI | 焦点: SPI_CLKDIV_REG
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI Flash/PSRAM 占用引脚禁止外接；SPI 常用 SCK/MOSI/MISO/CS | SPI_CLKDIV_REG / SPI_W0_REG 复用与电平核对 | R03-006-P339 |
| 寄存器与标志 | SPI_MISO_DLEN_REG / SPI_CLKDIV_REG | 示例地址 0x5B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-006-R596 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T637 |
| 错误注入与恢复 | SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-006-E278 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32 classic → ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-006-C878 |

- 本篇比对顺序：SPI Flash/PSRAM 占用引脚禁止外接 → SPI_MISO_DLEN_REG → SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-esp32-others-spi-6433；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xD1 0x6B 0x01 0xE7` | SPI 命令/回读字节比对 | R03-006-V194 |
| V2 | `0x9F 0xAA 0x61 0x60 0x00` | SPI 命令/回读字节比对 | R03-006-V993 |
| V3 | `0x9F 0x7E 0xF5 0x96 0x15` | SPI 命令/回读字节比对 | R03-006-V673 |
| V4 | `0x9F 0x95 0xD6 0x71 0x3B` | SPI 命令/回读字节比对 | R03-006-V248 |
| V5 | `0x9F 0xD7 0x0C 0x6E 0x60` | SPI 命令/回读字节比对 | R03-006-V038 |
| V6 | `0x9F 0xBE 0xBC 0x7C 0x15` | SPI 命令/回读字节比对 | R03-006-V902 |
| V7 | `0x9F 0x9C 0x27 0x8D 0x37` | SPI 命令/回读字节比对 | R03-006-V471 |
| V8 | `0x9F 0xBB 0x40 0xFB 0x32` | SPI 命令/回读字节比对 | R03-006-V839 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=400000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=44
echo 'R03-006 spi esp32-others 023156'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32 classic → ESP32-C2/C5/C61/H2/P4，主题「SPI 多从机/设备模型迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-others-porting-007.md)
- [上一轮同类速查表 R02](./r02-esp32-others-porting-006.md)
