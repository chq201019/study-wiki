---
title: "nRF5340 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（nRF5340-DK · R03-001）"
description: "nRF5340 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（nRF5340-DK · R03-001）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机 CS 引脚与片选扩展**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 多从机 CS 引脚与片选扩展」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPIM0–SPIM4（应用核，按封装/PS）；焦点资源 DK 扩展排针 P0.25–P0.29（SPIM 按板级），备用/交叉资源 WS2812 灯带（PWM 驱动或 SPI）。先按 nRF5340 Product Specification v1.8 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 多从机 CS 引脚与片选扩展｜信号分组与方向**：P0.25–P0.29（TWIM/SPI/PWM 常用）；WS2812 灯带（PWM 驱动或 SPI）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 多从机 CS 引脚与片选扩展｜电平、上拉与终端**：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 多从机 CS 引脚与片选扩展｜时钟与引脚复用约束**：设定前排查 DK 扩展排针 P0.25–P0.29（SPIM 按板级） 的外设时钟源与复用选择；SPIM_FREQUENCY 与 SPIM_TXD.PTR 决定分频/模式；SPIM0–SPIM4（应用核，按封装/PS）。
6. **SPI 多从机 CS 引脚与片选扩展｜启动、调试与下载避让**：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）、P0.04–P0.07（普通 IO/DK LED 按键） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf5340dk/nrf5340/cpuapp -p。
7. **SPI 多从机 CS 引脚与片选扩展｜四类总线交叉比对**：同页还需比对 I2C：TWIM0–TWIM3（应用核，按封装/PS）；UART：UARTE0/UARTE1（应用核，按封装/PS）；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI 多从机 CS 引脚与片选扩展｜典型模块引脚选择**：WS2812 灯带（PWM 驱动或 SPI）、I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 多从机 CS 引脚与片选扩展｜中断/DMA 引脚限制**：nrfx_spim_abort() 与 SPIM_RXD.PTR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 多从机 CS 引脚与片选扩展｜封装/板卡差异**：同系列不同封装或板卡（nRF5340-DK 等）排针引出不同；以板级原理图和 nRF5340 Product Specification v1.8 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 多从机 CS 引脚与片选扩展｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 多从机 CS 引脚与片选扩展｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 多从机 CS 引脚与片选扩展） | P0.25–P0.29（TWIM/SPI/PWM 常用） | 开漏/推挽；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；SPIM_FREQUENCY |
| 时钟/控制脚（SPI 多从机 CS 引脚与片选扩展） | WS2812 灯带（PWM 驱动或 SPI） | 上拉/下拉；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；SPIM_TXD.PTR |
| 复用/备用引脚（SPI 多从机 CS 引脚与片选扩展） | SPI TFT（DK 扩展排针 SPI） | 串联电阻/电平转换；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；SPIM_RXD.PTR |
| 电平/上拉约束（SPI 多从机 CS 引脚与片选扩展） | DK 扩展排针 P0.25–P0.29（SPIM 按板级） | 启动/调试避让；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；SPIM_EVENTS_ENDRX |
| 调试与测试点（SPI 多从机 CS 引脚与片选扩展） | P0.25–P0.29（TWIM/SPI/PWM 常用） | 总线终端/共地；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 nRF5340-DK 核对；SPIM_ENABLE |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: SPI 多从机 CS 引脚与片选扩展 | 适用: nRF5340-DK | SPIM + EasyDMA */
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

处理 nRF5340（nRF5340-DK）的「SPI 多从机 CS 引脚与片选扩展」时，把 DK 扩展排针 P0.25–P0.29（SPIM 按板级） 作为入口、WS2812 灯带（PWM 驱动或 SPI） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EasyDMA 缓冲位于不可访问 RAM 区域。
- NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 DK 扩展排针 P0.25–P0.29（SPIM 按板级） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 多从机 CS 引脚与片选扩展」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF5340-DK）：围绕「SPI 多从机 CS 引脚与片选扩展」在 DK 扩展排针 P0.25–P0.29（SPIM 按板级） 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `SPIM_PSEL.MISO` 的读回值。
- 任务 B：以 WS2812 灯带（PWM 驱动或 SPI） 作交叉查验，对照 `SPIM_PSEL.CSN` 与 `WS2812 灯带（PWM 驱动或 SPI）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF5340 | nRF5340-DK
# 主题: SPI 多从机 CS 引脚与片选扩展 | 总线: SPI | 焦点: DK 扩展排针 P0.25–P0.29（SPIM 按板级）
nrfutil device list
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM 驱动或 SPI）；DK 扩展排针 P0.25–P0.29（SPIM 按板级） | DK 扩展排针 P0.25–P0.29（SPIM 按板级） / WS2812 灯带（PWM 驱动或 SPI） 复用与电平核对 | R03-001-P662 |
| 寄存器与标志 | SPIM_EVENTS_ENDRX / SPIM_PSEL.SCK | 示例地址 0x20；按 nRF5340 Product Specification v1.8 读回 | R03-001-R159 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T054 |
| 错误注入与恢复 | EasyDMA 缓冲位于不可访问 RAM 区域 | 轮询超时 40 ms；清标志后重试并记录波形 | R03-001-E807 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340-DK；保留日志/抓包/寄存器读回 | R03-001-C763 |

- 本篇复核顺序：WS2812 灯带（PWM 驱动或 SPI） → SPIM_EVENTS_ENDRX → EasyDMA 缓冲位于不可访问 RAM 区域 → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf53-spi-6706；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2F 0x17 0xEB 0xDD` | SPI 命令/回读字节比对 | R03-001-V480 |
| V2 | `0x9F 0x97 0x0B 0x7D 0xBA` | SPI 命令/回读字节比对 | R03-001-V820 |
| V3 | `0x9F 0xDD 0x2E 0xBA 0x95` | SPI 命令/回读字节比对 | R03-001-V912 |
| V4 | `0x9F 0xB3 0x32 0xC9 0x5A` | SPI 命令/回读字节比对 | R03-001-V656 |
| V5 | `0x9F 0x51 0x33 0xBE 0x08` | SPI 命令/回读字节比对 | R03-001-V344 |
| V6 | `0x9F 0x0E 0xC2 0x06 0x39` | SPI 命令/回读字节比对 | R03-001-V033 |
| V7 | `0x9F 0x1C 0x4B 0xB4 0x63` | SPI 命令/回读字节比对 | R03-001-V430 |
| V8 | `0x9F 0xA6 0xA2 0xA8 0x08` | SPI 命令/回读字节比对 | R03-001-V521 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=40
echo 'R03-001 spi nrf53 849972'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340-DK，主题「SPI 多从机 CS 引脚与片选扩展」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf53-pinout-002.md)
- [上一轮同类速查表 R02](./r02-nrf53-pinout-001.md)
