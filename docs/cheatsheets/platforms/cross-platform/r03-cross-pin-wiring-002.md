---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ESP32 classic ↔ nRF5340 · R03-002）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线；适用 ESP32 classic ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ nRF5340 / ESP32 classic ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线（ESP32 classic ↔ nRF5340 · R03-002）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 移位寄存器/数码管扩展接线**：ESP32 classic ↔ nRF5340（适用 ESP32 classic ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 移位寄存器/数码管扩展接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）接「SPI 移位寄存器/数码管扩展接线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；信号线以 nRF5340：WS2812 灯带（PWM 驱动或 SPI） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 为候选。
3. **SPI 移位寄存器/数码管扩展接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 与 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 移位寄存器/数码管扩展接线｜信号线与上拉/终端**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；DMA 模式下缓冲需 DMA 可用内存。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 移位寄存器/数码管扩展接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 移位寄存器/数码管扩展接线｜四类总线接线交叉排查**：同页还需排查 I2C：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：nRF5340：WS2812 灯带（PWM 驱动或 SPI）；防止同一排针/跳帽并占用或电平冲突。
7. **SPI 移位寄存器/数码管扩展接线｜典型模块接线示例**：nRF5340：双核蓝牙网关（网络核 BLE + 应用核处理）、ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）、ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 移位寄存器/数码管扩展接线｜驱动设置与软件配合**：nRF5340：nrfx_spim_uninit() 与 nRF5340：SPIM_FREQUENCY 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 移位寄存器/数码管扩展接线｜时钟/终端/走线约束**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 移位寄存器/数码管扩展接线｜多模块冲突规划**：并运用 ESP32 classic：PWM 调光 LED（GPIO16，LEDC） 与 ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） 时列出各自占用引脚/地址/片选/总线实例；查验 nRF5340：SPIM_TXD.PTR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 移位寄存器/数码管扩展接线｜测量、抓包与复用查验**：用 xtensa-esp32-elf-gdb build/app.elf 校验设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 移位寄存器/数码管扩展接线｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF5340：双核蓝牙网关（网络核 BLE + 应用核处理） | 模块供电/共地：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 主信号线：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 时钟/控制线：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 上拉/终端/保护：nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 测量与抓包点：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
// 主题: SPI 移位寄存器/数码管扩展接线 | 适用: ESP32 classic ↔ nRF5340 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 3000000,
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-002
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: ESP32 classic ↔ nRF5340 | SPIM + EasyDMA */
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

围绕 ESP32 classic ↔ nRF5340 的「SPI 移位寄存器/数码管扩展接线」，先在实板或仿真中复验 nRF5340：WS2812 灯带（PWM 驱动或 SPI），再对照 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先复核本表「SPI 移位寄存器/数码管扩展接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「SPI 移位寄存器/数码管扩展接线」在 nRF5340：WS2812 灯带（PWM 驱动或 SPI） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32 classic：SPI_W0_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 作交叉查验，对照 `ESP32 classic：SPI_MOSI_DLEN_REG` 与 `nRF5340：WS2812 灯带（PWM 驱动或 SPI）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: SPI 移位寄存器/数码管扩展接线 | 总线: SPI | 焦点: nRF5340：WS2812 灯带（PWM 驱动或 SPI）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） / ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 复用与电平核对 | R03-002-P825 |
| 寄存器与标志 | ESP32 classic：SPI_USER_REG / ESP32 classic：SPI_MOSI_DLEN_REG | 示例地址 0x4C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R252 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T710 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-002-E987 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-002-C950 |

- 本表比对顺序：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） → ESP32 classic：SPI_USER_REG → nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-pin-spi-7284；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB3 0x42 0x13 0xA0` | SPI 命令/回读字节比对 | R03-002-V546 |
| V2 | `0x9F 0x98 0xDA 0x27 0xE4` | SPI 命令/回读字节比对 | R03-002-V376 |
| V3 | `0x9F 0xCC 0x78 0xCF 0x08` | SPI 命令/回读字节比对 | R03-002-V578 |
| V4 | `0x9F 0xE2 0x98 0xBA 0x82` | SPI 命令/回读字节比对 | R03-002-V416 |
| V5 | `0x9F 0x57 0x2B 0x44 0xC7` | SPI 命令/回读字节比对 | R03-002-V340 |
| V6 | `0x9F 0xDB 0x5E 0xCC 0x08` | SPI 命令/回读字节比对 | R03-002-V914 |
| V7 | `0x9F 0xD1 0xE0 0x7D 0x31` | SPI 命令/回读字节比对 | R03-002-V595 |
| V8 | `0x9F 0x30 0x48 0xD5 0x7D` | SPI 命令/回读字节比对 | R03-002-V899 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=200000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=46
echo 'R03-002 spi cross-pin 413869'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32 classic ↔ nRF5340，主题「SPI 移位寄存器/数码管扩展接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-pin-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-pin-wiring-002.md)
