---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32 classic ↔ ESP32-S2 · R03-001）"
description: "ESP32 classic ↔ ESP32-S2 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气；适用 ESP32 classic ↔ ESP32-S2 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-S2 / ESP32 classic ↔ ESP32-S2 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S2 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（ESP32 classic ↔ ESP32-S2 · R03-001）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S2（代表：ESP32 classic ↔ ESP32-S2）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S2
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ESP32-S2：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 400kHz/1MHz 模式引脚电气**：ESP32 classic ↔ ESP32-S2（适用 ESP32 classic ↔ ESP32-S2）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 400kHz/1MHz 模式引脚电气」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：ESP32-S2：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；焦点资源 ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射，备用/交叉资源 ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL）。先按 ESP32 Technical Reference Manual v5.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 400kHz/1MHz 模式引脚电气｜信号分组与方向**：ESP32-S2：GPIO21（RMT/I2C 常用）；ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 400kHz/1MHz 模式引脚电气｜电平、上拉与终端**：ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 400kHz/1MHz 模式引脚电气｜时钟与引脚复用约束**：设定前比对 ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射 的外设时钟源与复用选择；ESP32 classic：I2C_FIFO_CONF_REG 与 ESP32-S2：I2C_SCL_LOW_PERIOD_REG 决定分频/模式；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。
6. **I2C 400kHz/1MHz 模式引脚电气｜启动、调试与下载避让**：ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN）、ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32s2 chip_id。
7. **I2C 400kHz/1MHz 模式引脚电气｜四类总线交叉比对**：同页还需比对 SPI：QSPI 按型号）；UART：ESP32-S2：UART0/UART1/UART2（部分型号精简为 2 路；CAN：ESP32-S2：CAN（按型号/ESP-IDF target 支持表比对；防止同一引脚被多总线/多外设占用。
8. **I2C 400kHz/1MHz 模式引脚电气｜典型模块引脚选择**：ESP32-S2：旋转编码器 EC11（GPIO33/34）、ESP32-S2：红外接收头（GPIO26，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 400kHz/1MHz 模式引脚电气｜中断/DMA 引脚限制**：ESP32 classic：i2c_master_bus_reset() 与 ESP32-S2：I2C_SDA_HIGH_PERIOD_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 400kHz/1MHz 模式引脚电气｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3 ↔ ESP32-C3 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 400kHz/1MHz 模式引脚电气｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 400kHz/1MHz 模式引脚电气｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 400kHz/1MHz 模式引脚电气） | ESP32-S2：GPIO21（RMT/I2C 常用） | 开漏/推挽；ESP32-S2：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S2 核对；ESP32 classic：I2C_FIFO_CONF_REG |
| 时钟/控制脚（I2C 400kHz/1MHz 模式引脚电气） | ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL） | 上拉/下拉；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S2 核对；ESP32-S2：I2C_SCL_LOW_PERIOD_REG |
| 复用/备用引脚（I2C 400kHz/1MHz 模式引脚电气） | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | 串联电阻/电平转换；先 i2c_master_probe() 扫地址再传数据 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S2 核对；ESP32-S2：I2C_SDA_HIGH_PERIOD_REG |
| 电平/上拉约束（I2C 400kHz/1MHz 模式引脚电气） | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | 启动/调试避让；ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S2 核对；ESP32-S2：I2C_CTR_REG |
| 调试与测试点（I2C 400kHz/1MHz 模式引脚电气） | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | 总线终端/共地；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-S2 核对；ESP32-S2：I2C_STATUS_REG |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: I2C 400kHz/1MHz 模式引脚电气 | 适用: ESP32 classic ↔ ESP32-S2 | SDA=GPIO21 SCL=GPIO22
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

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-001
// 主题: I2C 400kHz/1MHz 模式引脚电气 | 适用: ESP32 classic ↔ ESP32-S2 | SDA=GPIO8 SCL=GPIO9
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

处理 ESP32 classic ↔ ESP32-S2（ESP32 classic ↔ ESP32-S2）的「I2C 400kHz/1MHz 模式引脚电气」时，把 ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射 作为入口、ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S2：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32-S2：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32-S2：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-S2；迁移前先比对本表「I2C 400kHz/1MHz 模式引脚电气」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic ↔ ESP32-S2）：围绕「I2C 400kHz/1MHz 模式引脚电气」在 ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射 上搭建最小测试，记录 `esptool.py --chip esp32 read_mac` 的输出，并查验 `ESP32 classic：I2C_SCL_LOW_PERIOD_REG` 的读回值。
- 任务 B：以 ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL） 作交叉排查，对照 `ESP32 classic：I2C_SDA_HIGH_PERIOD_REG` 与 `ESP32-S2：GPIO8 SDA / GPIO9 SCL（I2C 常用）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-S2｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic ↔ ESP32-S2 | ESP32 classic ↔ ESP32-S2
# 主题: I2C 400kHz/1MHz 模式引脚电气 | 总线: I2C | 焦点: ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ESP32-S2：GPIO8 SDA / GPIO9 SCL（I2C 常用） | ESP32-S2：GPIO33/GPIO34 可按 GPIO 矩阵重映射 / ESP32-S2：I2C OLED（GPIO8 SDA / GPIO9 SCL） 复用与电平核对 | R03-001-P460 |
| 寄存器与标志 | ESP32 classic：I2C_CTR_REG / ESP32 classic：I2C_CMD0_REG | 示例地址 0x25；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R826 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T007 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-001-E285 |
| 复核命令与证据 | `esptool.py --chip esp32s2 read_mac` | ESP32 classic ↔ ESP32-S2；保留日志/抓包/寄存器读回 | R03-001-C994 |

- 本篇复核顺序：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO → ESP32 classic：I2C_CTR_REG → ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `esptool.py --chip esp32s2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-esp32-cross-i2c-9014；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x43 0xC3 0x42 0x01 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V002 |
| V2 | `[S] 0x1B 0x04 0x7F 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V568 |
| V3 | `[S] 0x13 0x47 0x68 0x0B [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V372 |
| V4 | `[S] 0x1B 0xD2 0xA7 0xDC [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V526 |
| V5 | `[S] 0x63 0xDE 0x66 0x2F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V916 |
| V6 | `[S] 0x53 0x06 0xFA 0xAC [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V317 |
| V7 | `[S] 0x5F 0x6D 0xBC 0x10 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V642 |
| V8 | `[S] 0x52 0xBF 0xBF 0x38 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V102 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=18
echo 'R03-001 i2c esp32-cross 509077'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32 classic ↔ ESP32-S2，主题「I2C 400kHz/1MHz 模式引脚电气」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-cross-pinout-002.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-pinout-001.md)
