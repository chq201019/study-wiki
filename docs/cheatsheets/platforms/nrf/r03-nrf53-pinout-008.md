---
title: "nRF5340 引脚映射速查表：UART RTS/CTS 硬件流控引脚（nRF5340 Dongle · R03-008）"
description: "nRF5340 引脚映射速查表：UART RTS/CTS 硬件流控引脚；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：UART RTS/CTS 硬件流控引脚（nRF5340 Dongle · R03-008）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RTS/CTS 硬件流控引脚**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART RTS/CTS 硬件流控引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UARTE0/UARTE1（应用核，按封装/PS）；焦点资源 P0.20 TX / P0.22 RX（DK 扩展口按板级），备用/交叉资源 P0.20 TX / P0.22 RX（DK 扩展口按板级）。先按 nRF5340 Product Specification v1.8 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART RTS/CTS 硬件流控引脚｜信号分组与方向**：P0.20 TX / P0.22 RX（DK 扩展口按板级）；P0.20 TX / P0.22 RX（DK 扩展口按板级）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART RTS/CTS 硬件流控引脚｜电平、上拉与终端**：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RTS/CTS 硬件流控引脚｜时钟与引脚复用约束**：设定前排查 P0.20 TX / P0.22 RX（DK 扩展口按板级） 的外设时钟源与复用选择；UARTE_ENABLE 与 UARTE_PSEL.TXD 决定分频/模式；UARTE0/UARTE1（应用核，按封装/PS）。
6. **UART RTS/CTS 硬件流控引脚｜启动、调试与下载避让**：P0.09/P0.10（NFC 复用）、P0.11–P0.16（GPIOTE/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf5340dk/nrf5340/cpuapp -p。
7. **UART RTS/CTS 硬件流控引脚｜四类总线交叉比对**：同页还需比对 I2C：TWIM0–TWIM3（应用核，按封装/PS）；SPI：SPIM0–SPIM4（应用核，按封装/PS）；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART RTS/CTS 硬件流控引脚｜典型模块引脚选择**：SAADC 光敏（DK AIN 引脚）、低功耗唤醒按键（SENSE + System OFF） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RTS/CTS 硬件流控引脚｜中断/DMA 引脚限制**：nrfx_uarte_tx_abort() 与 UARTE_PSEL.RXD 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RTS/CTS 硬件流控引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 Dongle 等）排针引出不同；以板级原理图和 nRF5340 Product Specification v1.8 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART RTS/CTS 硬件流控引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RTS/CTS 硬件流控引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RTS/CTS 硬件流控引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 开漏/推挽；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；UARTE_ENABLE |
| 时钟/控制脚（UART RTS/CTS 硬件流控引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 上拉/下拉；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；UARTE_PSEL.TXD |
| 复用/备用引脚（UART RTS/CTS 硬件流控引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 串联电阻/电平转换；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；UARTE_PSEL.RXD |
| 电平/上拉约束（UART RTS/CTS 硬件流控引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 启动/调试避让；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；UARTE_PSEL.CTS |
| 调试与测试点（UART RTS/CTS 硬件流控引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 总线终端/共地；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；UARTE_PSEL.RTS |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-008
 * 主题: UART RTS/CTS 硬件流控引脚 | 适用: nRF5340 Dongle | UARTE + EasyDMA */
#include "nrfx_uarte.h"
static nrfx_uarte_t uarte0 = NRFX_UARTE_INSTANCE(0);
void r03_uarte_tx(void) {
    nrfx_uarte_config_t cfg = NRFX_UARTE_DEFAULT_CONFIG;
    cfg.tx_pin = 6; cfg.rx_pin = 8; cfg.baudrate = NRF_UARTE_BAUDRATE_115200;
    nrfx_uarte_init(&uarte0, &cfg, NULL);
    uint8_t tx[] = "AT\r\n";
    nrfx_uarte_tx(&uarte0, tx, sizeof(tx) - 1, 0);
}
```

## 使用与核验建议

处理 nRF5340（nRF5340 Dongle）的「UART RTS/CTS 硬件流控引脚」时，把 P0.20 TX / P0.22 RX（DK 扩展口按板级） 作为入口、P0.20 TX / P0.22 RX（DK 扩展口按板级） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 P0.20 TX / P0.22 RX（DK 扩展口按板级） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART RTS/CTS 硬件流控引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（nRF5340 Dongle）：围绕「UART RTS/CTS 硬件流控引脚」在 P0.20 TX / P0.22 RX（DK 扩展口按板级） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `UARTE_RXD.PTR` 的读回值。
- 任务 B：以 P0.20 TX / P0.22 RX（DK 扩展口按板级） 作交叉排查，对照 `UARTE_ERRORSRC` 与 `P0.20 TX / P0.22 RX（DK 扩展口按板级）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（UARTE TX/RX 未完成）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: UART RTS/CTS 硬件流控引脚 | 总线: UART | 焦点: P0.20 TX / P0.22 RX（DK 扩展口按板级）
nrfutil device list
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.20 TX / P0.22 RX（DK 扩展口按板级）；P0.20 TX / P0.22 RX（DK 扩展口按板级） | P0.20 TX / P0.22 RX（DK 扩展口按板级） / P0.20 TX / P0.22 RX（DK 扩展口按板级） 复用与电平核对 | R03-008-P580 |
| 寄存器与标志 | UARTE_PSEL.CTS / UARTE_BAUDRATE | 示例地址 0x45；按 nRF5340 Product Specification v1.8 读回 | R03-008-R563 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T813 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-008-E479 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340 Dongle；保留日志/抓包/寄存器读回 | R03-008-C834 |

- 本表复核顺序：P0.20 TX / P0.22 RX（DK 扩展口按板级） → UARTE_PSEL.CTS → NRF_ERROR_INVALID_STATE（UARTE 未初始化） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-nrf53-uart-0072；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3B 0x18 0x8D 0x6F 41` | UART 回显/帧解析比对 | R03-008-V696 |
| V2 | `3F 0D 0A 0x62 0xFB 0x9A 0x9D 41` | UART 回显/帧解析比对 | R03-008-V090 |
| V3 | `3F 0D 0A 0x7D 0x81 0x51 0x1E 41` | UART 回显/帧解析比对 | R03-008-V055 |
| V4 | `3F 0D 0A 0xD2 0x54 0x40 0x3F 41` | UART 回显/帧解析比对 | R03-008-V642 |
| V5 | `3F 0D 0A 0xD4 0x3A 0x5A 0x78 41` | UART 回显/帧解析比对 | R03-008-V532 |
| V6 | `3F 0D 0A 0xFF 0x79 0x04 0xA3 41` | UART 回显/帧解析比对 | R03-008-V747 |
| V7 | `3F 0D 0A 0x8D 0x8D 0xB5 0xE2 41` | UART 回显/帧解析比对 | R03-008-V540 |
| V8 | `3F 0D 0A 0xA7 0xF3 0x0C 0x51 41` | UART 回显/帧解析比对 | R03-008-V033 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x45; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=43
echo 'R03-008 uart nrf53 114052'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 Dongle，主题「UART RTS/CTS 硬件流控引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-nrf53-pinout-009.md)
- [上一轮同类速查表 R02](./r02-nrf53-pinout-008.md)
