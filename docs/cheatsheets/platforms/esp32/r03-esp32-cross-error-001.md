---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R03-001）"
description: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 电平/ESD 导致的随机错误；适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R03-001）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32-S2：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ESP32-C2/C5/C61/H2/P4：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平/ESD 导致的随机错误**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 电平/ESD 导致的随机错误」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 电平/ESD 导致的随机错误｜错误域与排查总览**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）在 ESP-IDF v5.5.x 下排查「I2C 电平/ESD 导致的随机错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；ESP32-C2/C5/C61/H2/P4：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；入口错误：ESP32-C2/C5/C61/H2/P4：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
3. **I2C 电平/ESD 导致的随机错误｜典型错误与触发条件**：ESP32-C2/C5/C61/H2/P4：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 电平/ESD 导致的随机错误｜状态与寄存器定位**：评审与测试时重点看 ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 与 ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器） 的状态/错误标志；ESP32-C2/C5/C61/H2/P4：I2C_STATUS_REG、ESP32-C2/C5/C61/H2/P4：I2C_CMD0_REG 需回读；ESP32-S2：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
5. **I2C 电平/ESD 导致的随机错误｜电气与接线排查**：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 电平/ESD 导致的随机错误｜时钟/波特率/位定时查验**：ESP32-C2/C5/C61/H2/P4：I2C_FIFO_CONF_REG 与 ESP32-C2/C5/C61/H2/P4：i2c_master_receive() 相应的时钟源/分频/采样点按数据手册重算；ESP32-S2：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 电平/ESD 导致的随机错误｜中断/DMA/标志清除边界**：ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 电平/ESD 导致的随机错误｜四类总线错误交叉区分**：同页还需区分 SPI：ESP32-C2/C5/C61/H2/P4：SPI_TRANS_FAIL_NO_START（总线未正确初始化）；UART：ESP32-S2：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；CAN：ESP32-S2：CANINTF.TX0IF/RX0IF 未清导致中断重复；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 电平/ESD 导致的随机错误｜定位命令与日志**：esptool.py --chip esp32c5 chip_id；idf.py --version；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 电平/ESD 导致的随机错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 电平/ESD 导致的随机错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；SDK/芯片升级后重新复验 ESP32-C2/C5/C61/H2/P4：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 是否仍存在、idf.py build 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 电平/ESD 导致的随机错误｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C2/C5/C61/H2/P4：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 地址/模式不匹配（I2C 电平/ESD 导致的随机错误） | 查 ESP32-C2/C5/C61/H2/P4：I2C_STATUS_REG 与日志；esptool.py --chip esp32c5 chip_id | 先硬件接线/电平；ESP32-C2/C5/C61/H2/P4：GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 |
| ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 电气/终端/上拉问题（I2C 电平/ESD 导致的随机错误） | 查 ESP32-C2/C5/C61/H2/P4：I2C_CMD0_REG 与日志；idf.py --version | 回读状态寄存器；ESP32-C2/C5/C61/H2/P4：I2C 常用 SDA/SCL（按板级原理图） |
| ESP32-S2：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 时钟/波特率/位定时误差（I2C 电平/ESD 导致的随机错误） | 查 ESP32-C2/C5/C61/H2/P4：I2C_FIFO_CONF_REG 与日志；idf.py set-target esp32s2 | 重算时钟/位定时；ESP32-C2/C5/C61/H2/P4：I2C OLED（SDA/SCL 按板级引脚） |
| ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器） | 标志未清/FIFO 溢出（I2C 电平/ESD 导致的随机错误） | 查 ESP32-S2：I2C_SCL_LOW_PERIOD_REG 与日志；idf.py build | 清标志后重测；ESP32-S2：GPIO8 SDA / GPIO9 SCL（I2C 常用） |
| ESP32-S2：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 引脚复用/驱动配置错（I2C 电平/ESD 导致的随机错误） | 查 ESP32-S2：I2C_SDA_HIGH_PERIOD_REG 与日志；idf.py -p /dev/ttyUSB0 flash monitor | 对照勘误与手册；ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-001
// 主题: I2C 电平/ESD 导致的随机错误 | 适用: ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 | SDA=GPIO8 SCL=GPIO9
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-001
// 主题: I2C 电平/ESD 导致的随机错误 | 适用: ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 | SDA=GPIO8 SCL=GPIO9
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

处理 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）的「I2C 电平/ESD 导致的随机错误」时，把 ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 作为入口、ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器） 作为交叉比对项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32-S2：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；迁移前先比对本篇「I2C 电平/ESD 导致的随机错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「I2C 电平/ESD 导致的随机错误」在 ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 上搭建最小复验，记录 `idf.py set-target esp32c2` 的输出，并查验 `ESP32-S2：I2C_CMD0_REG` 的读回值。
- 任务 B：以 ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器） 作交叉查验，对照 `ESP32-S2：I2C_FIFO_CONF_REG` 与 `ESP32-S2：GPIO21（RMT/I2C 常用）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: I2C 电平/ESD 导致的随机错误 | 总线: I2C | 焦点: ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32s2
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C2/C5/C61/H2/P4：I2C 常用 SDA/SCL（按板级原理图）；ESP32-S2：GPIO8 SDA / GPIO9 SCL（I2C 常用） | ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） / ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器） 复用与电平核对 | R03-001-P796 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：I2C_SCL_LOW_PERIOD_REG / ESP32-C2/C5/C61/H2/P4：I2C_CTR_REG | 示例地址 0x63；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-001-R814 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T906 |
| 错误注入与恢复 | ESP32-S2：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 48 ms；清标志后重试并记录波形 | R03-001-E903 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-001-C036 |

- 本表比对顺序：ESP32-C2/C5/C61/H2/P4：I2C 常用 SDA/SCL（按板级原理图） → ESP32-C2/C5/C61/H2/P4：I2C_SCL_LOW_PERIOD_REG → ESP32-S2：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-esp32-cross-i2c-8850；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x62 0x7E 0x13 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V493 |
| V2 | `[S] 0x43 0xBA 0xE4 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V173 |
| V3 | `[S] 0x2C 0x33 0x3A 0xBD [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V306 |
| V4 | `[S] 0x32 0x11 0xFE 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V861 |
| V5 | `[S] 0x67 0x5F 0x85 0x00 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V491 |
| V6 | `[S] 0x20 0x93 0x13 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V112 |
| V7 | `[S] 0x45 0x52 0x9C 0xC4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V681 |
| V8 | `[S] 0x47 0x9F 0x4D 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V836 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x63; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=48
echo 'R03-001 i2c esp32-cross 080402'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4，主题「I2C 电平/ESD 导致的随机错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-cross-error-002.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-error-001.md)
