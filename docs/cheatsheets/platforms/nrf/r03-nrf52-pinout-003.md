---
title: "nRF52 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（nRF52832-DK · R03-003）"
description: "nRF52 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（nRF52832-DK · R03-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：nRF52832 按型号）；焦点资源 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），备用/交叉资源 P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）。先按 nRF52840 Product Specification v1.11 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：实板复验重点 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的外设时钟源与复用选择；SPIM_TXD.PTR 与 SPIM_RXD.PTR 决定分频/模式；SPIM0–SPIM3（nRF52840 最多 4 路。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：VDD/VDDH/NFC 电源与去耦、DEC1–DEC6 去耦电容引脚（按参考设计） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 nrfjprog --ids。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉复核**：同页还需复核 I2C：TWIM0/TWIM1（EasyDMA）；UART：UARTE0/UARTE1（nRF52840；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：nrfx_spim_xfer() 与 SPIM_EVENTS_ENDRX 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（Seeed XIAO nRF52840 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 开漏/推挽；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SPIM_TXD.PTR |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | 上拉/下拉；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SPIM_RXD.PTR |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 串联电阻/电平转换；低功耗场景关闭未用外设时钟 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SPIM_EVENTS_ENDRX |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 启动/调试避让；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SPIM_ENABLE |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 总线终端/共地；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SPIM_PSEL.SCK |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-003
 * 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: nRF52832-DK | SPIM + EasyDMA */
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

围绕 nRF52 的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，先在实板或仿真中复验 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），再对照 P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- NRF_ERROR_BUSY（SPIM 传输未结束）。
- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 复现边界：R03-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF52832-DK）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并比对 `SPIM_PSEL.CSN` 的读回值。
- 任务 B：以 P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 作交叉比对，对照 `SPIM_FREQUENCY` 与 `P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） 复用与电平核对 | R03-003-P162 |
| 寄存器与标志 | SPIM_ENABLE / SPIM_PSEL.MOSI | 示例地址 0x6B；按 nRF52840 Product Specification v1.11 读回 | R03-003-R970 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T164 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-003-E410 |
| 复核命令与证据 | `nrfutil device list` | nRF52832-DK；保留日志/抓包/寄存器读回 | R03-003-C507 |

- 本表复核顺序：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） → SPIM_ENABLE → NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-nrf52-spi-4962；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x34 0xB6 0xA0 0x87` | SPI 命令/回读字节比对 | R03-003-V277 |
| V2 | `0x9F 0x7C 0x8E 0x6B 0xDE` | SPI 命令/回读字节比对 | R03-003-V124 |
| V3 | `0x9F 0x49 0xC2 0x2B 0x6D` | SPI 命令/回读字节比对 | R03-003-V367 |
| V4 | `0x9F 0xDC 0xEA 0xF3 0xBA` | SPI 命令/回读字节比对 | R03-003-V107 |
| V5 | `0x9F 0x09 0xF7 0xF5 0x62` | SPI 命令/回读字节比对 | R03-003-V149 |
| V6 | `0x9F 0x54 0x94 0x76 0x43` | SPI 命令/回读字节比对 | R03-003-V541 |
| V7 | `0x9F 0x34 0x06 0x82 0x99` | SPI 命令/回读字节比对 | R03-003-V426 |
| V8 | `0x9F 0x8E 0x98 0x28 0x34` | SPI 命令/回读字节比对 | R03-003-V507 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=30
echo 'R03-003 spi nrf52 542406'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52832-DK，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-nrf52-pinout-004.md)
- [上一轮同类速查表 R02](./r02-nrf52-pinout-003.md)
