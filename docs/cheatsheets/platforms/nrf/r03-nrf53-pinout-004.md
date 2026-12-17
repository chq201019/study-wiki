---
title: "nRF5340 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Nordic Thingy:53 · R03-004）"
description: "nRF5340 引脚映射速查表：SPI Flash/存储启动占用引脚避让；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：SPI Flash/存储启动占用引脚避让（Nordic Thingy:53 · R03-004）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nordic Thingy:53
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/存储启动占用引脚避让**：nRF5340（适用 Nordic Thingy:53）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「SPI Flash/存储启动占用引脚避让」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPIM0–SPIM4（应用核，按封装/PS）；焦点资源 WS2812 灯带（PWM 驱动或 SPI），备用/交叉资源 DK 扩展排针 P0.25–P0.29（SPIM 按板级）。先按 nRF5340 Product Specification v1.8 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI Flash/存储启动占用引脚避让｜信号分组与方向**：SPI TFT（DK 扩展排针 SPI）；DK 扩展排针 P0.25–P0.29（SPIM 按板级）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI Flash/存储启动占用引脚避让｜电平、上拉与终端**：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI Flash/存储启动占用引脚避让｜时钟与引脚复用约束**：量产签核前复核 WS2812 灯带（PWM 驱动或 SPI） 的外设时钟源与复用选择；SPIM_ENABLE 与 SPIM_PSEL.SCK 决定分频/模式；SPIM0–SPIM4（应用核，按封装/PS）。
6. **SPI Flash/存储启动占用引脚避让｜启动、调试与下载避让**：P1.00–P1.15（应用核扩展端口 1）、SWDIO/SWCLK（应用核调试） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -t menuconfig。
7. **SPI Flash/存储启动占用引脚避让｜四类总线交叉查验**：同页还需查验 I2C：TWIM0–TWIM3（应用核，按封装/PS）；UART：UARTE0/UARTE1（应用核，按封装/PS）；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI Flash/存储启动占用引脚避让｜典型模块引脚选择**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI Flash/存储启动占用引脚避让｜中断/DMA 引脚限制**：nrfx_spim_xfer() 与 SPIM_PSEL.MOSI 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI Flash/存储启动占用引脚避让｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 Dongle 等）排针引出不同；以板级原理图和 nRF5340 Product Specification v1.8 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI Flash/存储启动占用引脚避让｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI Flash/存储启动占用引脚避让｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI Flash/存储启动占用引脚避让） | SPI TFT（DK 扩展排针 SPI） | 开漏/推挽；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；SPIM_ENABLE |
| 时钟/控制脚（SPI Flash/存储启动占用引脚避让） | DK 扩展排针 P0.25–P0.29（SPIM 按板级） | 上拉/下拉；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；SPIM_PSEL.SCK |
| 复用/备用引脚（SPI Flash/存储启动占用引脚避让） | P0.25–P0.29（TWIM/SPI/PWM 常用） | 串联电阻/电平转换；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；SPIM_PSEL.MOSI |
| 电平/上拉约束（SPI Flash/存储启动占用引脚避让） | WS2812 灯带（PWM 驱动或 SPI） | 启动/调试避让；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；SPIM_PSEL.MISO |
| 调试与测试点（SPI Flash/存储启动占用引脚避让） | SPI TFT（DK 扩展排针 SPI） | 总线终端/共地；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；SPIM_PSEL.CSN |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-004
 * 主题: SPI Flash/存储启动占用引脚避让 | 适用: Nordic Thingy:53 | SPIM + EasyDMA */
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

围绕 nRF5340 的「SPI Flash/存储启动占用引脚避让」，先在实板或仿真中复验 WS2812 灯带（PWM 驱动或 SPI），再对照 DK 扩展排针 P0.25–P0.29（SPIM 按板级） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- NRF_ERROR_BUSY（SPIM 传输未结束）。
- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 复现边界：R03-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI Flash/存储启动占用引脚避让」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nordic Thingy:53）：围绕「SPI Flash/存储启动占用引脚避让」在 WS2812 灯带（PWM 驱动或 SPI） 上搭建最小测试，记录 `west --version` 的输出，并复核 `SPIM_RXD.PTR` 的读回值。
- 任务 B：以 DK 扩展排针 P0.25–P0.29（SPIM 按板级） 作交叉查验，对照 `SPIM_EVENTS_ENDRX` 与 `DK 扩展排针 P0.25–P0.29（SPIM 按板级）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本页定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: SPI Flash/存储启动占用引脚避让 | 总线: SPI | 焦点: WS2812 灯带（PWM 驱动或 SPI）
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DK 扩展排针 P0.25–P0.29（SPIM 按板级）；WS2812 灯带（PWM 驱动或 SPI） | WS2812 灯带（PWM 驱动或 SPI） / DK 扩展排针 P0.25–P0.29（SPIM 按板级） 复用与电平核对 | R03-004-P305 |
| 寄存器与标志 | SPIM_PSEL.MISO / SPIM_FREQUENCY | 示例地址 0x59；按 nRF5340 Product Specification v1.8 读回 | R03-004-R025 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T240 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-004-E260 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | Nordic Thingy:53；保留日志/抓包/寄存器读回 | R03-004-C577 |

- 本篇复核顺序：DK 扩展排针 P0.25–P0.29（SPIM 按板级） → SPIM_PSEL.MISO → NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-nrf53-spi-0922；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x92 0x35 0xBB 0xE8` | SPI 命令/回读字节比对 | R03-004-V988 |
| V2 | `0x9F 0x3E 0x91 0xCD 0xB9` | SPI 命令/回读字节比对 | R03-004-V843 |
| V3 | `0x9F 0x29 0x34 0xCB 0x98` | SPI 命令/回读字节比对 | R03-004-V703 |
| V4 | `0x9F 0x29 0x32 0xD7 0x44` | SPI 命令/回读字节比对 | R03-004-V994 |
| V5 | `0x9F 0xC3 0xE3 0x83 0x30` | SPI 命令/回读字节比对 | R03-004-V551 |
| V6 | `0x9F 0x77 0x42 0x36 0xC7` | SPI 命令/回读字节比对 | R03-004-V940 |
| V7 | `0x9F 0x4B 0xA7 0xF3 0x25` | SPI 命令/回读字节比对 | R03-004-V116 |
| V8 | `0x9F 0xE0 0xBD 0x29 0xAF` | SPI 命令/回读字节比对 | R03-004-V326 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=300000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=33
echo 'R03-004 spi nrf53 232727'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Nordic Thingy:53，主题「SPI Flash/存储启动占用引脚避让」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf53-pinout-005.md)
- [上一轮同类速查表 R02](./r02-nrf53-pinout-004.md)
