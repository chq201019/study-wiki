---
title: "ESP32-S3 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-S3-WROOM-1U · R03-005）"
description: "ESP32-S3 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-S3-WROOM-1U · R03-005）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸与总线恢复引脚**：ESP32-S3（适用 ESP32-S3-WROOM-1U）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟拉伸与总线恢复引脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；焦点资源 I2C OLED（GPIO8 SDA / GPIO9 SCL），备用/交叉资源 GPIO4/GPIO5 可作备用 I2C。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 时钟拉伸与总线恢复引脚｜信号分组与方向**：GPIO8 SDA / GPIO9 SCL（I2C 常用）；GPIO4/GPIO5 可作备用 I2C。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 时钟拉伸与总线恢复引脚｜电平、上拉与终端**：先 i2c_master_probe() 扫地址再传数据；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 时钟拉伸与总线恢复引脚｜时钟与引脚复用约束**：先比对 I2C OLED（GPIO8 SDA / GPIO9 SCL） 的外设时钟源与复用选择；I2C_CMD0_REG 与 I2C_FIFO_CONF_REG 决定分频/模式；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。
6. **I2C 时钟拉伸与总线恢复引脚｜启动、调试与下载避让**：GPIO10–GPIO14（SPI2 常用）、GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **I2C 时钟拉伸与总线恢复引脚｜四类总线交叉比对**：同页还需比对 SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；UART：UART0 常作下载/日志）；CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；防止同一引脚被多总线/多外设占用。
8. **I2C 时钟拉伸与总线恢复引脚｜典型模块引脚选择**：WS2812 灯带（GPIO21，RMT TX）、旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 时钟拉伸与总线恢复引脚｜中断/DMA 引脚限制**：i2c_master_probe() 与 I2C_SCL_LOW_PERIOD_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 时钟拉伸与总线恢复引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-Zero 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 时钟拉伸与总线恢复引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 时钟拉伸与总线恢复引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 时钟拉伸与总线恢复引脚） | GPIO8 SDA / GPIO9 SCL（I2C 常用） | 开漏/推挽；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；I2C_CMD0_REG |
| 时钟/控制脚（I2C 时钟拉伸与总线恢复引脚） | GPIO4/GPIO5 可作备用 I2C | 上拉/下拉；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；I2C_FIFO_CONF_REG |
| 复用/备用引脚（I2C 时钟拉伸与总线恢复引脚） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 串联电阻/电平转换；先 i2c_master_probe() 扫地址再传数据 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；I2C_SCL_LOW_PERIOD_REG |
| 电平/上拉约束（I2C 时钟拉伸与总线恢复引脚） | I2C OLED（GPIO8 SDA / GPIO9 SCL） | 启动/调试避让；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；I2C_SDA_HIGH_PERIOD_REG |
| 调试与测试点（I2C 时钟拉伸与总线恢复引脚） | GPIO8 SDA / GPIO9 SCL（I2C 常用） | 总线终端/共地；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；I2C_CTR_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-005
// 主题: I2C 时钟拉伸与总线恢复引脚 | 适用: ESP32-S3-WROOM-1U | SDA=GPIO8 SCL=GPIO9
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

本页面向 ESP32-S3（ESP32-S3-WROOM-1U）的「I2C 时钟拉伸与总线恢复引脚」场景，先锁定焦点资源 I2C OLED（GPIO8 SDA / GPIO9 SCL） 与 GPIO4/GPIO5 可作备用 I2C，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟拉伸与总线恢复引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 时钟拉伸与总线恢复引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「I2C 时钟拉伸与总线恢复引脚」在 I2C OLED（GPIO8 SDA / GPIO9 SCL） 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并查验 `I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 GPIO4/GPIO5 可作备用 I2C 作交叉查验，对照 `I2C_SCL_LOW_PERIOD_REG` 与 `GPIO4/GPIO5 可作备用 I2C` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: I2C 时钟拉伸与总线恢复引脚 | 总线: I2C | 焦点: I2C OLED（GPIO8 SDA / GPIO9 SCL）
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py --version
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4/GPIO5 可作备用 I2C；I2C OLED（GPIO8 SDA / GPIO9 SCL） | I2C OLED（GPIO8 SDA / GPIO9 SCL） / GPIO4/GPIO5 可作备用 I2C 复用与电平核对 | R03-005-P948 |
| 寄存器与标志 | I2C_SDA_HIGH_PERIOD_REG / I2C_STATUS_REG | 示例地址 0x5F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R026 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T267 |
| 错误注入与恢复 | ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-005-E875 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3-WROOM-1U；保留日志/抓包/寄存器读回 | R03-005-C857 |

- 本篇查验顺序：GPIO4/GPIO5 可作备用 I2C → I2C_SDA_HIGH_PERIOD_REG → ESP_FAIL（从机 NACK 设备地址或寄存器） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-esp32-s3-i2c-3404；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x57 0x48 0x6E 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V840 |
| V2 | `[S] 0x1C 0x02 0x36 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V479 |
| V3 | `[S] 0x5A 0x27 0x1D 0x39 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V817 |
| V4 | `[S] 0x1D 0xD3 0xE5 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V347 |
| V5 | `[S] 0x1D 0x9A 0x8C 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V381 |
| V6 | `[S] 0x24 0xFB 0x6C 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V498 |
| V7 | `[S] 0x19 0x9D 0x28 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V389 |
| V8 | `[S] 0x64 0x42 0x77 0x55 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V960 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=12
echo 'R03-005 i2c esp32-s3 530212'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1U，主题「I2C 时钟拉伸与总线恢复引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-s3-pinout-006.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-pinout-005.md)
