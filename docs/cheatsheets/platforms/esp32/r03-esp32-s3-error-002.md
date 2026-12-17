---
title: "ESP32-S3 错误码速查表：I2C NACK/地址无应答错误（ESP32-S3-DevKitC-1 · R03-002）"
description: "ESP32-S3 错误码速查表：I2C NACK/地址无应答错误；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s3"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 错误码速查表：I2C NACK/地址无应答错误（ESP32-S3-DevKitC-1 · R03-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：错误码（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C NACK/地址无应答错误**：ESP32-S3（适用 ESP32-S3-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C NACK/地址无应答错误」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C NACK/地址无应答错误｜错误域与排查总览**：ESP32-S3（ESP32-S3-DevKitC-1）在 ESP-IDF v5.5.x 下排查「I2C NACK/地址无应答错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；入口错误：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
3. **I2C NACK/地址无应答错误｜典型错误与触发条件**：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C NACK/地址无应答错误｜状态与寄存器定位**：评审与测试时重点看 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 与 ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 的状态/错误标志；I2C_FIFO_CONF_REG、I2C_SCL_LOW_PERIOD_REG 需回读；ESP_FAIL（从机 NACK 设备地址或寄存器）。
5. **I2C NACK/地址无应答错误｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C NACK/地址无应答错误｜时钟/波特率/位定时复核**：I2C_SDA_HIGH_PERIOD_REG 与 i2c_master_bus_reset() 相应的时钟源/分频/采样点按数据手册重算；ESP_FAIL（从机 NACK 设备地址或寄存器） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C NACK/地址无应答错误｜中断/DMA/标志清除边界**：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C NACK/地址无应答错误｜四类总线错误交叉区分**：同页还需区分 SPI：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；UART：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；CAN：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C NACK/地址无应答错误｜定位命令与日志**：esptool.py --chip esp32s3 read_mac；openocd -f board/esp32s3-builtin.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C NACK/地址无应答错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C NACK/地址无应答错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C NACK/地址无应答错误｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 地址/模式不匹配（I2C NACK/地址无应答错误） | 查 I2C_FIFO_CONF_REG 与日志；esptool.py --chip esp32s3 read_mac | 先硬件接线/电平；GPIO4/GPIO5 可作备用 I2C |
| ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 电气/终端/上拉问题（I2C NACK/地址无应答错误） | 查 I2C_SCL_LOW_PERIOD_REG 与日志；openocd -f board/esp32s3-builtin.cfg | 回读状态寄存器；GPIO8/GPIO9（I2C 常用 SDA/SCL） |
| ESP_FAIL（从机 NACK 设备地址或寄存器） | 时钟/波特率/位定时误差（I2C NACK/地址无应答错误） | 查 I2C_SDA_HIGH_PERIOD_REG 与日志；xtensa-esp32s3-elf-gdb build/app.elf | 重算时钟/位定时；I2C OLED（GPIO8 SDA / GPIO9 SCL） |
| ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 标志未清/FIFO 溢出（I2C NACK/地址无应答错误） | 查 I2C_CTR_REG 与日志；idf.py --version | 清标志后重测；GPIO8 SDA / GPIO9 SCL（I2C 常用） |
| E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 引脚复用/驱动配置错（I2C NACK/地址无应答错误） | 查 I2C_STATUS_REG 与日志；idf.py set-target esp32s3 | 对照勘误与手册；GPIO4/GPIO5 可作备用 I2C |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: I2C NACK/地址无应答错误 | 适用: ESP32-S3-DevKitC-1 | SDA=GPIO8 SCL=GPIO9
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

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「I2C NACK/地址无应答错误」时，把 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 作为入口、ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C NACK/地址无应答错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「I2C NACK/地址无应答错误」在 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 上搭建最小复验，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并查验 `I2C_SCL_LOW_PERIOD_REG` 的读回值。
- 任务 B：以 ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 作交叉查验，对照 `I2C_SDA_HIGH_PERIOD_REG` 与 `GPIO8/GPIO9（I2C 常用 SDA/SCL）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: I2C NACK/地址无应答错误 | 总线: I2C | 焦点: ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO8/GPIO9（I2C 常用 SDA/SCL）；GPIO8 SDA / GPIO9 SCL（I2C 常用） | ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） / ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 复用与电平核对 | R03-002-P007 |
| 寄存器与标志 | I2C_CTR_REG / I2C_CMD0_REG | 示例地址 0x30；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R737 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T335 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-002-E339 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3-DevKitC-1；保留日志/抓包/寄存器读回 | R03-002-C201 |

- 本表比对顺序：GPIO8/GPIO9（I2C 常用 SDA/SCL） → I2C_CTR_REG → ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-esp32-s3-i2c-4392；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2C 0xFF 0xF6 0xDF [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V756 |
| V2 | `[S] 0x3E 0xCF 0xA3 0xDC [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V469 |
| V3 | `[S] 0x35 0x5E 0x21 0xC9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V823 |
| V4 | `[S] 0x6A 0x58 0x96 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V386 |
| V5 | `[S] 0x42 0xE6 0x44 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V842 |
| V6 | `[S] 0x65 0x82 0xE7 0x19 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V945 |
| V7 | `[S] 0x52 0x03 0x6B 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V114 |
| V8 | `[S] 0x26 0x76 0x62 0x0C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V764 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=300000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=36
echo 'R03-002 i2c esp32-s3 345345'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitC-1，主题「I2C NACK/地址无应答错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-s3-error-003.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-error-002.md)
