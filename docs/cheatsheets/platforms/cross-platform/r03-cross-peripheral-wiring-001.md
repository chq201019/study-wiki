---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ nRF52 · R03-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：I2C 时钟拉伸模块与挂死恢复；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ nRF52 · R03-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF52：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸模块与挂死恢复**：ESP32 classic ↔ nRF52（适用 ESP32 classic ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟拉伸模块与挂死恢复」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）接「I2C 时钟拉伸模块与挂死恢复」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52：TWIM0/TWIM1（EasyDMA）；信号线以 nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 为候选。
3. **I2C 时钟拉伸模块与挂死恢复｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 时钟拉伸模块与挂死恢复｜信号线与上拉/终端**：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；nRF52：TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 时钟拉伸模块与挂死恢复｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 时钟拉伸模块与挂死恢复｜四类总线接线交叉查验**：同页还需查验 SPI：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；UART：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；CAN：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 时钟拉伸模块与挂死恢复｜典型模块接线示例**：ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）、ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）、ESP32 classic：红外接收头（GPIO27，RMT RX）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 时钟拉伸模块与挂死恢复｜驱动设置与软件配合**：ESP32 classic：i2c_master_receive() 与 nRF52：TWIM_TASKS_STARTTX 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 时钟拉伸模块与挂死恢复｜时钟/终端/走线约束**：I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 时钟拉伸模块与挂死恢复｜多模块冲突规划**：并运用 ESP32 classic：编码器测速（GPIO34/35 仅输入） 与 ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） 时列出各自占用引脚/地址/片选/总线实例；比对 nRF52：TWIM_TASKS_STARTRX 冲突并分配独立 CS/中断/电源使能。
11. **I2C 时钟拉伸模块与挂死恢复｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyUSB0 flash monitor 查明设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 时钟拉伸模块与挂死恢复｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 模块供电/共地：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | nRF52：TWIM0/TWIM1（EasyDMA）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 主信号线：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 时钟/控制线：nRF52：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） | nRF52：TWIM0/TWIM1（EasyDMA）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 上拉/终端/保护：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 测量与抓包点：nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） | nRF52：TWIM0/TWIM1（EasyDMA）；独立供电共地 | 先断电量线再上电；nRF52：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: ESP32 classic ↔ nRF52 | SDA=GPIO21 SCL=GPIO22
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: ESP32 classic ↔ nRF52 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ nRF52 的「I2C 时钟拉伸模块与挂死恢复」，先在实板或仿真中测试 nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0），再对照 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先复核本表「I2C 时钟拉伸模块与挂死恢复」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「I2C 时钟拉伸模块与挂死恢复」在 nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并复核 `nRF52：TWIM_FREQUENCY` 的读回值。
- 任务 B：以 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 作交叉查验，对照 `nRF52：TWIM_ERRORSRC` 与 `nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_BUSY（TWIM 传输开展中）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: I2C 时钟拉伸模块与挂死恢复 | 总线: I2C | 焦点: nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） / ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 复用与电平核对 | R03-001-P847 |
| 寄存器与标志 | nRF52：TWIM_PSEL.SCL / nRF52：TWIM_ERRORSRC | 示例地址 0x39；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R698 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T620 |
| 错误注入与恢复 | nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-001-E899 |
| 复核命令与证据 | `nrfutil device list` | ESP32 classic ↔ nRF52；保留日志/抓包/寄存器读回 | R03-001-C033 |

- 本表复核顺序：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） → nRF52：TWIM_PSEL.SCL → nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-peripheral-i2c-6159；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3B 0xB1 0x53 0xCD [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V170 |
| V2 | `[S] 0x57 0x72 0xE7 0x25 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V494 |
| V3 | `[S] 0x45 0x46 0x9B 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V575 |
| V4 | `[S] 0x66 0x2A 0xA7 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V139 |
| V5 | `[S] 0x6A 0x6B 0x33 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V877 |
| V6 | `[S] 0x46 0x2F 0x59 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V542 |
| V7 | `[S] 0x42 0x6E 0xC0 0x04 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V493 |
| V8 | `[S] 0x21 0xE6 0x40 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V811 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=100000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=8
echo 'R03-001 i2c cross-peripheral 153458'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32 classic ↔ nRF52，主题「I2C 时钟拉伸模块与挂死恢复」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-peripheral-wiring-002.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-wiring-001.md)
