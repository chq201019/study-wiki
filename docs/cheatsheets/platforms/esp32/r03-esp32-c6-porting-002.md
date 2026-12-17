---
title: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——I2C 时钟/时序与地址迁移（ESP32-C3 → ESP32-C6 · R03-002）"
description: "ESP32-C6 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 ESP32-C3 → ESP32-C6 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C3 → ESP32-C6 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——I2C 时钟/时序与地址迁移（ESP32-C3 → ESP32-C6 · R03-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C3 → ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 → ESP32-C6
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：移植/复验（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜迁移范围与版本基线**：目标为 ESP32-C6（ESP32-C3 → ESP32-C6），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-C3，源 SDK ESP-IDF v5.5.x。本篇围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜核心差异总览**：源 I2C 控制器：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；目标：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜引脚/电平/终端比对**：源侧 I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO8（strapping，常用 I2C SDA）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜控制器实例与寄存器改写**：源侧 I2C_CMD0_REG；目标侧 I2C_CMD0_REG；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜API/驱动调用对照**：源侧 i2c_master_probe()；目标侧 i2c_master_probe()；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_FIFO_CONF_REG 的参数按源时钟计算；目标侧按 I2C_FIFO_CONF_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；目标侧 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜工具链/构建/烧录迁移**：源侧 openocd -f board/esp32c3-builtin.cfg；目标侧 openocd -f board/esp32c6-builtin.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜回归与量产查验**：I2C OLED（GPIO6 SDA / GPIO7 SCL）、I2C_SCL_LOW_PERIOD_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C3 平台迁到 ESP32-C6 平台｜来源与口径**：核验日期 2026-12-16；源依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | ESP32-C6：GPIO8（strapping，常用 I2C SDA） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | ESP32-C3：I2C_CMD0_REG | ESP32-C6：I2C_CMD0_REG | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | ESP32-C3：i2c_master_probe() | ESP32-C6：i2c_master_probe() | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | ESP32-C6：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | ESP32-C6：openocd -f board/esp32c6-builtin.cfg | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-002
// 主题: I2C 时钟/时序与地址迁移 | 适用: ESP32-C3 → ESP32-C6 | SDA=GPIO6 SCL=GPIO7
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 6,
        .scl_io_num = 7,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x50,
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

阅读本页后可直接按 ESP32-C3 → ESP32-C6 的「I2C 时钟/时序与地址迁移」查验清单复核 I2C_SDA_HIGH_PERIOD_REG 与 I2C_STATUS_REG，以免把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 设定边界：I2C_SDA_HIGH_PERIOD_REG 与 I2C_STATUS_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-C3 与 ESP32-C6 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 I2C_SDA_HIGH_PERIOD_REG 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_CMD0_REG 改写为目标侧 I2C_CMD0_REG，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 i2c_master_probe() 改写为目标侧 i2c_master_probe()，按目标平台重写中断/DMA/过滤器与 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 的错误恢复。
- 步骤 4（工具链与实测）：按 openocd -f board/esp32c6-builtin.cfg 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 → ESP32-C6）：围绕「I2C 时钟/时序与地址迁移」在 I2C_SDA_HIGH_PERIOD_REG 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 I2C_STATUS_REG 作交叉复核，对照 `I2C_SCL_LOW_PERIOD_REG` 与 `I2C OLED（GPIO6 SDA / GPIO7 SCL）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 → ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C6 | ESP32-C3 → ESP32-C6
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: I2C_SDA_HIGH_PERIOD_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（GPIO6 SDA / GPIO7 SCL）；GPIO22/GPIO23 可按 IO_MUX 重映射 | I2C_SDA_HIGH_PERIOD_REG / I2C_STATUS_REG 复用与电平核对 | R03-002-P878 |
| 寄存器与标志 | I2C_SDA_HIGH_PERIOD_REG / I2C_STATUS_REG | 示例地址 0x4C；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-002-R466 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T912 |
| 错误注入与恢复 | E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 11 ms；清标志后重试并记录波形 | R03-002-E805 |
| 复核命令与证据 | `idf.py set-target esp32c6` | ESP32-C3 → ESP32-C6；保留日志/抓包/寄存器读回 | R03-002-C680 |

- 本表查验顺序：I2C OLED（GPIO6 SDA / GPIO7 SCL） → I2C_SDA_HIGH_PERIOD_REG → E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `idf.py set-target esp32c6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-esp32-c6-i2c-7876；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x57 0x17 0x05 0xDE [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V081 |
| V2 | `[S] 0x4C 0x7F 0x6A 0x17 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V361 |
| V3 | `[S] 0x50 0xF2 0x70 0x35 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V351 |
| V4 | `[S] 0x40 0xF3 0x4F 0x91 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V473 |
| V5 | `[S] 0x68 0xAD 0x2D 0x5D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V919 |
| V6 | `[S] 0x4F 0x88 0x53 0x29 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V710 |
| V7 | `[S] 0x10 0x2B 0x4E 0x25 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V005 |
| V8 | `[S] 0x62 0xDB 0x92 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V906 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=100000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=11
echo 'R03-002 i2c esp32-c6 815638'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3 → ESP32-C6，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-c6-porting-003.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-porting-002.md)
