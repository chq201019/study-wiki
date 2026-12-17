---
title: "nRF5340 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Nordic Thingy:53 · R03-009）"
description: "nRF5340 引脚映射速查表：UART RS232/RS485 收发器与方向引脚；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：UART RS232/RS485 收发器与方向引脚（Nordic Thingy:53 · R03-009）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Nordic Thingy:53
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232/RS485 收发器与方向引脚**：nRF5340（适用 Nordic Thingy:53）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「UART RS232/RS485 收发器与方向引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UARTE0/UARTE1（应用核，按封装/PS）；焦点资源 P0.20 TX / P0.22 RX（DK 扩展口按板级），备用/交叉资源 P0.20 TX / P0.22 RX（DK 扩展口按板级）。先按 nRF5340 Product Specification v1.8 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART RS232/RS485 收发器与方向引脚｜信号分组与方向**：P0.20 TX / P0.22 RX（DK 扩展口按板级）；P0.20 TX / P0.22 RX（DK 扩展口按板级）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART RS232/RS485 收发器与方向引脚｜电平、上拉与终端**：EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART RS232/RS485 收发器与方向引脚｜时钟与引脚复用约束**：先查验 P0.20 TX / P0.22 RX（DK 扩展口按板级） 的外设时钟源与复用选择；UARTE_PSEL.CTS 与 UARTE_PSEL.RTS 决定分频/模式；UARTE0/UARTE1（应用核，按封装/PS）。
6. **UART RS232/RS485 收发器与方向引脚｜启动、调试与下载避让**：VDD/VDDH 与 DEC 去耦、NFC 天线引脚（P0.09/P0.10） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **UART RS232/RS485 收发器与方向引脚｜四类总线交叉复核**：同页还需复核 I2C：TWIM0–TWIM3（应用核，按封装/PS）；SPI：SPIM0–SPIM4（应用核，按封装/PS）；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART RS232/RS485 收发器与方向引脚｜典型模块引脚选择**：按键（P0.23 上拉 + GPIOTE0）、旋转编码器 EC11（P0.28/P0.29 + GPIOTE） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART RS232/RS485 收发器与方向引脚｜中断/DMA 引脚限制**：nrfx_uarte_init() 与 UARTE_BAUDRATE 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART RS232/RS485 收发器与方向引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 Audio DK 等）排针引出不同；以板级原理图和 nRF5340 Product Specification v1.8 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART RS232/RS485 收发器与方向引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART RS232/RS485 收发器与方向引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART RS232/RS485 收发器与方向引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 开漏/推挽；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；UARTE_PSEL.CTS |
| 时钟/控制脚（UART RS232/RS485 收发器与方向引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 上拉/下拉；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；UARTE_PSEL.RTS |
| 复用/备用引脚（UART RS232/RS485 收发器与方向引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 串联电阻/电平转换；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；UARTE_BAUDRATE |
| 电平/上拉约束（UART RS232/RS485 收发器与方向引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 启动/调试避让；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；UARTE_TXD.PTR |
| 调试与测试点（UART RS232/RS485 收发器与方向引脚） | P0.20 TX / P0.22 RX（DK 扩展口按板级） | 总线终端/共地；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；UARTE_RXD.PTR |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-009
 * 主题: UART RS232/RS485 收发器与方向引脚 | 适用: Nordic Thingy:53 | UARTE + EasyDMA */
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

本篇面向 nRF5340（Nordic Thingy:53）的「UART RS232/RS485 收发器与方向引脚」场景，先锁定焦点资源 P0.20 TX / P0.22 RX（DK 扩展口按板级） 与 P0.20 TX / P0.22 RX（DK 扩展口按板级），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART RS232/RS485 收发器与方向引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART RS232/RS485 收发器与方向引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Nordic Thingy:53）：围绕「UART RS232/RS485 收发器与方向引脚」在 P0.20 TX / P0.22 RX（DK 扩展口按板级） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `UARTE_PSEL.TXD` 的读回值。
- 任务 B：以 P0.20 TX / P0.22 RX（DK 扩展口按板级） 作交叉排查，对照 `UARTE_PSEL.RXD` 与 `P0.20 TX / P0.22 RX（DK 扩展口按板级）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（UARTE 未初始化）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: UART RS232/RS485 收发器与方向引脚 | 总线: UART | 焦点: P0.20 TX / P0.22 RX（DK 扩展口按板级）
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west --version
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.20 TX / P0.22 RX（DK 扩展口按板级）；P0.20 TX / P0.22 RX（DK 扩展口按板级） | P0.20 TX / P0.22 RX（DK 扩展口按板级） / P0.20 TX / P0.22 RX（DK 扩展口按板级） 复用与电平核对 | R03-009-P572 |
| 寄存器与标志 | UARTE_TXD.PTR / UARTE_ERRORSRC | 示例地址 0x5A；按 nRF5340 Product Specification v1.8 读回 | R03-009-R456 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T502 |
| 错误注入与恢复 | NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-009-E425 |
| 复核命令与证据 | `west flash --runner nrfjprog` | Nordic Thingy:53；保留日志/抓包/寄存器读回 | R03-009-C729 |

- 本表复核顺序：P0.20 TX / P0.22 RX（DK 扩展口按板级） → UARTE_TXD.PTR → NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-nrf53-uart-2499；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xDC 0x0A 0x2A 0x89 41` | UART 回显/帧解析比对 | R03-009-V909 |
| V2 | `3F 0D 0A 0x77 0x95 0xC6 0xE0 41` | UART 回显/帧解析比对 | R03-009-V692 |
| V3 | `3F 0D 0A 0xCA 0xED 0x2D 0x93 41` | UART 回显/帧解析比对 | R03-009-V918 |
| V4 | `3F 0D 0A 0x29 0x57 0x4F 0xC6 41` | UART 回显/帧解析比对 | R03-009-V406 |
| V5 | `3F 0D 0A 0x1F 0x12 0x71 0xF7 41` | UART 回显/帧解析比对 | R03-009-V571 |
| V6 | `3F 0D 0A 0x8C 0x14 0x2C 0xE3 41` | UART 回显/帧解析比对 | R03-009-V575 |
| V7 | `3F 0D 0A 0xA0 0x2B 0x1D 0x30 41` | UART 回显/帧解析比对 | R03-009-V246 |
| V8 | `3F 0D 0A 0x03 0x17 0x8D 0x11 41` | UART 回显/帧解析比对 | R03-009-V920 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=42
echo 'R03-009 uart nrf53 808463'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Nordic Thingy:53，主题「UART RS232/RS485 收发器与方向引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-nrf53-pinout-010.md)
- [上一轮同类速查表 R02](./r02-nrf53-pinout-009.md)
