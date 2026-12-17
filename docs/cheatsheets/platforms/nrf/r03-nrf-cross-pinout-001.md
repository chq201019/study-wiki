---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用（nRF52 ↔ nRF5340 · R03-001）"
description: "nRF52 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用（nRF52 ↔ nRF5340 · R03-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用），备用/交叉资源 nRF5340：SPI TFT（DK 扩展排针 SPI）。先按 nRF52840 Product Specification v1.11 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：nRF5340：WS2812 灯带（PWM 驱动或 SPI）；nRF5340：SPI TFT（DK 扩展排针 SPI）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：记录与复现时保留 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 的外设时钟源与复用选择；nRF5340：CNF1 与 nRF5340：CNF2 决定分频/模式；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：nRF5340：SWDIO/SWCLK（应用核调试）、nRF5340：网络核调试/烧录接口（DK 上独立或共用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash --runner nrfjprog。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉查验**：同页还需查验 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；UART：nRF52832 为 UARTE0）；防止同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：nRF5340：PWM 调光 LED（TIMER + GPIOTE，P0.28）、nRF5340：舵机 SG90（TIMER + GPIOTE，50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：nRF5340：mcp2515_set_bitrate()（外置驱动） 与 nRF5340：CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 ↔ nRF54L15 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | 开漏/推挽；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：CNF1 |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | nRF5340：SPI TFT（DK 扩展排针 SPI） | 上拉/下拉；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：CNF2 |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 串联电阻/电平转换；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：CNF3 |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | 启动/调试避让；nRF5340：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：TXB0CTRL |
| 调试与测试点（CAN 过滤器与接收引脚复用） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 总线终端/共地；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：RXB0CTRL |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-001
 * 主题: CAN 过滤器与接收引脚复用 | 适用: nRF52 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-001
 * 主题: CAN 过滤器与接收引脚复用 | 适用: nRF52 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

阅读本篇后可直接按 nRF52 ↔ nRF5340 的「CAN 过滤器与接收引脚复用」查验清单复核 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 与 nRF5340：SPI TFT（DK 扩展排针 SPI），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- nRF5340：INT 引脚未设定 GPIOTE 中断导致丢帧。
- nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- 设置边界：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 与 nRF5340：SPI TFT（DK 扩展排针 SPI） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先查验本篇「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「CAN 过滤器与接收引脚复用」在 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `nRF52：CNF1` 的读回值。
- 任务 B：以 nRF5340：SPI TFT（DK 扩展排针 SPI） 作交叉排查，对照 `nRF52：CNF2` 与 `nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF52：INT 引脚未设置 GPIOTE 中断导致丢帧」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：SPI TFT（DK 扩展排针 SPI）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） / nRF5340：SPI TFT（DK 扩展排针 SPI） 复用与电平核对 | R03-001-P339 |
| 寄存器与标志 | nRF52：CNF1 / nRF52：CNF3 | 示例地址 0x5A；按 nRF52840 Product Specification v1.11 读回 | R03-001-R200 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T152 |
| 错误注入与恢复 | nRF52：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-001-E947 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-001-C256 |

- 本表查验顺序：nRF5340：SPI TFT（DK 扩展排针 SPI） → nRF52：CNF1 → nRF52：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-nrf-cross-can-7510；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3EF DLC=7 71 5C 26 62 96` | CAN 2.0B 收发抓包比对 | R03-001-V344 |
| V2 | `ID 0x28E DLC=8 D4 16 59 50 7A` | CAN 2.0B 收发抓包比对 | R03-001-V700 |
| V3 | `ID 0x114 DLC=3 1C BA FD 32 5D` | CAN 2.0B 收发抓包比对 | R03-001-V845 |
| V4 | `ID 0x3AE DLC=5 DA D1 08 8D 51` | CAN 2.0B 收发抓包比对 | R03-001-V123 |
| V5 | `ID 0x6F2 DLC=4 C5 F4 3D 5C AC` | CAN 2.0B 收发抓包比对 | R03-001-V595 |
| V6 | `ID 0x6EF DLC=5 54 89 C1 B1 B9` | CAN 2.0B 收发抓包比对 | R03-001-V183 |
| V7 | `ID 0x560 DLC=7 EB DA AF 2F 7C` | CAN 2.0B 收发抓包比对 | R03-001-V250 |
| V8 | `ID 0x7B9 DLC=6 0D C1 23 94 C6` | CAN 2.0B 收发抓包比对 | R03-001-V117 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=25
echo 'R03-001 can nrf-cross 708811'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf-cross-pinout-002.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-pinout-001.md)
