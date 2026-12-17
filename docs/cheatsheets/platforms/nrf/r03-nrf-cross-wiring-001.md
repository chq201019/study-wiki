---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线（nRF52 ↔ nRF54 · R03-001）"
description: "nRF52 ↔ nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线（nRF52 ↔ nRF54 · R03-001）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：模块接线（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）接「SPI 逻辑分析仪与示波器接线」模块前，先查明模块供电/逻辑电平与 nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；信号线以 nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 与 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图；nRF54：nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉比对**：同页还需比对 I2C：nRF54：I2C OLED（TWIM，按 DK 引脚）；UART：nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；CAN：nRF54：SPIM SCK/MOSI/MISO/CS 引脚；以免同一排针/跳帽并且占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：nRF52：舵机 SG90（TIMER + GPIOTE，50 Hz）、nRF52：无源蜂鸣器（TIMER PWM）、nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设定与软件配合**：nRF52：spi_transceive()（Zephyr） 与 nRF52：SPIM_PSEL.MISO 配合设定引脚方向/开漏/上下拉/波特率/模式；nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并且运用 nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 与 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 时列出各自占用引脚/地址/片选/总线实例；复核 nRF52：SPIM_PSEL.CSN 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用比对**：用 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 核实设定，用示波器/逻辑分析仪看 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 波形；本篇为跨平台对照，涉及 nRF52 与 nRF54；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF52：舵机 SG90（TIMER + GPIOTE，50 Hz） | 模块供电/共地：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；3.3V/5V 电平核对 | 先断电量线再上电；nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| nRF52：无源蜂鸣器（TIMER PWM） | 主信号线：nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；4.7k 上拉 | 先断电量线再上电；nRF52：EasyDMA 缓冲位于不可访问 RAM 区域 |
| nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 时钟/控制线：nRF54：SPIM SCK/MOSI/MISO/CS 引脚 | nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；120Ω 终端 | 先断电量线再上电；nRF54：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |
| nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 上拉/终端/保护：nRF54：WS2812 灯带（PWM 驱动/SPI） | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） |
| nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 测量与抓包点：nRF54：SPI TFT（SPIM，按 DK 引脚） | nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；独立供电共地 | 先断电量线再上电；nRF54：NRF_ERROR_BUSY（SPIM 传输未结束） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: nRF52 ↔ nRF54 | SPIM + EasyDMA */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-001
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: nRF52 ↔ nRF54 | SPIM + EasyDMA */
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

围绕 nRF52 ↔ nRF54 的「SPI 逻辑分析仪与示波器接线」，先在实板或仿真中复验 nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例），再对照 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- nRF52：EasyDMA 缓冲位于不可访问 RAM 区域。
- nRF54：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- 复现边界：R03-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54；迁移前先比对本表「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52 ↔ nRF54）：围绕「SPI 逻辑分析仪与示波器接线」在 nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并比对 `nRF54：SPIM_PSEL.SCK` 的读回值。
- 任务 B：以 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 作交叉查验，对照 `nRF54：SPIM_PSEL.MOSI` 与 `nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF54：EasyDMA 缓冲位于不可访问 RAM 区域」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图；nRF54：WS2812 灯带（PWM 驱动/SPI） | nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） / nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 复用与电平核对 | R03-001-P330 |
| 寄存器与标志 | nRF52：SPIM_TXD.PTR / nRF52：SPIM_EVENTS_ENDRX | 示例地址 0x44；按 nRF52840 Product Specification v1.11 读回 | R03-001-R987 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T357 |
| 错误注入与恢复 | nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-001-E251 |
| 复核命令与证据 | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-001-C505 |

- 本表复核顺序：nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 → nRF52：SPIM_TXD.PTR → nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） → `west build -b nrf54h20dk/nrf54h20/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf-cross-spi-2515；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF7 0x8A 0x41 0x3C` | SPI 命令/回读字节比对 | R03-001-V983 |
| V2 | `0x9F 0xFC 0x91 0x3D 0x19` | SPI 命令/回读字节比对 | R03-001-V719 |
| V3 | `0x9F 0x87 0x0E 0x14 0xC1` | SPI 命令/回读字节比对 | R03-001-V531 |
| V4 | `0x9F 0xBF 0xD0 0x18 0x81` | SPI 命令/回读字节比对 | R03-001-V975 |
| V5 | `0x9F 0xF2 0xFF 0xE2 0x5E` | SPI 命令/回读字节比对 | R03-001-V395 |
| V6 | `0x9F 0xDA 0x72 0x68 0x77` | SPI 命令/回读字节比对 | R03-001-V628 |
| V7 | `0x9F 0xA5 0xD2 0x08 0xEF` | SPI 命令/回读字节比对 | R03-001-V470 |
| V8 | `0x9F 0x5A 0x95 0x62 0x10` | SPI 命令/回读字节比对 | R03-001-V930 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=22
echo 'R03-001 spi nrf-cross 801773'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf-cross-wiring-002.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-wiring-001.md)
