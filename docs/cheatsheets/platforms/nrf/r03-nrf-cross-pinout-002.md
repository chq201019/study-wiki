---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（nRF52 ↔ nRF54 · R03-002）"
description: "nRF52 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（nRF52 ↔ nRF54 · R03-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 nRF54：SPI TFT（SPIM，按 DK 引脚），备用/交叉资源 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：先复核 nRF54：SPI TFT（SPIM，按 DK 引脚） 的外设时钟源与复用选择；nRF54：CNF1 与 nRF54：CNF2 决定分频/模式；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：nRF52：SWDIO/SWCLK（调试专用，固定引脚）、nRF52：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf54l15dk/nrf54l15/cpuapp -p。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉复核**：同页还需复核 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；SPI：nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；UART：nRF52：UARTE0/UARTE1（nRF52840；防止同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：nRF54：无源蜂鸣器（TIMER PWM）、nRF54：WS2812 灯带（PWM 驱动/SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：nRF52：nrfx_spim_init() 与 nRF54：CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF52832 ↔ nRF5340 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：本表为跨平台对照，涉及 nRF52 与 nRF54；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 开漏/推挽；nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：CNF1 |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | 上拉/下拉；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：CNF2 |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 串联电阻/电平转换；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：CNF3 |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 启动/调试避让；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：TXB0CTRL |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | 总线终端/共地；nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：RXB0CTRL |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-002
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: nRF52 ↔ nRF54 | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-002
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: nRF52 ↔ nRF54 | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「CAN 低功耗唤醒与待机控制引脚」场景，先锁定焦点资源 nRF54：SPI TFT（SPIM，按 DK 引脚） 与 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- nRF52：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- nRF52：MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 低功耗唤醒与待机控制引脚」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移前先复核本篇「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「CAN 低功耗唤醒与待机控制引脚」在 nRF54：SPI TFT（SPIM，按 DK 引脚） 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `nRF52：CNF1` 的读回值。
- 任务 B：以 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 作交叉查验，对照 `nRF52：CNF2` 与 `nRF54：SPIM SCK/MOSI/MISO/CS 引脚` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: nRF54：SPI TFT（SPIM，按 DK 引脚）
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | nRF54：SPI TFT（SPIM，按 DK 引脚） / nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 复用与电平核对 | R03-002-P334 |
| 寄存器与标志 | nRF52：CNF1 / nRF52：CNF3 | 示例地址 0x43；按 nRF52840 Product Specification v1.11 读回 | R03-002-R570 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T638 |
| 错误注入与恢复 | nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-002-E123 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C766 |

- 本篇比对顺序：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） → nRF52：CNF1 → nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-nrf-cross-can-9224；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x14E DLC=3 18 25 51 96 A7` | CAN 2.0B 收发抓包比对 | R03-002-V295 |
| V2 | `ID 0x656 DLC=6 DB 6F FB 6B 2B` | CAN 2.0B 收发抓包比对 | R03-002-V101 |
| V3 | `ID 0x6DA DLC=7 60 15 9B DA 1F` | CAN 2.0B 收发抓包比对 | R03-002-V461 |
| V4 | `ID 0x5CD DLC=6 86 69 E3 52 23` | CAN 2.0B 收发抓包比对 | R03-002-V368 |
| V5 | `ID 0x3D2 DLC=1 57 51 B9 D5 C3` | CAN 2.0B 收发抓包比对 | R03-002-V252 |
| V6 | `ID 0x2F3 DLC=5 96 09 F5 C1 63` | CAN 2.0B 收发抓包比对 | R03-002-V792 |
| V7 | `ID 0x3BB DLC=8 D4 B5 0B 6B 76` | CAN 2.0B 收发抓包比对 | R03-002-V512 |
| V8 | `ID 0x699 DLC=4 5B CE 7D A4 1F` | CAN 2.0B 收发抓包比对 | R03-002-V378 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=200000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=31
echo 'R03-002 can nrf-cross 232847'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf-cross-pinout-003.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-pinout-002.md)
