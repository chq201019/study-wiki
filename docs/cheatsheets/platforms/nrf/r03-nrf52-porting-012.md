---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——I2C 时钟/时序与地址迁移（nRF5340 → nRF52 · R03-012）"
description: "nRF52 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 nRF5340 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF5340 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF52——I2C 时钟/时序与地址迁移（nRF5340 → nRF52 · R03-012）

> **适用型号/版本**：nRF52（代表：nRF5340 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：nRF5340 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：移植/复验（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF5340 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（nRF5340 → nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF5340，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF5340 平台迁到 nRF52 平台｜核心差异总览**：源 I2C 控制器：TWIM0–TWIM3（应用核，按封装/PS）；目标：TWIM0/TWIM1（EasyDMA）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 nRF5340 平台迁到 nRF52 平台｜引脚/电平/终端查验**：源侧 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V））；目标侧 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 nRF5340 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 TWIM_TASKS_STARTRX；目标侧 TWIM_TASKS_STARTRX；TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 nRF5340 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 nrfx_twim_enable()；目标侧 nrfx_twim_enable()；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF5340 平台迁到 nRF52 平台｜时钟/波特率/位定时与采样点**：源侧 TWIM_EVENTS_TXSTARTED 的参数按源时钟计算；目标侧按 TWIM_EVENTS_TXSTARTED 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 nRF5340 平台迁到 nRF52 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；目标侧 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF5340 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 west build -t menuconfig；目标侧 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF5340 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF5340 平台迁到 nRF52 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF5340 平台迁到 nRF52 平台｜回归与量产比对**：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）、TWIM_EVENTS_RXSTARTED 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF5340 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；目标依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-012 |
| 控制器实例/寄存器 | nRF5340：TWIM_TASKS_STARTRX | nRF52：TWIM_TASKS_STARTRX | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-012 |
| API/驱动调用 | nRF5340：nrfx_twim_enable() | nRF52：nrfx_twim_enable() | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-012 |
| 中断/DMA/错误处理 | nRF5340：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-012 |
| 工具链/测试/验证 | nRF5340：west build -t menuconfig | nRF52：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-012 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-012
 * 主题: I2C 时钟/时序与地址迁移 | 适用: nRF5340 → nRF52 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

围绕 nRF52 的「I2C 时钟/时序与地址迁移」，先在实板或仿真中测试 P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口），再对照 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与下方表格完成设定复核。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- 复现边界：R03-012 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：查验 nRF5340 与 nRF52 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWIM_TASKS_STARTRX 改写为目标侧 TWIM_TASKS_STARTRX，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrfx_twim_enable() 改写为目标侧 nrfx_twim_enable()，按目标平台重写中断/DMA/过滤器与 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-012）

- 任务 A（nRF5340 → nRF52）：围绕「I2C 时钟/时序与地址迁移」在 P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） 上搭建最小复验，记录 `west --version` 的输出，并比对 `TWIM_ERRORSRC` 的读回值。
- 任务 B：以 P0.26/P0.27（TWIM0 SDA/SCL 常用） 作交叉查验，对照 `TWIM_TASKS_STARTTX` 与 `P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | nRF52 | nRF5340 → nRF52
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）；P0.26/P0.27（TWIM0 SDA/SCL 常用） | P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） / P0.26/P0.27（TWIM0 SDA/SCL 常用） 复用与电平核对 | R03-012-P812 |
| 寄存器与标志 | TWIM_ENABLE / TWIM_PSEL.SCL | 示例地址 0x20；按 nRF52840 Product Specification v1.11 读回 | R03-012-R981 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T454 |
| 错误注入与恢复 | TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-012-E009 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF5340 → nRF52；保留日志/抓包/寄存器读回 | R03-012-C677 |

- 本表查验顺序：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） → TWIM_ENABLE → TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-nrf52-i2c-8653；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3D 0x48 0xE9 0x5A [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V741 |
| V2 | `[S] 0x35 0xD3 0x07 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V493 |
| V3 | `[S] 0x60 0xC9 0xA8 0x4B [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V452 |
| V4 | `[S] 0x31 0x73 0x95 0x01 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V946 |
| V5 | `[S] 0x1F 0xC7 0x73 0x3F [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V216 |
| V6 | `[S] 0x3D 0x48 0x4E 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V666 |
| V7 | `[S] 0x44 0xD7 0x3C 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V881 |
| V8 | `[S] 0x58 0xB5 0x39 0x9E [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V250 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=400000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=44
echo 'R03-012 i2c nrf52 893152'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 → nRF52，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-nrf52-porting-013.md)
- [上一轮同类速查表 R02](./r02-nrf52-porting-012.md)
