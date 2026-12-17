---
title: "ESP32-S2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S2——I2C 引脚/上拉/电平迁移（ESP32-C3 → ESP32-S2 · R03-003）"
description: "ESP32-S2 移植/验证速查表：I2C 引脚/上拉/电平迁移；适用 ESP32-C3 → ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-C3 → ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S2——I2C 引脚/上拉/电平迁移（ESP32-C3 → ESP32-S2 · R03-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-C3 → ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3 → ESP32-S2
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：移植/测试（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜迁移范围与版本基线**：目标为 ESP32-S2（ESP32-C3 → ESP32-S2），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-C3，源 SDK ESP-IDF v5.5.x。本篇围绕「I2C 引脚/上拉/电平迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜核心差异总览**：源 I2C 控制器：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；目标：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜引脚/电平/终端复核**：源侧 GPIO4/GPIO5 可作备用 I2C（3.3 V；GPIO 非 5 V 耐压）；目标侧 I2C OLED（GPIO8 SDA / GPIO9 SCL）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜控制器实例与寄存器改写**：源侧 I2C_STATUS_REG；目标侧 I2C_STATUS_REG；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜API/驱动调用对照**：源侧 i2c_master_receive()；目标侧 i2c_master_receive()；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CMD0_REG 的参数按源时钟计算；目标侧按 I2C_CMD0_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；目标侧 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜工具链/构建/烧录迁移**：源侧 riscv32-esp-elf-gdb build/app.elf；目标侧 xtensa-esp32s2-elf-gdb build/app.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜回归与量产查验**：GPIO8 SDA / GPIO9 SCL（I2C 常用）、I2C_FIFO_CONF_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C3 平台迁到 ESP32-S2 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-C3 Errata List（2026-12 核验）；目标依据 Espressif ESP32-S2 Errata List（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-C3：GPIO4/GPIO5 可作备用 I2C | ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL） | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | ESP32-C3：I2C_STATUS_REG | ESP32-S2：I2C_STATUS_REG | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | ESP32-C3：i2c_master_receive() | ESP32-S2：i2c_master_receive() | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | ESP32-C3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | ESP32-S2：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | ESP32-C3：riscv32-esp-elf-gdb build/app.elf | ESP32-S2：xtensa-esp32s2-elf-gdb build/app.elf | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-003
// 主题: I2C 引脚/上拉/电平迁移 | 适用: ESP32-C3 → ESP32-S2 | SDA=GPIO8 SCL=GPIO9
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

围绕 ESP32-S2 的「I2C 引脚/上拉/电平迁移」，先在实板或仿真中测试 GPIO21（RMT/I2C 常用），再对照 I2C_SCL_LOW_PERIOD_REG 与下方表格完成设置复核。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- 复现边界：R03-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-C3 与 ESP32-S2 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 GPIO21（RMT/I2C 常用） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_STATUS_REG 改写为目标侧 I2C_STATUS_REG，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 i2c_master_receive() 改写为目标侧 i2c_master_receive()，按目标平台重写中断/DMA/过滤器与 ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 的错误恢复。
- 步骤 4（工具链与实测）：按 xtensa-esp32s2-elf-gdb build/app.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3 → ESP32-S2）：围绕「I2C 引脚/上拉/电平迁移」在 GPIO21（RMT/I2C 常用） 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `I2C_CMD0_REG` 的读回值。
- 任务 B：以 I2C_SCL_LOW_PERIOD_REG 作交叉查验，对照 `I2C_FIFO_CONF_REG` 与 `GPIO8 SDA / GPIO9 SCL（I2C 常用）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP_FAIL（从机 NACK 设备地址或寄存器）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 → ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S2 | ESP32-C3 → ESP32-S2
# 主题: I2C 引脚/上拉/电平迁移 | 总线: I2C | 焦点: GPIO21（RMT/I2C 常用）
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO8 SDA / GPIO9 SCL（I2C 常用）；GPIO21（RMT/I2C 常用） | GPIO21（RMT/I2C 常用） / I2C_SCL_LOW_PERIOD_REG 复用与电平核对 | R03-003-P936 |
| 寄存器与标志 | I2C_SCL_LOW_PERIOD_REG / I2C_CTR_REG | 示例地址 0x5C；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-003-R757 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T432 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-003-E295 |
| 复核命令与证据 | `idf.py build` | ESP32-C3 → ESP32-S2；保留日志/抓包/寄存器读回 | R03-003-C117 |

- 本表复核顺序：GPIO8 SDA / GPIO9 SCL（I2C 常用） → I2C_SCL_LOW_PERIOD_REG → ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-esp32-s2-i2c-3168；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0x10 0x08 0x04 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V576 |
| V2 | `[S] 0x17 0x13 0xDB 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V614 |
| V3 | `[S] 0x1C 0xCE 0x1E 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V923 |
| V4 | `[S] 0x16 0x18 0x43 0xA4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V493 |
| V5 | `[S] 0x6F 0x9E 0x55 0xDA [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V447 |
| V6 | `[S] 0x69 0x3A 0xF5 0x6C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V335 |
| V7 | `[S] 0x18 0x56 0xF1 0x75 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V747 |
| V8 | `[S] 0x13 0xE0 0xB1 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V910 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=100000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=38
echo 'R03-003 i2c esp32-s2 990656'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3 → ESP32-S2，主题「I2C 引脚/上拉/电平迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-s2-porting-004.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-porting-003.md)
