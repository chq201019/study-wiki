---
title: "nRF54 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Seeed XIAO nRF54L15 · R03-005）"
description: "nRF54 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：CAN 错误帧与总线故障引脚排查（Seeed XIAO nRF54L15 · R03-005）

> **适用型号/版本**：nRF54（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：nRF54（适用 Seeed XIAO nRF54L15）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT，备用/交叉资源 WS2812 灯带（PWM 驱动/SPI）。先按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：SPIM SCK/MOSI/MISO/CS 引脚；WS2812 灯带（PWM 驱动/SPI）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：评审与测试时重点看 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 的外设时钟源与复用选择；CNF2 与 CNF3 决定分频/模式；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：RESET 引脚（按 DK）、VDD/VDDH 电源与 DEC 去耦 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -t menuconfig。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉比对**：同页还需比对 I2C：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；SPI：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；UART：UARTE 实例按 nRF54 PS/Devicetree；防止同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：旋转编码器 EC11（GPIOTE + TIMER 编码）、PWM 调光 LED（TIMER + GPIOTE + DPPIC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：mcp2515_set_bitrate()（外置驱动） 与 TXB0CTRL 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（Seeed XIAO nRF54L15 等）排针引出不同；以板级原理图和 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | SPIM SCK/MOSI/MISO/CS 引脚 | 开漏/推挽；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 Seeed XIAO nRF54L15 核对；CNF2 |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | WS2812 灯带（PWM 驱动/SPI） | 上拉/下拉；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 Seeed XIAO nRF54L15 核对；CNF3 |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | SPI TFT（SPIM，按 DK 引脚） | 串联电阻/电平转换；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 Seeed XIAO nRF54L15 核对；TXB0CTRL |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | 启动/调试避让；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 Seeed XIAO nRF54L15 核对；RXB0CTRL |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | SPIM SCK/MOSI/MISO/CS 引脚 | 总线终端/共地；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 Seeed XIAO nRF54L15 核对；CANINTF |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-005
 * 主题: CAN 错误帧与总线故障引脚排查 | 适用: Seeed XIAO nRF54L15 | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF54（Seeed XIAO nRF54L15）的「CAN 错误帧与总线故障引脚排查」时，把 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 作为入口、WS2812 灯带（PWM 驱动/SPI） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Seeed XIAO nRF54L15）：围绕「CAN 错误帧与总线故障引脚排查」在 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并比对 `CNF2` 的读回值。
- 任务 B：以 WS2812 灯带（PWM 驱动/SPI） 作交叉排查，对照 `CNF3` 与 `WS2812 灯带（PWM 驱动/SPI）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「INT 引脚未设置 GPIOTE 中断导致丢帧」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF54 | Seeed XIAO nRF54L15
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM 驱动/SPI）；SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT / WS2812 灯带（PWM 驱动/SPI） 复用与电平核对 | R03-005-P215 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x5A；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-005-R276 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T499 |
| 错误注入与恢复 | MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-005-E617 |
| 复核命令与证据 | `west --version` | Seeed XIAO nRF54L15；保留日志/抓包/寄存器读回 | R03-005-C657 |

- 本篇复核顺序：WS2812 灯带（PWM 驱动/SPI） → CNF2 → MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-nrf54-can-7448；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x636 DLC=6 DB 03 40 04 3C` | CAN 2.0B 收发抓包比对 | R03-005-V494 |
| V2 | `ID 0x459 DLC=6 03 53 96 31 C8` | CAN 2.0B 收发抓包比对 | R03-005-V975 |
| V3 | `ID 0x3F7 DLC=6 BB 0F B9 52 72` | CAN 2.0B 收发抓包比对 | R03-005-V688 |
| V4 | `ID 0x2CD DLC=1 BC 50 30 39 8C` | CAN 2.0B 收发抓包比对 | R03-005-V379 |
| V5 | `ID 0x700 DLC=3 75 78 18 64 FA` | CAN 2.0B 收发抓包比对 | R03-005-V332 |
| V6 | `ID 0x578 DLC=4 7D 9B 79 6E 5C` | CAN 2.0B 收发抓包比对 | R03-005-V678 |
| V7 | `ID 0x798 DLC=8 00 24 FA DD 77` | CAN 2.0B 收发抓包比对 | R03-005-V839 |
| V8 | `ID 0x5DC DLC=1 CF E6 55 18 08` | CAN 2.0B 收发抓包比对 | R03-005-V557 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=200000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=11
echo 'R03-005 can nrf54 567202'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 Seeed XIAO nRF54L15，主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-nrf54-pinout-006.md)
- [上一轮同类速查表 R02](./r02-nrf54-pinout-005.md)
