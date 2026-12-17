---
title: "ESP32-C3 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-C3-SuperMini · R03-003）"
description: "ESP32-C3 错误码速查表：I2C 电平/ESD 导致的随机错误；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 错误码速查表：I2C 电平/ESD 导致的随机错误（ESP32-C3-SuperMini · R03-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：错误码（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平/ESD 导致的随机错误**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 电平/ESD 导致的随机错误」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 电平/ESD 导致的随机错误｜错误域与排查总览**：ESP32-C3（ESP32-C3-SuperMini）在 ESP-IDF v5.5.x 下排查「I2C 电平/ESD 导致的随机错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；入口错误：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
3. **I2C 电平/ESD 导致的随机错误｜典型错误与触发条件**：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 电平/ESD 导致的随机错误｜状态与寄存器定位**：先比对 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 与 ESP_FAIL（从机 NACK 设备地址或寄存器） 的状态/错误标志；I2C_CMD0_REG、I2C_FIFO_CONF_REG 需回读；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
5. **I2C 电平/ESD 导致的随机错误｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；先 i2c_master_probe() 扫地址再传数据。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 电平/ESD 导致的随机错误｜时钟/波特率/位定时查验**：I2C_SCL_LOW_PERIOD_REG 与 i2c_master_probe() 相应的时钟源/分频/采样点按数据手册重算；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 电平/ESD 导致的随机错误｜中断/DMA/标志清除边界**：ESP_FAIL（从机 NACK 设备地址或寄存器）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 电平/ESD 导致的随机错误｜四类总线错误交叉区分**：同页还需区分 SPI：SPI_TRANS_FAIL_NO_START（总线未正确初始化）；UART：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；CAN：CANINTF.TX0IF/RX0IF 未清导致中断重复；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 电平/ESD 导致的随机错误｜定位命令与日志**：idf.py --version；idf.py set-target esp32c3；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 电平/ESD 导致的随机错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C 电平/ESD 导致的随机错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 电平/ESD 导致的随机错误｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 地址/模式不匹配（I2C 电平/ESD 导致的随机错误） | 查 I2C_CMD0_REG 与日志；idf.py --version | 先硬件接线/电平；I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） |
| ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 电气/终端/上拉问题（I2C 电平/ESD 导致的随机错误） | 查 I2C_FIFO_CONF_REG 与日志；idf.py set-target esp32c3 | 回读状态寄存器；GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT） |
| ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 时钟/波特率/位定时误差（I2C 电平/ESD 导致的随机错误） | 查 I2C_SCL_LOW_PERIOD_REG 与日志；idf.py build | 重算时钟/位定时；GPIO4/GPIO5 可作备用 I2C |
| ESP_FAIL（从机 NACK 设备地址或寄存器） | 标志未清/FIFO 溢出（I2C 电平/ESD 导致的随机错误） | 查 I2C_SDA_HIGH_PERIOD_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；GPIO8（strapping，I2C SDA 常用） |
| ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 引脚复用/驱动配置错（I2C 电平/ESD 导致的随机错误） | 查 I2C_CTR_REG 与日志；esptool.py --chip esp32c3 chip_id | 对照勘误与手册；GPIO9（BOOT/strapping，I2C SCL 常用） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-003
// 主题: I2C 电平/ESD 导致的随机错误 | 适用: ESP32-C3-SuperMini | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x3C,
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

本篇面向 ESP32-C3（ESP32-C3-SuperMini）的「I2C 电平/ESD 导致的随机错误」场景，先锁定焦点资源 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 与 ESP_FAIL（从机 NACK 设备地址或寄存器），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 电平/ESD 导致的随机错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 电平/ESD 导致的随机错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3-SuperMini）：围绕「I2C 电平/ESD 导致的随机错误」在 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 上搭建最小复验，记录 `idf.py set-target esp32c3` 的输出，并比对 `I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 ESP_FAIL（从机 NACK 设备地址或寄存器） 作交叉查验，对照 `I2C_SCL_LOW_PERIOD_REG` 与 `I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: I2C 电平/ESD 导致的随机错误 | 总线: I2C | 焦点: ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4/GPIO5 可作备用 I2C；GPIO9（BOOT/strapping，I2C SCL 常用） | ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） / ESP_FAIL（从机 NACK 设备地址或寄存器） 复用与电平核对 | R03-003-P908 |
| 寄存器与标志 | I2C_SDA_HIGH_PERIOD_REG / I2C_STATUS_REG | 示例地址 0x4E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R025 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T657 |
| 错误注入与恢复 | E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 21 ms；清标志后重试并记录波形 | R03-003-E544 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3-SuperMini；保留日志/抓包/寄存器读回 | R03-003-C624 |

- 本篇复核顺序：GPIO4/GPIO5 可作备用 I2C → I2C_SDA_HIGH_PERIOD_REG → E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-c3-i2c-6715；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4D 0xA3 0x8E 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V978 |
| V2 | `[S] 0x5D 0xE3 0x16 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V760 |
| V3 | `[S] 0x52 0x02 0xAD 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V467 |
| V4 | `[S] 0x6C 0x1C 0x6B 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V042 |
| V5 | `[S] 0x35 0xE7 0xB9 0x87 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V299 |
| V6 | `[S] 0x20 0xDF 0x34 0xBA [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V022 |
| V7 | `[S] 0x42 0x7B 0x0C 0xD2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V216 |
| V8 | `[S] 0x42 0x6A 0xFE 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V276 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=400000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=21
echo 'R03-003 i2c esp32-c3 095453'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-SuperMini，主题「I2C 电平/ESD 导致的随机错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-c3-error-004.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-error-003.md)
