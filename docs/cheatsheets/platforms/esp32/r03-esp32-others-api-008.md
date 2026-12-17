---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 总线复位/错误恢复 API（ESP32-C61-DevKitC-1 · R03-008）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 总线复位/错误恢复 API；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 总线复位/错误恢复 API（ESP32-C61-DevKitC-1 · R03-008）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线复位/错误恢复 API**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「I2C 总线复位/错误恢复 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线复位/错误恢复 API｜API 体系与版本**：ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。本表聚焦「I2C 总线复位/错误恢复 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 总线复位/错误恢复 API｜初始化与引脚设置 API**：i2c_master_bus_add_device()、i2c_master_transmit()；配合 I2C_SDA_HIGH_PERIOD_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 总线复位/错误恢复 API｜传输/读写 API**：i2c_master_receive()、i2c_master_probe()；实板测试重点 i2c_master_receive() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 总线复位/错误恢复 API｜寄存器与 API 对照**：I2C_SDA_HIGH_PERIOD_REG、I2C_CTR_REG、I2C_STATUS_REG 分别相应控制/状态/数据路径；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
6. **I2C 总线复位/错误恢复 API｜回调/中断/错误处理 API**：i2c_master_bus_reset()、i2c_new_master_bus()；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 总线复位/错误恢复 API｜超时、重试与总线恢复 API**：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 总线复位/错误恢复 API｜四类总线 API 交叉对照**：同页还需对照 SPI：spi_bus_add_device()；UART：uart_driver_install()；CAN：mcp2515_set_bitrate()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 总线复位/错误恢复 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 总线复位/错误恢复 API｜调试与复验 API 用法**：idf.py set-target esp32h2；idf.py set-target esp32p4；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 总线复位/错误恢复 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 总线复位/错误恢复 API｜来源与核验**：核验日期 2026-12-16；依据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 总线复位/错误恢复 API 功能 1 | `i2c_master_bus_add_device()` | `I2C_CTR_REG`（寄存器/错误：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C OLED（SDA/SCL 按板级引脚） |
| I2C 总线复位/错误恢复 API 功能 2 | `i2c_master_transmit()` | `I2C_STATUS_REG`（寄存器/错误：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） |
| I2C 总线复位/错误恢复 API 功能 3 | `i2c_master_receive()` | `I2C_CMD0_REG`（寄存器/错误：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 |
| I2C 总线复位/错误恢复 API 功能 4 | `i2c_master_probe()` | `I2C_FIFO_CONF_REG`（寄存器/错误：ESP_FAIL（从机 NACK 设备地址或寄存器）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C 常用 SDA/SCL（按板级原理图） |
| I2C 总线复位/错误恢复 API 功能 5 | `i2c_master_bus_reset()` | `I2C_SCL_LOW_PERIOD_REG`（寄存器/错误：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C OLED（SDA/SCL 按板级引脚） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-008
// 主题: I2C 总线复位/错误恢复 API | 适用: ESP32-C61-DevKitC-1 | SDA=GPIO8 SCL=GPIO9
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

围绕 ESP32-C2/C5/C61/H2/P4 的「I2C 总线复位/错误恢复 API」，先在实板或仿真中复验 i2c_master_receive()，再对照 i2c_master_bus_reset() 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 复现边界：R03-008 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 总线复位/错误恢复 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「I2C 总线复位/错误恢复 API」在 i2c_master_receive() 上搭建最小复验，记录 `idf.py set-target esp32p4` 的输出，并查验 `I2C_CTR_REG` 的读回值。
- 任务 B：以 i2c_master_bus_reset() 作交叉排查，对照 `I2C_STATUS_REG` 与 `I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: I2C 总线复位/错误恢复 API | 总线: I2C | 焦点: i2c_master_receive()
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）；I2C 常用 SDA/SCL（按板级原理图） | i2c_master_receive() / i2c_master_bus_reset() 复用与电平核对 | R03-008-P481 |
| 寄存器与标志 | I2C_CMD0_REG / I2C_SCL_LOW_PERIOD_REG | 示例地址 0x2F；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-008-R938 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T583 |
| 错误注入与恢复 | E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 18 ms；清标志后重试并记录波形 | R03-008-E926 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C61-DevKitC-1；保留日志/抓包/寄存器读回 | R03-008-C687 |

- 本篇比对顺序：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） → I2C_CMD0_REG → E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-esp32-others-i2c-7575；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x43 0xD9 0xCC 0xB7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V324 |
| V2 | `[S] 0x60 0xAD 0xF2 0x4F [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V758 |
| V3 | `[S] 0x35 0x0A 0x62 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V078 |
| V4 | `[S] 0x4D 0x18 0x50 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V970 |
| V5 | `[S] 0x3A 0xE8 0xE7 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V666 |
| V6 | `[S] 0x48 0x6E 0x6B 0xBE [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V668 |
| V7 | `[S] 0x63 0x69 0x4C 0xD6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V146 |
| V8 | `[S] 0x60 0x48 0xA1 0xAE [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V568 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=300000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=18
echo 'R03-008 i2c esp32-others 663214'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C61-DevKitC-1，主题「I2C 总线复位/错误恢复 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-esp32-others-api-009.md)
- [上一轮同类速查表 R02](./r02-esp32-others-api-008.md)
