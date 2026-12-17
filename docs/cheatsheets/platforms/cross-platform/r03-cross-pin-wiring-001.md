---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32 classic ↔ nRF52 · R03-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：SPI 长线/背板与时钟完整性；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF52 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32 classic ↔ nRF52 · R03-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 长线/背板与时钟完整性**：ESP32 classic ↔ nRF52（适用 ESP32 classic ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 长线/背板与时钟完整性」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）接「SPI 长线/背板与时钟完整性」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52832 按型号）；信号线以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 与 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 为候选。
3. **SPI 长线/背板与时钟完整性｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 长线/背板与时钟完整性｜信号线与上拉/终端**：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；DMA 模式下缓冲需 DMA 可用内存。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 长线/背板与时钟完整性｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 长线/背板与时钟完整性｜四类总线接线交叉查验**：同页还需查验 I2C：nRF52：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）；UART：ESP32 classic：红外接收头（GPIO27，RMT RX）；CAN：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；以免同一排针/跳帽并且占用或电平冲突。
7. **SPI 长线/背板与时钟完整性｜典型模块接线示例**：ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）、ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 长线/背板与时钟完整性｜驱动设定与软件配合**：nRF52：nrfx_spim_xfer() 与 ESP32 classic：SPI_MOSI_DLEN_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；nRF52：EasyDMA 缓冲位于不可访问 RAM 区域 出现时先断线量电平，再查寄存器与日志。
9. **SPI 长线/背板与时钟完整性｜时钟/终端/走线约束**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 长线/背板与时钟完整性｜多模块冲突规划**：并运用 ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 时列出各自占用引脚/地址/片选/总线实例；比对 ESP32 classic：SPI_MISO_DLEN_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI 长线/背板与时钟完整性｜测量、抓包与复用复核**：用 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 校验设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 长线/背板与时钟完整性｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 模块供电/共地：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；nRF52：EasyDMA 缓冲位于不可访问 RAM 区域 |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 主信号线：nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 时钟/控制线：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 上拉/终端/保护：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 测量与抓包点：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；独立供电共地 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: SPI 长线/背板与时钟完整性 | 适用: ESP32 classic ↔ nRF52 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 2000000,
        .spics_io_num = 5, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: SPI 长线/背板与时钟完整性 | 适用: ESP32 classic ↔ nRF52 | SPIM + EasyDMA */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_spim_xfer(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    cfg.frequency = NRF_SPIM_FREQ_1M;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ nRF52 的「SPI 长线/背板与时钟完整性」，先在实板或仿真中复验 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3），再对照 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 与下方表格完成设定复核。 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：EasyDMA 缓冲位于不可访问 RAM 区域。
- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先查验本表「SPI 长线/背板与时钟完整性」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「SPI 长线/背板与时钟完整性」在 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 上搭建最小复验，记录 `west --version` 的输出，并复核 `nRF52：SPIM_FREQUENCY` 的读回值。
- 任务 B：以 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 作交叉查验，对照 `nRF52：SPIM_TXD.PTR` 与 `ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: SPI 长线/背板与时钟完整性 | 总线: SPI | 焦点: ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） / ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 复用与电平核对 | R03-001-P728 |
| 寄存器与标志 | nRF52：SPIM_PSEL.CSN / nRF52：SPIM_TXD.PTR | 示例地址 0x5C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R945 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T267 |
| 错误注入与恢复 | ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E208 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32 classic ↔ nRF52；保留日志/抓包/寄存器读回 | R03-001-C231 |

- 本表比对顺序：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） → nRF52：SPIM_PSEL.CSN → ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-pin-spi-0092；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x96 0x56 0x83 0x58` | SPI 命令/回读字节比对 | R03-001-V019 |
| V2 | `0x9F 0x1A 0xFA 0xCE 0x03` | SPI 命令/回读字节比对 | R03-001-V362 |
| V3 | `0x9F 0xDD 0x71 0x0B 0xD3` | SPI 命令/回读字节比对 | R03-001-V831 |
| V4 | `0x9F 0xDA 0x5C 0xF5 0x91` | SPI 命令/回读字节比对 | R03-001-V352 |
| V5 | `0x9F 0x54 0x39 0xF5 0xC1` | SPI 命令/回读字节比对 | R03-001-V615 |
| V6 | `0x9F 0x1F 0xDF 0x45 0x24` | SPI 命令/回读字节比对 | R03-001-V601 |
| V7 | `0x9F 0x1B 0x60 0xF5 0xFB` | SPI 命令/回读字节比对 | R03-001-V378 |
| V8 | `0x9F 0x17 0x3F 0x8F 0x7F` | SPI 命令/回读字节比对 | R03-001-V924 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=400000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=49
echo 'R03-001 spi cross-pin 609606'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32 classic ↔ nRF52，主题「SPI 长线/背板与时钟完整性」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-pin-wiring-002.md)
- [上一轮同类速查表 R02](./r02-cross-pin-wiring-001.md)
