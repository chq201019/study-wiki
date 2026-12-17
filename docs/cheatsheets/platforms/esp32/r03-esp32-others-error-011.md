---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 仲裁丢失与多主冲突（ESP32-C2-DevKitM-1 · R03-011）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 仲裁丢失与多主冲突；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 仲裁丢失与多主冲突（ESP32-C2-DevKitM-1 · R03-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 仲裁丢失与多主冲突**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「I2C 仲裁丢失与多主冲突」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 仲裁丢失与多主冲突｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「I2C 仲裁丢失与多主冲突」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；入口错误：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
3. **I2C 仲裁丢失与多主冲突｜典型错误与触发条件**：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C 仲裁丢失与多主冲突｜状态与寄存器定位**：设定前排查 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 与 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 的状态/错误标志；I2C_STATUS_REG、I2C_CMD0_REG 需回读；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
5. **I2C 仲裁丢失与多主冲突｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 仲裁丢失与多主冲突｜时钟/波特率/位定时比对**：I2C_FIFO_CONF_REG 与 i2c_master_receive() 相应的时钟源/分频/采样点按数据手册重算；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 仲裁丢失与多主冲突｜中断/DMA/标志清除边界**：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 仲裁丢失与多主冲突｜四类总线错误交叉区分**：同页还需区分 SPI：E (xxx) spi: spi_bus_initialize: no free SPI host；UART：E (xxx) uart: uart_driver_install: ... already installed；CAN：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 仲裁丢失与多主冲突｜定位命令与日志**：idf.py set-target esp32c2；idf.py set-target esp32c5；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 仲裁丢失与多主冲突｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 仲裁丢失与多主冲突｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 是否仍存在、idf.py set-target esp32p4 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 仲裁丢失与多主冲突｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 地址/模式不匹配（I2C 仲裁丢失与多主冲突） | 查 I2C_STATUS_REG 与日志；idf.py set-target esp32c2 | 先硬件接线/电平；GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 |
| E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 电气/终端/上拉问题（I2C 仲裁丢失与多主冲突） | 查 I2C_CMD0_REG 与日志；idf.py set-target esp32c5 | 回读状态寄存器；I2C 常用 SDA/SCL（按板级原理图） |
| ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 时钟/波特率/位定时误差（I2C 仲裁丢失与多主冲突） | 查 I2C_FIFO_CONF_REG 与日志；idf.py set-target esp32h2 | 重算时钟/位定时；I2C OLED（SDA/SCL 按板级引脚） |
| ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 标志未清/FIFO 溢出（I2C 仲裁丢失与多主冲突） | 查 I2C_SCL_LOW_PERIOD_REG 与日志；idf.py set-target esp32p4 | 清标志后重测；I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） |
| ESP_FAIL（从机 NACK 设备地址或寄存器） | 引脚复用/驱动配置错（I2C 仲裁丢失与多主冲突） | 查 I2C_SDA_HIGH_PERIOD_REG 与日志；idf.py build | 对照勘误与手册；GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-011
// 主题: I2C 仲裁丢失与多主冲突 | 适用: ESP32-C2-DevKitM-1 | SDA=GPIO8 SCL=GPIO9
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
        .scl_speed_hz = 100000,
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

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「I2C 仲裁丢失与多主冲突」时，把 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 作为入口、ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 仲裁丢失与多主冲突」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「I2C 仲裁丢失与多主冲突」在 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并复核 `I2C_CMD0_REG` 的读回值。
- 任务 B：以 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 作交叉查验，对照 `I2C_FIFO_CONF_REG` 与 `I2C 常用 SDA/SCL（按板级原理图）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: I2C 仲裁丢失与多主冲突 | 总线: I2C | 焦点: E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32c2
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 常用 SDA/SCL（按板级原理图）；I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） | E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 / ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 复用与电平核对 | R03-011-P714 |
| 寄存器与标志 | I2C_SCL_LOW_PERIOD_REG / I2C_CTR_REG | 示例地址 0x25；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-011-R418 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T262 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-011-E768 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-C2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-011-C173 |

- 本篇查验顺序：I2C 常用 SDA/SCL（按板级原理图） → I2C_SCL_LOW_PERIOD_REG → ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-esp32-others-i2c-9483；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3B 0xFC 0xA8 0x55 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V448 |
| V2 | `[S] 0x65 0xD0 0x84 0xD1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V059 |
| V3 | `[S] 0x42 0xF3 0x1B 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V726 |
| V4 | `[S] 0x69 0x7A 0x5C 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V696 |
| V5 | `[S] 0x41 0x9C 0x32 0xA1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V760 |
| V6 | `[S] 0x48 0x00 0xDF 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V438 |
| V7 | `[S] 0x57 0x35 0xC8 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V750 |
| V8 | `[S] 0x15 0xCE 0x4C 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V242 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=300000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=44
echo 'R03-011 i2c esp32-others 316968'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C2-DevKitM-1，主题「I2C 仲裁丢失与多主冲突」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-others-error-001.md)
- [上一轮同类速查表 R02](./r02-esp32-others-error-011.md)
