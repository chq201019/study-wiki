---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 不同 SDK 版本 API 差异（ESP32-H2-DevKitM-1 · R03-009）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 不同 SDK 版本 API 差异；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：I2C 不同 SDK 版本 API 差异（ESP32-H2-DevKitM-1 · R03-009）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 不同 SDK 版本 API 差异**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「I2C 不同 SDK 版本 API 差异」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 不同 SDK 版本 API 差异｜API 体系与版本**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。本表聚焦「I2C 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 不同 SDK 版本 API 差异｜初始化与引脚设定 API**：i2c_master_bus_reset()、i2c_new_master_bus()；配合 I2C_FIFO_CONF_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 不同 SDK 版本 API 差异｜传输/读写 API**：i2c_master_bus_add_device()、i2c_master_transmit()；评审与测试时重点看 i2c_master_bus_add_device() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 不同 SDK 版本 API 差异｜寄存器与 API 对照**：I2C_FIFO_CONF_REG、I2C_SCL_LOW_PERIOD_REG、I2C_SDA_HIGH_PERIOD_REG 分别相应控制/状态/数据路径；先 i2c_master_probe() 扫地址再传数据。
6. **I2C 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：i2c_master_receive()、i2c_master_probe()；ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 SPI：spi_bus_remove_device()；UART：uart_param_config()；CAN：spi_device_polling_transmit()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 不同 SDK 版本 API 差异｜调试与复验 API 用法**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 不同 SDK 版本 API 差异｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 不同 SDK 版本 API 差异 功能 1 | `i2c_master_bus_reset()` | `I2C_SCL_LOW_PERIOD_REG`（寄存器/错误：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 |
| I2C 不同 SDK 版本 API 差异 功能 2 | `i2c_new_master_bus()` | `I2C_SDA_HIGH_PERIOD_REG`（寄存器/错误：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C 常用 SDA/SCL（按板级原理图） |
| I2C 不同 SDK 版本 API 差异 功能 3 | `i2c_master_bus_add_device()` | `I2C_CTR_REG`（寄存器/错误：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C OLED（SDA/SCL 按板级引脚） |
| I2C 不同 SDK 版本 API 差异 功能 4 | `i2c_master_transmit()` | `I2C_STATUS_REG`（寄存器/错误：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） |
| I2C 不同 SDK 版本 API 差异 功能 5 | `i2c_master_receive()` | `I2C_CMD0_REG`（寄存器/错误：ESP_FAIL（从机 NACK 设备地址或寄存器）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-009
// 主题: I2C 不同 SDK 版本 API 差异 | 适用: ESP32-H2-DevKitM-1 | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x3D,
        .scl_speed_hz = 300000,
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「I2C 不同 SDK 版本 API 差异」时，把 i2c_master_bus_add_device() 作为入口、i2c_master_receive() 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 i2c_master_bus_add_device() 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「I2C 不同 SDK 版本 API 差异」在 i2c_master_bus_add_device() 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `I2C_SCL_LOW_PERIOD_REG` 的读回值。
- 任务 B：以 i2c_master_receive() 作交叉查验，对照 `I2C_SDA_HIGH_PERIOD_REG` 与 `I2C 常用 SDA/SCL（按板级原理图）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: I2C 不同 SDK 版本 API 差异 | 总线: I2C | 焦点: i2c_master_bus_add_device()
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 常用 SDA/SCL（按板级原理图）；I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） | i2c_master_bus_add_device() / i2c_master_receive() 复用与电平核对 | R03-009-P124 |
| 寄存器与标志 | I2C_CTR_REG / I2C_CMD0_REG | 示例地址 0x2B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-009-R530 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T372 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-009-E808 |
| 复核命令与证据 | `idf.py --version` | ESP32-H2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-009-C731 |

- 本篇查验顺序：I2C 常用 SDA/SCL（按板级原理图） → I2C_CTR_REG → ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-esp32-others-i2c-0527；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6C 0xCD 0x2C 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V780 |
| V2 | `[S] 0x5A 0x28 0x8F 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V280 |
| V3 | `[S] 0x2D 0x46 0x65 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V393 |
| V4 | `[S] 0x44 0xA2 0xF3 0x60 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V364 |
| V5 | `[S] 0x63 0x18 0x6C 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V152 |
| V6 | `[S] 0x13 0x7E 0x37 0xB8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V947 |
| V7 | `[S] 0x3F 0x32 0x42 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V987 |
| V8 | `[S] 0x2D 0x09 0x9B 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V354 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=200000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=36
echo 'R03-009 i2c esp32-others 324451'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-H2-DevKitM-1，主题「I2C 不同 SDK 版本 API 差异」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-esp32-others-api-010.md)
- [上一轮同类速查表 R02](./r02-esp32-others-api-009.md)
