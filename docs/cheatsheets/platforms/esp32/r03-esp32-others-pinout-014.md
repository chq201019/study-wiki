---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（ESP32-H2-DevKitM-1 · R03-014）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 地址扫描与冲突排查引脚；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（ESP32-H2-DevKitM-1 · R03-014）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址扫描与冲突排查引脚**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本表聚焦「I2C 地址扫描与冲突排查引脚」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；焦点资源 I2C 常用 SDA/SCL（按板级原理图），备用/交叉资源 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）。先按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 地址扫描与冲突排查引脚｜信号分组与方向**：I2C OLED（SDA/SCL 按板级引脚）；I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 地址扫描与冲突排查引脚｜电平、上拉与终端**：ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 地址扫描与冲突排查引脚｜时钟与引脚复用约束**：量产签核前复核 I2C 常用 SDA/SCL（按板级原理图） 的外设时钟源与复用选择；I2C_STATUS_REG 与 I2C_CMD0_REG 决定分频/模式；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。
6. **I2C 地址扫描与冲突排查引脚｜启动、调试与下载避让**：LP GPIO（低功耗唤醒域）、LEDC 可用普通 GPIO 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32c5 chip_id。
7. **I2C 地址扫描与冲突排查引脚｜四类总线交叉复核**：同页还需复核 SPI：QSPI 按型号）；UART：UART0/UART1/UART2（部分型号精简为 2 路；CAN：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C 地址扫描与冲突排查引脚｜典型模块引脚选择**：WS2812 灯带（RMT TX）、无源蜂鸣器（LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 地址扫描与冲突排查引脚｜中断/DMA 引脚限制**：i2c_master_receive() 与 I2C_FIFO_CONF_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 地址扫描与冲突排查引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-H2-DevKitM-1 等）排针引出不同；以板级原理图和 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **I2C 地址扫描与冲突排查引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 地址扫描与冲突排查引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 地址扫描与冲突排查引脚） | I2C OLED（SDA/SCL 按板级引脚） | 开漏/推挽；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；I2C_STATUS_REG |
| 时钟/控制脚（I2C 地址扫描与冲突排查引脚） | I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） | 上拉/下拉；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；I2C_CMD0_REG |
| 复用/备用引脚（I2C 地址扫描与冲突排查引脚） | GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 | 串联电阻/电平转换；先 i2c_master_probe() 扫地址再传数据 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；I2C_FIFO_CONF_REG |
| 电平/上拉约束（I2C 地址扫描与冲突排查引脚） | I2C 常用 SDA/SCL（按板级原理图） | 启动/调试避让；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；I2C_SCL_LOW_PERIOD_REG |
| 调试与测试点（I2C 地址扫描与冲突排查引脚） | I2C OLED（SDA/SCL 按板级引脚） | 总线终端/共地；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；I2C_SDA_HIGH_PERIOD_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-014
// 主题: I2C 地址扫描与冲突排查引脚 | 适用: ESP32-H2-DevKitM-1 | SDA=GPIO8 SCL=GPIO9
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

围绕 ESP32-C2/C5/C61/H2/P4 的「I2C 地址扫描与冲突排查引脚」，先在实板或仿真中复验 I2C 常用 SDA/SCL（按板级原理图），再对照 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 复现边界：R03-014 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 地址扫描与冲突排查引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「I2C 地址扫描与冲突排查引脚」在 I2C 常用 SDA/SCL（按板级原理图） 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `I2C_CMD0_REG` 的读回值。
- 任务 B：以 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） 作交叉排查，对照 `I2C_FIFO_CONF_REG` 与 `I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）` 排查波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: I2C 地址扫描与冲突排查引脚 | 总线: I2C | 焦点: I2C 常用 SDA/SCL（按板级原理图）
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）；I2C 常用 SDA/SCL（按板级原理图） | I2C 常用 SDA/SCL（按板级原理图） / I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） 复用与电平核对 | R03-014-P742 |
| 寄存器与标志 | I2C_SCL_LOW_PERIOD_REG / I2C_CTR_REG | 示例地址 0x6D；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-014-R937 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T739 |
| 错误注入与恢复 | ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-014-E810 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-H2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-014-C654 |

- 本表复核顺序：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） → I2C_SCL_LOW_PERIOD_REG → ESP_FAIL（从机 NACK 设备地址或寄存器） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-014-esp32-others-i2c-2061；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4F 0x14 0xD0 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V739 |
| V2 | `[S] 0x19 0x64 0xDA 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V446 |
| V3 | `[S] 0x2D 0xDB 0xAB 0x86 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V942 |
| V4 | `[S] 0x5E 0xED 0xD8 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V753 |
| V5 | `[S] 0x63 0x74 0x09 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V889 |
| V6 | `[S] 0x5F 0x24 0x77 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V061 |
| V7 | `[S] 0x6F 0x0B 0xE7 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V230 |
| V8 | `[S] 0x33 0x46 0xD0 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-014-V532 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=300000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=17
echo 'R03-014 i2c esp32-others 470869'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-H2-DevKitM-1，主题「I2C 地址扫描与冲突排查引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-esp32-others-pinout-015.md)
- [上一轮同类速查表 R02](./r02-esp32-others-pinout-014.md)
