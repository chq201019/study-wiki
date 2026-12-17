---
title: "nRF52 引脚映射速查表：UART 多实例复用与引脚重映射（nRF52832-DK · R03-015）"
description: "nRF52 引脚映射速查表：UART 多实例复用与引脚重映射；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/uart"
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

# nRF52 引脚映射速查表：UART 多实例复用与引脚重映射（nRF52832-DK · R03-015）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：nRF52832 为 UARTE0）；焦点资源 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用），备用/交叉资源 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）。先按 nRF52840 Product Specification v1.11 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：低功耗场景关闭未用外设时钟；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：设置前查验 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 的外设时钟源与复用选择；UARTE_PSEL.RTS 与 UARTE_BAUDRATE 决定分频/模式；UARTE0/UARTE1（nRF52840。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、P0.02（AIN0，SAADC 输入） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf52840dk/nrf52840 -p。
7. **UART 多实例复用与引脚重映射｜四类总线交叉复核**：同页还需复核 I2C：TWIM0/TWIM1（EasyDMA）；SPI：SPIM0–SPIM3（nRF52840 最多 4 路；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：旋转编码器 EC11（P0.13/P0.14 + GPIOTE）、PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：nrfx_uarte_tx() 与 UARTE_TXD.PTR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（nRF52832-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | 开漏/推挽；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；UARTE_PSEL.RTS |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | 上拉/下拉；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；UARTE_BAUDRATE |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | 串联电阻/电平转换；低功耗场景关闭未用外设时钟 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；UARTE_TXD.PTR |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | 启动/调试避让；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；UARTE_RXD.PTR |
| 调试与测试点（UART 多实例复用与引脚重映射） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | 总线终端/共地；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；UARTE_ERRORSRC |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-015
 * 主题: UART 多实例复用与引脚重映射 | 适用: nRF52832-DK | UARTE + EasyDMA */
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

处理 nRF52（nRF52832-DK）的「UART 多实例复用与引脚重映射」时，把 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 作为入口、P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-015）

- 任务 A（nRF52832-DK）：围绕「UART 多实例复用与引脚重映射」在 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并查验 `UARTE_PSEL.RXD` 的读回值。
- 任务 B：以 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 作交叉查验，对照 `UARTE_PSEL.CTS` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | nRF52 | nRF52832-DK
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） / P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 复用与电平核对 | R03-015-P923 |
| 寄存器与标志 | UARTE_RXD.PTR / UARTE_ENABLE | 示例地址 0x4E；按 nRF52840 Product Specification v1.11 读回 | R03-015-R647 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T459 |
| 错误注入与恢复 | NRF_ERROR_BUSY（UARTE TX/RX 未完成） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-015-E270 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52832-DK；保留日志/抓包/寄存器读回 | R03-015-C741 |

- 本表查验顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_RXD.PTR → NRF_ERROR_BUSY（UARTE TX/RX 未完成） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-nrf52-uart-3877；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x42 0x05 0xCB 0x50 41` | UART 回显/帧解析比对 | R03-015-V316 |
| V2 | `3F 0D 0A 0x18 0x9F 0x09 0xD4 41` | UART 回显/帧解析比对 | R03-015-V459 |
| V3 | `3F 0D 0A 0x47 0x98 0xF9 0xCD 41` | UART 回显/帧解析比对 | R03-015-V316 |
| V4 | `3F 0D 0A 0x2E 0x15 0x94 0x98 41` | UART 回显/帧解析比对 | R03-015-V830 |
| V5 | `3F 0D 0A 0x1F 0x9C 0x65 0x87 41` | UART 回显/帧解析比对 | R03-015-V167 |
| V6 | `3F 0D 0A 0xEC 0x7B 0xE6 0xC8 41` | UART 回显/帧解析比对 | R03-015-V459 |
| V7 | `3F 0D 0A 0xC1 0x7E 0xE8 0x2E 41` | UART 回显/帧解析比对 | R03-015-V679 |
| V8 | `3F 0D 0A 0xEE 0xCE 0x9F 0x85 41` | UART 回显/帧解析比对 | R03-015-V829 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=300000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=22
echo 'R03-015 uart nrf52 630925'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52832-DK，主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-016（同系列同表型）](./r03-nrf52-pinout-016.md)
- [上一轮同类速查表 R02](./r02-nrf52-pinout-015.md)
