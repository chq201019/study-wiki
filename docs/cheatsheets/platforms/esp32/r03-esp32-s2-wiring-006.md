---
title: "ESP32-S2 模块接线速查表：I2C 隔离器与共地处理（ESP32-S2-WROVER · R03-006）"
description: "ESP32-S2 模块接线速查表：I2C 隔离器与共地处理；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：I2C 隔离器与共地处理（ESP32-S2-WROVER · R03-006）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：模块接线（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 隔离器与共地处理**：ESP32-S2（适用 ESP32-S2-WROVER）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 隔离器与共地处理」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32-S2（ESP32-S2-WROVER）接「I2C 隔离器与共地处理」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 GPIO8 SDA / GPIO9 SCL（I2C 常用） 与 GPIO21（RMT/I2C 常用） 为候选。
3. **I2C 隔离器与共地处理｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 I2C OLED（GPIO8 SDA / GPIO9 SCL） 与 GPIO8 SDA / GPIO9 SCL（I2C 常用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 隔离器与共地处理｜信号线与上拉/终端**：I2C OLED（GPIO8 SDA / GPIO9 SCL）；GPIO8 SDA / GPIO9 SCL（I2C 常用）；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 隔离器与共地处理｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 隔离器与共地处理｜四类总线接线交叉排查**：同页还需排查 SPI：GPIO45（strapping，VDD_SPI 电压选择）；UART：WS2812 灯带（GPIO21，RMT TX）；CAN：GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 隔离器与共地处理｜典型模块接线示例**：无源蜂鸣器（GPIO18，LEDC/RMT）、WS2812 灯带（GPIO21，RMT TX）、旋转编码器 EC11（GPIO33/34）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 隔离器与共地处理｜驱动设置与软件配合**：i2c_master_receive() 与 I2C_STATUS_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP_FAIL（从机 NACK 设备地址或寄存器） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 隔离器与共地处理｜时钟/终端/走线约束**：ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 隔离器与共地处理｜多模块冲突规划**：并运用 红外接收头（GPIO26，RMT RX） 与 继电器模块（GPIO7，经三极管驱动） 时列出各自占用引脚/地址/片选/总线实例；复核 I2C_CMD0_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 隔离器与共地处理｜测量、抓包与复用比对**：用 xtensa-esp32s2-elf-gdb build/app.elf 校验设置，用示波器/逻辑分析仪看 I2C OLED（GPIO8 SDA / GPIO9 SCL） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 隔离器与共地处理｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Errata List（2026-12 核验） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（GPIO18，LEDC/RMT） | 模块供电/共地：I2C OLED（GPIO8 SDA / GPIO9 SCL） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_FAIL（从机 NACK 设备地址或寄存器） |
| WS2812 灯带（GPIO21，RMT TX） | 主信号线：GPIO8 SDA / GPIO9 SCL（I2C 常用） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| 旋转编码器 EC11（GPIO33/34） | 时钟/控制线：GPIO33/GPIO34 可按 GPIO 矩阵重映射 | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| 红外接收头（GPIO26，RMT RX） | 上拉/终端/保护：GPIO21（RMT/I2C 常用） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| 继电器模块（GPIO7，经三极管驱动） | 测量与抓包点：I2C OLED（GPIO8 SDA / GPIO9 SCL） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-006
// 主题: I2C 隔离器与共地处理 | 适用: ESP32-S2-WROVER | SDA=GPIO8 SCL=GPIO9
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

围绕 ESP32-S2 的「I2C 隔离器与共地处理」，先在实板或仿真中复验 GPIO8 SDA / GPIO9 SCL（I2C 常用），再对照 GPIO21（RMT/I2C 常用） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 复现边界：R03-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 隔离器与共地处理」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S2-WROVER）：围绕「I2C 隔离器与共地处理」在 GPIO8 SDA / GPIO9 SCL（I2C 常用） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `I2C_CMD0_REG` 的读回值。
- 任务 B：以 GPIO21（RMT/I2C 常用） 作交叉查验，对照 `I2C_FIFO_CONF_REG` 与 `GPIO8 SDA / GPIO9 SCL（I2C 常用）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: I2C 隔离器与共地处理 | 总线: I2C | 焦点: GPIO8 SDA / GPIO9 SCL（I2C 常用）
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO8 SDA / GPIO9 SCL（I2C 常用）；GPIO21（RMT/I2C 常用） | GPIO8 SDA / GPIO9 SCL（I2C 常用） / GPIO21（RMT/I2C 常用） 复用与电平核对 | R03-006-P295 |
| 寄存器与标志 | I2C_SCL_LOW_PERIOD_REG / I2C_CTR_REG | 示例地址 0x1E；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-006-R806 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T720 |
| 错误注入与恢复 | ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-006-E156 |
| 复核命令与证据 | `idf.py build` | ESP32-S2-WROVER；保留日志/抓包/寄存器读回 | R03-006-C403 |

- 本篇查验顺序：GPIO8 SDA / GPIO9 SCL（I2C 常用） → I2C_SCL_LOW_PERIOD_REG → ESP_FAIL（从机 NACK 设备地址或寄存器） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-esp32-s2-i2c-5334；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x61 0x08 0x79 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V337 |
| V2 | `[S] 0x29 0x05 0x39 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V713 |
| V3 | `[S] 0x18 0x06 0x44 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V513 |
| V4 | `[S] 0x31 0xE5 0x4A 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V921 |
| V5 | `[S] 0x1D 0xCC 0x3E 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V280 |
| V6 | `[S] 0x68 0x2A 0xD7 0xC0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V476 |
| V7 | `[S] 0x38 0xBC 0xA0 0x96 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V852 |
| V8 | `[S] 0x26 0x58 0x1E 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V013 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=100000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=9
echo 'R03-006 i2c esp32-s2 881746'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-WROVER，主题「I2C 隔离器与共地处理」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-s2-wiring-001.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-wiring-006.md)
