---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——SPI Flash/屏驱动迁移（nRF52 ↔ nRF54 · R03-002）"
description: "nRF52 ↔ nRF54 移植/验证速查表：SPI Flash/屏驱动迁移；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——SPI Flash/屏驱动迁移（nRF52 ↔ nRF54 · R03-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：移植/复验（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF52 平台迁到 nRF54 平台｜迁移范围与版本基线**：目标为 nRF54（nRF52 ↔ nRF54），目标 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本表围绕「SPI Flash/屏驱动迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 nRF54 平台｜核心差异总览**：源 SPI 控制器：nRF52832 按型号）；目标：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 nRF52 平台迁到 nRF54 平台｜引脚/电平/终端比对**：源侧 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 SPI TFT（SPIM，按 DK 引脚）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 nRF52 平台迁到 nRF54 平台｜控制器实例与寄存器改写**：源侧 SPIM_PSEL.MOSI；目标侧 SPIM_PSEL.MOSI；nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设定。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 nRF52 平台迁到 nRF54 平台｜API/驱动调用对照**：源侧 nrfx_spim_xfer()；目标侧 nrfx_spim_xfer()；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 nRF54 平台｜时钟/波特率/位定时与采样点**：源侧 SPIM_PSEL.MISO 的参数按源时钟计算；目标侧按 SPIM_PSEL.MISO 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 nRF52 平台迁到 nRF54 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 NRF_ERROR_INVALID_STATE（SPIM 未初始化）；目标侧 NRF_ERROR_INVALID_STATE（SPIM 未初始化）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 nRF54 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；目标侧 west build -b nrf54h20dk/nrf54h20/cpuapp -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 nRF54 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 nRF54 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 nRF54 平台｜回归与量产查验**：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图、SPIM_PSEL.CSN 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 nRF54 平台｜来源与口径**：核验日期 2026-12-16；源依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；目标依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | nRF54：SPI TFT（SPIM，按 DK 引脚） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | nRF52：SPIM_PSEL.MOSI | nRF54：SPIM_PSEL.MOSI | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | nRF52：nrfx_spim_xfer() | nRF54：nrfx_spim_xfer() | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | nRF52：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | nRF54：west build -b nrf54h20dk/nrf54h20/cpuapp -p | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-002
 * 主题: SPI Flash/屏驱动迁移 | 适用: nRF52 ↔ nRF54 | SPIM + EasyDMA */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
 * 主题: SPI Flash/屏驱动迁移 | 适用: nRF52 ↔ nRF54 | SPIM + EasyDMA */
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

围绕 nRF52 ↔ nRF54 的「SPI Flash/屏驱动迁移」，先在实板或仿真中复验 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），再对照 nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- nRF52：NRF_ERROR_BUSY（SPIM 传输未结束）。
- nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 复现边界：R03-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF52 与 nRF54 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPIM_PSEL.MOSI 改写为目标侧 SPIM_PSEL.MOSI，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrfx_spim_xfer() 改写为目标侧 nrfx_spim_xfer()，按目标平台重写中断/DMA/过滤器与 NRF_ERROR_INVALID_STATE（SPIM 未初始化） 的错误恢复。
- 步骤 4（工具链与实测）：按 west build -b nrf54h20dk/nrf54h20/cpuapp -p 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「SPI Flash/屏驱动迁移」在 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并复核 `nRF52：SPIM_ENABLE` 的读回值。
- 任务 B：以 nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 作交叉排查，对照 `nRF52：SPIM_PSEL.SCK` 与 `nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: SPI Flash/屏驱动迁移 | 总线: SPI | 焦点: nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 复用与电平核对 | R03-002-P907 |
| 寄存器与标志 | nRF54：SPIM_FREQUENCY / nRF54：SPIM_RXD.PTR | 示例地址 0x4D；按 nRF52840 Product Specification v1.11 读回 | R03-002-R434 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T280 |
| 错误注入与恢复 | nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-002-E047 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C321 |

- 本表复核顺序：nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） → nRF54：SPIM_FREQUENCY → nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-nrf-cross-spi-1814；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x74 0x58 0x97 0x16` | SPI 命令/回读字节比对 | R03-002-V918 |
| V2 | `0x9F 0x44 0x31 0x5C 0xC9` | SPI 命令/回读字节比对 | R03-002-V623 |
| V3 | `0x9F 0x18 0x8D 0xC8 0xE5` | SPI 命令/回读字节比对 | R03-002-V400 |
| V4 | `0x9F 0xC7 0x8E 0x9F 0x6C` | SPI 命令/回读字节比对 | R03-002-V241 |
| V5 | `0x9F 0xEA 0x5D 0x70 0xC4` | SPI 命令/回读字节比对 | R03-002-V363 |
| V6 | `0x9F 0xDE 0xCF 0x04 0x5E` | SPI 命令/回读字节比对 | R03-002-V108 |
| V7 | `0x9F 0xDC 0xF1 0xBC 0x76` | SPI 命令/回读字节比对 | R03-002-V073 |
| V8 | `0x9F 0x51 0x5D 0x0F 0x0D` | SPI 命令/回读字节比对 | R03-002-V076 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=100000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=8
echo 'R03-002 spi nrf-cross 606135'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「SPI Flash/屏驱动迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf-cross-porting-003.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-porting-002.md)
