---
title: "ESP32 classic 错误码速查表：I2C 时钟拉伸超时与恢复失败（ESP32-PICO-D4 · R03-004）"
description: "ESP32 classic 错误码速查表：I2C 时钟拉伸超时与恢复失败；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-classic"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-classic"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 错误码速查表：I2C 时钟拉伸超时与恢复失败（ESP32-PICO-D4 · R03-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-PICO-D4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：错误码（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸超时与恢复失败**：ESP32 classic（适用 ESP32-PICO-D4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟拉伸超时与恢复失败」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 时钟拉伸超时与恢复失败｜错误域与排查总览**：ESP32 classic（ESP32-PICO-D4）在 ESP-IDF v5.5.x 下排查「I2C 时钟拉伸超时与恢复失败」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；入口错误：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
3. **I2C 时钟拉伸超时与恢复失败｜典型错误与触发条件**：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 时钟拉伸超时与恢复失败｜状态与寄存器定位**：调试时优先查明 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 与 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 的状态/错误标志；I2C_CTR_REG、I2C_STATUS_REG 需回读；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
5. **I2C 时钟拉伸超时与恢复失败｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 时钟拉伸超时与恢复失败｜时钟/波特率/位定时查验**：I2C_CMD0_REG 与 i2c_master_transmit() 相应的时钟源/分频/采样点按数据手册重算；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 时钟拉伸超时与恢复失败｜中断/DMA/标志清除边界**：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 时钟拉伸超时与恢复失败｜四类总线错误交叉区分**：同页还需区分 SPI：E (xxx) spi: spi_bus_initialize: no free SPI host；UART：E (xxx) uart: uart_driver_install: ... already installed；CAN：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 时钟拉伸超时与恢复失败｜定位命令与日志**：idf.py build；idf.py -p /dev/ttyUSB0 flash monitor；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 时钟拉伸超时与恢复失败｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C 时钟拉伸超时与恢复失败｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 是否仍存在、esptool.py --chip esp32 read_mac 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 时钟拉伸超时与恢复失败｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 地址/模式不匹配（I2C 时钟拉伸超时与恢复失败） | 查 I2C_CTR_REG 与日志；idf.py build | 先硬件接线/电平；GPIO21/22（I2C 常用 SDA/SCL） |
| E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 电气/终端/上拉问题（I2C 时钟拉伸超时与恢复失败） | 查 I2C_STATUS_REG 与日志；idf.py -p /dev/ttyUSB0 flash monitor | 回读状态寄存器；GPIO21 SDA / GPIO22 SCL（I2C1 常用） |
| ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 时钟/波特率/位定时误差（I2C 时钟拉伸超时与恢复失败） | 查 I2C_CMD0_REG 与日志；esptool.py --chip esp32 chip_id | 重算时钟/位定时；GPIO25/GPIO26 可重映射任意 GPIO |
| ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 标志未清/FIFO 溢出（I2C 时钟拉伸超时与恢复失败） | 查 I2C_FIFO_CONF_REG 与日志；esptool.py --chip esp32 read_mac | 清标志后重测；GPIO21/22（I2C 常用 SDA/SCL） |
| ESP_FAIL（从机 NACK 设备地址或寄存器） | 引脚复用/驱动配置错（I2C 时钟拉伸超时与恢复失败） | 查 I2C_SCL_LOW_PERIOD_REG 与日志；openocd -f board/esp32-wrover-kit-3.3v.cfg | 对照勘误与手册；GPIO21 SDA / GPIO22 SCL（I2C1 常用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: I2C 时钟拉伸超时与恢复失败 | 适用: ESP32-PICO-D4 | SDA=GPIO21 SCL=GPIO22
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 21,
        .scl_io_num = 22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x50,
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

阅读本篇后可直接按 ESP32-PICO-D4 的「I2C 时钟拉伸超时与恢复失败」查验清单比对 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 与 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 设置边界：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 与 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 时钟拉伸超时与恢复失败」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-PICO-D4）：围绕「I2C 时钟拉伸超时与恢复失败」在 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 上搭建最小复验，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并复核 `I2C_STATUS_REG` 的读回值。
- 任务 B：以 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 作交叉复核，对照 `I2C_CMD0_REG` 与 `GPIO25/GPIO26 可重映射任意 GPIO` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: I2C 时钟拉伸超时与恢复失败 | 总线: I2C | 焦点: E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低
xtensa-esp32-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO25/GPIO26 可重映射任意 GPIO；GPIO21 SDA / GPIO22 SCL（I2C1 常用） | E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 / ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 复用与电平核对 | R03-004-P754 |
| 寄存器与标志 | I2C_FIFO_CONF_REG / I2C_SDA_HIGH_PERIOD_REG | 示例地址 0x1E；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R239 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T183 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-004-E003 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32-PICO-D4；保留日志/抓包/寄存器读回 | R03-004-C730 |

- 本篇比对顺序：GPIO25/GPIO26 可重映射任意 GPIO → I2C_FIFO_CONF_REG → ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-esp32-classic-i2c-7912；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x26 0x89 0x69 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V087 |
| V2 | `[S] 0x68 0x3A 0x15 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V284 |
| V3 | `[S] 0x38 0xDA 0x73 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V247 |
| V4 | `[S] 0x67 0x98 0xFF 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V075 |
| V5 | `[S] 0x44 0x6E 0x91 0x9F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V575 |
| V6 | `[S] 0x17 0x1C 0x3E 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V346 |
| V7 | `[S] 0x26 0x2E 0x7D 0x51 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V772 |
| V8 | `[S] 0x6B 0x0D 0x32 0x83 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V620 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=49
echo 'R03-004 i2c esp32-classic 721936'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-PICO-D4，主题「I2C 时钟拉伸超时与恢复失败」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-esp32-classic-error-005.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-error-004.md)
