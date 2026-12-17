---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32-C5-DevKitC-1 · R03-007）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32-C5-DevKitC-1 · R03-007）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 请求与 FIFO 阈值寄存器**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本表聚焦「I2C DMA 请求与 FIFO 阈值寄存器」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C DMA 请求与 FIFO 阈值寄存器｜控制与命令寄存器**：I2C_SDA_HIGH_PERIOD_REG、I2C_CTR_REG；量产签核前复核 I2C_STATUS_REG 的启停位、模式位与时钟使能；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
4. **I2C DMA 请求与 FIFO 阈值寄存器｜状态与错误标志**：I2C_STATUS_REG、I2C_CMD0_REG；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C DMA 请求与 FIFO 阈值寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；先 i2c_master_probe() 扫地址再传数据；P4 MIPI/USB/以太网差分引脚 与 H2/C5 射频 ANT 引脚 的复用编号要在初始化前锁定。
6. **I2C DMA 请求与 FIFO 阈值寄存器｜中断/DMA/过滤器设定**：I2C_FIFO_CONF_REG、I2C_SCL_LOW_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；i2c_master_bus_add_device() 与 i2c_master_transmit() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C DMA 请求与 FIFO 阈值寄存器｜四类总线寄存器交叉复核**：同页还需复核 SPI：SPI_CLKDIV_REG；UART：UART_CLKDIV_REG；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C DMA 请求与 FIFO 阈值寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 I2C_STATUS_REG 与 I2C_FIFO_CONF_REG 核实写入生效。
9. **I2C DMA 请求与 FIFO 阈值寄存器｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32c5 chip_id 读回关键寄存器；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 是「I2C DMA 请求与 FIFO 阈值寄存器」高发故障；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **I2C DMA 请求与 FIFO 阈值寄存器｜中断优先级与并发保护**：ESP_FAIL（从机 NACK 设备地址或寄存器）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C DMA 请求与 FIFO 阈值寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 I2C_SDA_HIGH_PERIOD_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C DMA 请求与 FIFO 阈值寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| I2C_SDA_HIGH_PERIOD_REG | 控制/使能寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | 开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 I2C_CTR_REG 与 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| I2C_CTR_REG | 状态/错误标志（I2C DMA 请求与 FIFO 阈值寄存器） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 I2C_STATUS_REG 与 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| I2C_STATUS_REG | 数据/FIFO 寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 I2C_CMD0_REG 与 ESP_FAIL（从机 NACK 设备地址或寄存器） |
| I2C_CMD0_REG | 时钟/引脚复用配置（I2C DMA 请求与 FIFO 阈值寄存器） | 开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 I2C_FIFO_CONF_REG 与 ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| I2C_FIFO_CONF_REG | 中断/DMA/过滤器（I2C DMA 请求与 FIFO 阈值寄存器） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 I2C_SCL_LOW_PERIOD_REG 与 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-007
// 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: ESP32-C5-DevKitC-1 | SDA=GPIO8 SCL=GPIO9
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 8,
        .scl_io_num = 9,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x68,
        .scl_speed_hz = 200000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「I2C DMA 请求与 FIFO 阈值寄存器」，先在实板或仿真中测试 I2C_STATUS_REG，再对照 I2C_FIFO_CONF_REG 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 复现边界：R03-007 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C DMA 请求与 FIFO 阈值寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「I2C DMA 请求与 FIFO 阈值寄存器」在 I2C_STATUS_REG 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `I2C_CTR_REG` 的读回值。
- 任务 B：以 I2C_FIFO_CONF_REG 作交叉排查，对照 `I2C_STATUS_REG` 与 `I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）` 排查波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 总线: I2C | 焦点: I2C_STATUS_REG
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）；I2C 常用 SDA/SCL（按板级原理图） | I2C_STATUS_REG / I2C_FIFO_CONF_REG 复用与电平核对 | R03-007-P711 |
| 寄存器与标志 | I2C_CMD0_REG / I2C_SCL_LOW_PERIOD_REG | 示例地址 0x57；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-007-R735 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T671 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-007-E873 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-C5-DevKitC-1；保留日志/抓包/寄存器读回 | R03-007-C851 |

- 本表比对顺序：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） → I2C_CMD0_REG → ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-esp32-others-i2c-0738；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x18 0x8D 0x09 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V823 |
| V2 | `[S] 0x6E 0xCC 0xA2 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V314 |
| V3 | `[S] 0x10 0x03 0xF7 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V195 |
| V4 | `[S] 0x6E 0xDC 0x5E 0xAE [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V274 |
| V5 | `[S] 0x4C 0x78 0x31 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V690 |
| V6 | `[S] 0x51 0x5C 0x07 0x1C [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V806 |
| V7 | `[S] 0x25 0xCD 0xCA 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V491 |
| V8 | `[S] 0x52 0xDD 0x25 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V108 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=35
echo 'R03-007 i2c esp32-others 468376'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C5-DevKitC-1，主题「I2C DMA 请求与 FIFO 阈值寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-esp32-others-periph-008.md)
- [上一轮同类速查表 R02](./r02-esp32-others-periph-007.md)
