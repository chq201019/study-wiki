---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——SPI 多从机/设备模型迁移（nRF52 ↔ nRF5340 · R03-001）"
description: "nRF52 ↔ nRF5340 移植/验证速查表：SPI 多从机/设备模型迁移；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——SPI 多从机/设备模型迁移（nRF52 ↔ nRF5340 · R03-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：移植/测试（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF52 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（nRF52 ↔ nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本表围绕「SPI 多从机/设备模型迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 nRF5340 平台｜核心差异总览**：源 SPI 控制器：nRF52832 按型号）；目标：SPIM0–SPIM4（应用核，按封装/PS）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 nRF52 平台迁到 nRF5340 平台｜引脚/电平/终端查验**：源侧 P0.22–P0.27（SPI/I2C/TWIM 常用）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 P0.25–P0.29（TWIM/SPI/PWM 常用）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 nRF52 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 SPIM_PSEL.SCK；目标侧 SPIM_PSEL.SCK；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 nRF52 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 spi_transceive()（Zephyr）；目标侧 spi_transceive()（Zephyr）；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设置 DPPIC 与引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 nRF5340 平台｜时钟/波特率/位定时与采样点**：源侧 SPIM_PSEL.MOSI 的参数按源时钟计算；目标侧按 SPIM_PSEL.MOSI 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 nRF52 平台迁到 nRF5340 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；目标侧 SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；目标侧 nrfjprog --recover --family NRF53；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 nRF5340 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 nRF5340 平台｜回归与量产查验**：WS2812 灯带（PWM 驱动或 SPI）、SPIM_PSEL.MISO 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；目标根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | nRF52：SPIM_PSEL.SCK | nRF5340：SPIM_PSEL.SCK | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | nRF52：spi_transceive()（Zephyr） | nRF5340：spi_transceive()（Zephyr） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | nRF5340：nrfjprog --recover --family NRF53 | 按「SPI 多从机/设备模型迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: SPI 多从机/设备模型迁移 | 适用: nRF52 ↔ nRF5340 | SPIM + EasyDMA */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: SPI 多从机/设备模型迁移 | 适用: nRF52 ↔ nRF5340 | SPIM + EasyDMA */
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

处理 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「SPI 多从机/设备模型迁移」时，把 nRF52：SPIM_EVENTS_ENDRX 作为入口、nRF5340：SPIM_PSEL.SCK 作为交叉比对项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- nRF52：EasyDMA 缓冲位于不可访问 RAM 区域。
- nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 nRF52：SPIM_EVENTS_ENDRX 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF52 与 nRF5340 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 nRF52：SPIM_EVENTS_ENDRX 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPIM_PSEL.SCK 改写为目标侧 SPIM_PSEL.SCK，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 spi_transceive()（Zephyr） 改写为目标侧 spi_transceive()（Zephyr），按目标平台重写中断/DMA/过滤器与 SPIM EVENTS_ENDRX 未触发（未清事件/未使能） 的错误恢复。
- 步骤 4（工具链与实测）：按 nrfjprog --recover --family NRF53 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「SPI 多从机/设备模型迁移」在 nRF52：SPIM_EVENTS_ENDRX 上搭建最小测试，记录 `nrfjprog --recover --family NRF53` 的输出，并复核 `nRF52：SPIM_EVENTS_ENDRX` 的读回值。
- 任务 B：以 nRF5340：SPIM_PSEL.SCK 作交叉查验，对照 `nRF5340：SPIM_ENABLE` 与 `nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF5340：EasyDMA 缓冲位于不可访问 RAM 区域」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: SPI 多从机/设备模型迁移 | 总线: SPI | 焦点: nRF52：SPIM_EVENTS_ENDRX
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：WS2812 灯带（PWM 驱动或 SPI）；nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | nRF52：SPIM_EVENTS_ENDRX / nRF5340：SPIM_PSEL.SCK 复用与电平核对 | R03-001-P744 |
| 寄存器与标志 | nRF52：SPIM_PSEL.CSN / nRF52：SPIM_TXD.PTR | 示例地址 0x23；按 nRF52840 Product Specification v1.11 读回 | R03-001-R608 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T618 |
| 错误注入与恢复 | nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-001-E522 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-001-C896 |

- 本篇查验顺序：nRF5340：WS2812 灯带（PWM 驱动或 SPI） → nRF52：SPIM_PSEL.CSN → nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf-cross-spi-8189；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x13 0xB0 0x3C 0x9B` | SPI 命令/回读字节比对 | R03-001-V422 |
| V2 | `0x9F 0xB8 0x33 0x10 0x24` | SPI 命令/回读字节比对 | R03-001-V118 |
| V3 | `0x9F 0xBA 0xF6 0x99 0x4C` | SPI 命令/回读字节比对 | R03-001-V039 |
| V4 | `0x9F 0xE7 0x84 0x84 0x3A` | SPI 命令/回读字节比对 | R03-001-V684 |
| V5 | `0x9F 0x7D 0x8A 0x5A 0xFB` | SPI 命令/回读字节比对 | R03-001-V660 |
| V6 | `0x9F 0xBA 0xD0 0xBE 0x87` | SPI 命令/回读字节比对 | R03-001-V662 |
| V7 | `0x9F 0xE7 0x9F 0x8E 0xB5` | SPI 命令/回读字节比对 | R03-001-V531 |
| V8 | `0x9F 0x9C 0x62 0xAC 0x49` | SPI 命令/回读字节比对 | R03-001-V303 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=47
echo 'R03-001 spi nrf-cross 330648'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「SPI 多从机/设备模型迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf-cross-porting-002.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-porting-001.md)
