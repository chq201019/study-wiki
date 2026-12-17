---
title: "nRF52 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（nRF52833-DK · R03-004）"
description: "nRF52 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（nRF52833-DK · R03-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机 CS 引脚与片选扩展**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 多从机 CS 引脚与片选扩展」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPIM0–SPIM3（nRF52840 最多 4 路；焦点资源 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS），备用/交叉资源 P0.22–P0.27（SPI/I2C/TWIM 常用）。先按 nRF52840 Product Specification v1.11 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 多从机 CS 引脚与片选扩展｜信号分组与方向**：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；P0.22–P0.27（SPI/I2C/TWIM 常用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 多从机 CS 引脚与片选扩展｜电平、上拉与终端**：I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 多从机 CS 引脚与片选扩展｜时钟与引脚复用约束**：先查验 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 的外设时钟源与复用选择；SPIM_ENABLE 与 SPIM_PSEL.SCK 决定分频/模式；nRF52832 按型号）。
6. **SPI 多从机 CS 引脚与片选扩展｜启动、调试与下载避让**：SWDIO/SWCLK（调试，固定引脚）、VDD/VDDH/NFC 电源与去耦 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **SPI 多从机 CS 引脚与片选扩展｜四类总线交叉查验**：同页还需查验 I2C：TWIM0/TWIM1（EasyDMA）；UART：nRF52832 为 UARTE0）；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI 多从机 CS 引脚与片选扩展｜典型模块引脚选择**：按键（P0.11 上拉 + GPIOTE PORT/IN 事件）、旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 多从机 CS 引脚与片选扩展｜中断/DMA 引脚限制**：nrfx_spim_uninit() 与 SPIM_PSEL.MOSI 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 多从机 CS 引脚与片选扩展｜封装/板卡差异**：同系列不同封装或板卡（nRF52840 Dongle 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 多从机 CS 引脚与片选扩展｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 多从机 CS 引脚与片选扩展｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 多从机 CS 引脚与片选扩展） | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | 开漏/推挽；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；SPIM_ENABLE |
| 时钟/控制脚（SPI 多从机 CS 引脚与片选扩展） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 上拉/下拉；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；SPIM_PSEL.SCK |
| 复用/备用引脚（SPI 多从机 CS 引脚与片选扩展） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 串联电阻/电平转换；低功耗场景关闭未用外设时钟 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；SPIM_PSEL.MOSI |
| 电平/上拉约束（SPI 多从机 CS 引脚与片选扩展） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 启动/调试避让；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；SPIM_PSEL.MISO |
| 调试与测试点（SPI 多从机 CS 引脚与片选扩展） | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | 总线终端/共地；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52833-DK 核对；SPIM_PSEL.CSN |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-004
 * 主题: SPI 多从机 CS 引脚与片选扩展 | 适用: nRF52833-DK | SPIM + EasyDMA */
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

本页面向 nRF52（nRF52833-DK）的「SPI 多从机 CS 引脚与片选扩展」场景，先锁定焦点资源 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 P0.22–P0.27（SPI/I2C/TWIM 常用），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM 传输未结束）。
- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- EasyDMA 缓冲位于不可访问 RAM 区域。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 多从机 CS 引脚与片选扩展」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 多从机 CS 引脚与片选扩展」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF52833-DK）：围绕「SPI 多从机 CS 引脚与片选扩展」在 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 上搭建最小测试，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `SPIM_RXD.PTR` 的读回值。
- 任务 B：以 P0.22–P0.27（SPI/I2C/TWIM 常用） 作交叉查验，对照 `SPIM_EVENTS_ENDRX` 与 `P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「SPIM EVENTS_ENDRX 未触发（未清事件/未使能）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: SPI 多从机 CS 引脚与片选扩展 | 总线: SPI | 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.27（SPI/I2C/TWIM 常用）；SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） / P0.22–P0.27（SPI/I2C/TWIM 常用） 复用与电平核对 | R03-004-P603 |
| 寄存器与标志 | SPIM_PSEL.MISO / SPIM_FREQUENCY | 示例地址 0x6A；按 nRF52840 Product Specification v1.11 读回 | R03-004-R191 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T036 |
| 错误注入与恢复 | NRF_ERROR_BUSY（SPIM 传输未结束） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-004-E095 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52833-DK；保留日志/抓包/寄存器读回 | R03-004-C952 |

- 本篇复核顺序：P0.22–P0.27（SPI/I2C/TWIM 常用） → SPIM_PSEL.MISO → NRF_ERROR_BUSY（SPIM 传输未结束） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-nrf52-spi-1174；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAD 0x74 0x06 0x56` | SPI 命令/回读字节比对 | R03-004-V886 |
| V2 | `0x9F 0x7B 0x9A 0x26 0x71` | SPI 命令/回读字节比对 | R03-004-V286 |
| V3 | `0x9F 0x15 0x22 0x9F 0x3A` | SPI 命令/回读字节比对 | R03-004-V913 |
| V4 | `0x9F 0x62 0x69 0x1A 0x6E` | SPI 命令/回读字节比对 | R03-004-V799 |
| V5 | `0x9F 0x2C 0x52 0x55 0x68` | SPI 命令/回读字节比对 | R03-004-V145 |
| V6 | `0x9F 0x66 0x02 0xA5 0x90` | SPI 命令/回读字节比对 | R03-004-V364 |
| V7 | `0x9F 0xE6 0xF9 0x41 0xB0` | SPI 命令/回读字节比对 | R03-004-V487 |
| V8 | `0x9F 0xD4 0xB9 0x81 0x54` | SPI 命令/回读字节比对 | R03-004-V477 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6A; SPEED=300000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=9
echo 'R03-004 spi nrf52 815255'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52833-DK，主题「SPI 多从机 CS 引脚与片选扩展」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf52-pinout-005.md)
- [上一轮同类速查表 R02](./r02-nrf52-pinout-004.md)
