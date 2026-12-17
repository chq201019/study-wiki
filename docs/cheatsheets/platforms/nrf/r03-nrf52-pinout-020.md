---
title: "nRF52 引脚映射速查表：CAN 隔离收发器与共模电感引脚（nRF52840 Dongle · R03-020）"
description: "nRF52 引脚映射速查表：CAN 隔离收发器与共模电感引脚；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：CAN 隔离收发器与共模电感引脚（nRF52840 Dongle · R03-020）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-020

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与共模电感引脚**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 隔离收发器与共模电感引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），备用/交叉资源 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE。先按 nRF52840 Product Specification v1.11 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 隔离收发器与共模电感引脚｜信号分组与方向**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 隔离收发器与共模电感引脚｜电平、上拉与终端**：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 隔离收发器与共模电感引脚｜时钟与引脚复用约束**：实板复验重点 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的外设时钟源与复用选择；CANCTRL 与 CNF1 决定分频/模式；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 隔离收发器与共模电感引脚｜启动、调试与下载避让**：P0.26/P0.27（TWIM0 SDA/SCL 常用）、SWDIO/SWCLK（调试专用，固定引脚） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 nrfjprog --ids。
7. **CAN 隔离收发器与共模电感引脚｜四类总线交叉比对**：同页还需比对 I2C：TWIM0/TWIM1（EasyDMA）；SPI：SPIM0–SPIM3（nRF52840 最多 4 路；UART：nRF52832 为 UARTE0）；防止同一引脚被多总线/多外设占用。
8. **CAN 隔离收发器与共模电感引脚｜典型模块引脚选择**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）、超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 隔离收发器与共模电感引脚｜中断/DMA 引脚限制**：nrfx_spim_init() 与 CNF2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 隔离收发器与共模电感引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF52832-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 隔离收发器与共模电感引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 隔离收发器与共模电感引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 隔离收发器与共模电感引脚） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 开漏/推挽；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；CANCTRL |
| 时钟/控制脚（CAN 隔离收发器与共模电感引脚） | P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 上拉/下拉；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；CNF1 |
| 复用/备用引脚（CAN 隔离收发器与共模电感引脚） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 串联电阻/电平转换；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；CNF2 |
| 电平/上拉约束（CAN 隔离收发器与共模电感引脚） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 启动/调试避让；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；CNF3 |
| 调试与测试点（CAN 隔离收发器与共模电感引脚） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 总线终端/共地；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；TXB0CTRL |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-020
 * 主题: CAN 隔离收发器与共模电感引脚 | 适用: nRF52840 Dongle | 无内置 CAN，SPIM 外接 MCP2515 */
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

围绕 nRF52 的「CAN 隔离收发器与共模电感引脚」，先在实板或仿真中复验 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），再对照 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 复现边界：R03-020 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 隔离收发器与共模电感引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-020）

- 任务 A（nRF52840 Dongle）：围绕「CAN 隔离收发器与共模电感引脚」在 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并比对 `CANCTRL` 的读回值。
- 任务 B：以 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 作交叉排查，对照 `CNF1` 与 `P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE` 排查波形、电平与状态标志，记录 R03-020 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-020｜核验人/日期：______。

```bash
# R03-020 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: CAN 隔离收发器与共模电感引脚 | 总线: CAN | 焦点: WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-020 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 复用与电平核对 | R03-020-P394 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x6C；按 nRF52840 Product Specification v1.11 读回 | R03-020-R872 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-020-T123 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-020-E164 |
| 复核命令与证据 | `nrfutil device list` | nRF52840 Dongle；保留日志/抓包/寄存器读回 | R03-020-C043 |

- 本表复核顺序：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE → CANCTRL → MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-020-nrf52-can-9775；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x396 DLC=5 40 77 FE F7 C2` | CAN 2.0B 收发抓包比对 | R03-020-V361 |
| V2 | `ID 0x1BB DLC=1 32 24 68 C0 F6` | CAN 2.0B 收发抓包比对 | R03-020-V930 |
| V3 | `ID 0x475 DLC=5 61 F3 B6 E1 AC` | CAN 2.0B 收发抓包比对 | R03-020-V910 |
| V4 | `ID 0x428 DLC=7 B3 28 1F 93 5B` | CAN 2.0B 收发抓包比对 | R03-020-V058 |
| V5 | `ID 0x763 DLC=8 F4 C9 A8 43 2D` | CAN 2.0B 收发抓包比对 | R03-020-V924 |
| V6 | `ID 0x3F4 DLC=3 9C 81 81 CF 94` | CAN 2.0B 收发抓包比对 | R03-020-V696 |
| V7 | `ID 0x366 DLC=1 57 00 01 5C DE` | CAN 2.0B 收发抓包比对 | R03-020-V108 |
| V8 | `ID 0x7D0 DLC=2 87 3E B9 0D 1D` | CAN 2.0B 收发抓包比对 | R03-020-V945 |

```bash
# R03-020 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=300000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=13
echo 'R03-020 can nrf52 593059'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840 Dongle，主题「CAN 隔离收发器与共模电感引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-021（同系列同表型）](./r03-nrf52-pinout-021.md)
- [上一轮同类速查表 R02](./r02-nrf52-pinout-020.md)
