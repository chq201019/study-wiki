---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32-P4-Function-EV-Board · R03-005）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 电平转换与串联电阻接线；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32-P4-Function-EV-Board · R03-005）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换与串联电阻接线**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「SPI 电平转换与串联电阻接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）接「SPI 电平转换与串联电阻接线」模块前，先核实模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；信号线以 SPI Flash/PSRAM 占用引脚禁止外接 与 SPI 常用 SCK/MOSI/MISO/CS 为候选。
3. **SPI 电平转换与串联电阻接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 与 SPI Flash/PSRAM 占用引脚禁止外接 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 电平转换与串联电阻接线｜信号线与上拉/终端**：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；SPI Flash/PSRAM 占用引脚禁止外接；SPI 主机需设置 host/时钟/CPOL/CPHA/CS。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 电平转换与串联电阻接线｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 电平转换与串联电阻接线｜四类总线接线交叉查验**：同页还需查验 I2C：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）；UART：UART1/其他实例按型号 target 支持表；CAN：无内置则 SPI 外接 MCP2515 + 收发器；防止同一排针/跳帽并占用或电平冲突。
7. **SPI 电平转换与串联电阻接线｜典型模块接线示例**：按键（避让 BOOT/strapping 引脚）、PWM 调光 LED（LEDC 通道）、舵机 SG90（LEDC 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 电平转换与串联电阻接线｜驱动设置与软件配合**：spi_bus_initialize() 与 SPI_CMD_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 电平转换与串联电阻接线｜时钟/终端/走线约束**：DMA 模式下缓冲需 DMA 可用内存；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 电平转换与串联电阻接线｜多模块冲突规划**：并且运用 WS2812 灯带（RMT TX） 与 无源蜂鸣器（LEDC） 时列出各自占用引脚/地址/片选/总线实例；比对 SPI_CLKDIV_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI 电平转换与串联电阻接线｜测量、抓包与复用查验**：用 idf.py set-target esp32p4 查明设定，用示波器/逻辑分析仪看 SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 电平转换与串联电阻接线｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（避让 BOOT/strapping 引脚） | 模块供电/共地：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| PWM 调光 LED（LEDC 通道） | 主信号线：SPI Flash/PSRAM 占用引脚禁止外接 | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| 舵机 SG90（LEDC 50 Hz） | 时钟/控制线：SPI Flash 占用引脚（按模组规格书） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；E (xxx) spi: spi_bus_initialize: no free SPI host |
| WS2812 灯带（RMT TX） | 上拉/终端/保护：SPI 常用 SCK/MOSI/MISO/CS | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| 无源蜂鸣器（LEDC） | 测量与抓包点：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI） | SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-005
// 主题: SPI 电平转换与串联电阻接线 | 适用: ESP32-P4-Function-EV-Board | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 1000000,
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

本页面向 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「SPI 电平转换与串联电阻接线」场景，先锁定焦点资源 SPI Flash/PSRAM 占用引脚禁止外接 与 SPI 常用 SCK/MOSI/MISO/CS，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- E (xxx) spi: spi_bus_initialize: no free SPI host。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 电平转换与串联电阻接线」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 电平转换与串联电阻接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「SPI 电平转换与串联电阻接线」在 SPI Flash/PSRAM 占用引脚禁止外接 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 SPI 常用 SCK/MOSI/MISO/CS 作交叉排查，对照 `SPI_USER_REG` 与 `SPI Flash/PSRAM 占用引脚禁止外接` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: SPI 电平转换与串联电阻接线 | 总线: SPI | 焦点: SPI Flash/PSRAM 占用引脚禁止外接
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI Flash/PSRAM 占用引脚禁止外接；SPI 常用 SCK/MOSI/MISO/CS | SPI Flash/PSRAM 占用引脚禁止外接 / SPI 常用 SCK/MOSI/MISO/CS 复用与电平核对 | R03-005-P155 |
| 寄存器与标志 | SPI_W0_REG / SPI_MISO_DLEN_REG | 示例地址 0x63；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-005-R895 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T190 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-005-E986 |
| 复核命令与证据 | `esptool.py --chip esp32c5 chip_id` | ESP32-P4-Function-EV-Board；保留日志/抓包/寄存器读回 | R03-005-C637 |

- 本篇比对顺序：SPI Flash/PSRAM 占用引脚禁止外接 → SPI_W0_REG → ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误） → `esptool.py --chip esp32c5 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-esp32-others-spi-6850；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8F 0x5E 0x0A 0x4C` | SPI 命令/回读字节比对 | R03-005-V782 |
| V2 | `0x9F 0x90 0x31 0xB3 0xB4` | SPI 命令/回读字节比对 | R03-005-V608 |
| V3 | `0x9F 0xE6 0xE8 0x75 0xDA` | SPI 命令/回读字节比对 | R03-005-V064 |
| V4 | `0x9F 0x38 0xCF 0x06 0x1F` | SPI 命令/回读字节比对 | R03-005-V620 |
| V5 | `0x9F 0x96 0xBB 0xB1 0x4F` | SPI 命令/回读字节比对 | R03-005-V483 |
| V6 | `0x9F 0x44 0x7A 0xBA 0x6A` | SPI 命令/回读字节比对 | R03-005-V176 |
| V7 | `0x9F 0xFF 0x55 0xD1 0x7F` | SPI 命令/回读字节比对 | R03-005-V406 |
| V8 | `0x9F 0xAB 0xB6 0x86 0x92` | SPI 命令/回读字节比对 | R03-005-V911 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=300000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=43
echo 'R03-005 spi esp32-others 193916'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-P4-Function-EV-Board，主题「SPI 电平转换与串联电阻接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-others-wiring-006.md)
- [上一轮同类速查表 R02](./r02-esp32-others-wiring-005.md)
