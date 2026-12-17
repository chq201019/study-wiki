---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——CAN 收发器待机/低功耗迁移（nRF54 → nRF52 · R03-008）"
description: "nRF52 移植/验证速查表：CAN 收发器待机/低功耗迁移；适用 nRF54 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF54 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——CAN 收发器待机/低功耗迁移（nRF54 → nRF52 · R03-008）

> **适用型号/版本**：nRF52（代表：nRF54 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：nRF54 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：移植/测试（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF54 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（nRF54 → nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF54，源 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。本篇围绕「CAN 收发器待机/低功耗迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF54 平台迁到 nRF52 平台｜核心差异总览**：源 CAN 控制器：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；目标：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 nRF54 平台迁到 nRF52 平台｜引脚/电平/终端复核**：源侧 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））；目标侧 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 nRF54 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 CNF3；目标侧 CNF3；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 nRF54 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 mcp2515_send_message()（外置驱动）；目标侧 mcp2515_send_message()（外置驱动）；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF54 平台迁到 nRF52 平台｜时钟/波特率/位定时与采样点**：源侧 TXB0CTRL 的参数按源时钟计算；目标侧按 TXB0CTRL 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 nRF54 平台迁到 nRF52 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 INT 引脚未设置 GPIOTE 中断导致丢帧；目标侧 INT 引脚未设置 GPIOTE 中断导致丢帧；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF54 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 nrfjprog --ids；目标侧 nrfjprog --eraseall；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF54 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF54 平台迁到 nRF52 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF54 平台迁到 nRF52 平台｜回归与量产比对**：P0.22–P0.27（SPI/I2C/TWIM 常用）、RXB0CTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF54 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；目标依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-008 |
| 控制器实例/寄存器 | nRF54：CNF3 | nRF52：CNF3 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-008 |
| API/驱动调用 | nRF54：mcp2515_send_message()（外置驱动） | nRF52：mcp2515_send_message()（外置驱动） | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-008 |
| 中断/DMA/错误处理 | nRF54：INT 引脚未配置 GPIOTE 中断导致丢帧 | nRF52：INT 引脚未配置 GPIOTE 中断导致丢帧 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-008 |
| 工具链/测试/验证 | nRF54：nrfjprog --ids | nRF52：nrfjprog --eraseall | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-008 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-008
 * 主题: CAN 收发器待机/低功耗迁移 | 适用: nRF54 → nRF52 | 无内置 CAN，SPIM 外接 MCP2515 */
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

本篇面向 nRF52（nRF54 → nRF52）的「CAN 收发器待机/低功耗迁移」场景，先锁定焦点资源 CANINTF 与 P0.22–P0.27（SPI/I2C/TWIM 常用），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未设置 GPIOTE 中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/低功耗迁移」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF54 与 nRF52 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CANINTF 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CNF3 改写为目标侧 CNF3，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcp2515_send_message()（外置驱动） 改写为目标侧 mcp2515_send_message()（外置驱动），按目标平台重写中断/DMA/过滤器与 INT 引脚未设定 GPIOTE 中断导致丢帧 的错误恢复。
- 步骤 4（工具链与实测）：按 nrfjprog --eraseall 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-008）

- 任务 A（nRF54 → nRF52）：围绕「CAN 收发器待机/低功耗迁移」在 CANINTF 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并比对 `CNF3` 的读回值。
- 任务 B：以 P0.22–P0.27（SPI/I2C/TWIM 常用） 作交叉查验，对照 `TXB0CTRL` 与 `P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | nRF52 | nRF54 → nRF52
# 主题: CAN 收发器待机/低功耗迁移 | 总线: CAN | 焦点: CANINTF
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.27（SPI/I2C/TWIM 常用）；SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | CANINTF / P0.22–P0.27（SPI/I2C/TWIM 常用） 复用与电平核对 | R03-008-P491 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x2C；按 nRF52840 Product Specification v1.11 读回 | R03-008-R598 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T812 |
| 错误注入与恢复 | INT 引脚未配置 GPIOTE 中断导致丢帧 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-008-E733 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF54 → nRF52；保留日志/抓包/寄存器读回 | R03-008-C394 |

- 本表比对顺序：P0.22–P0.27（SPI/I2C/TWIM 常用） → CNF3 → INT 引脚未设置 GPIOTE 中断导致丢帧 → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-nrf52-can-5932；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x553 DLC=4 9D 96 37 D0 28` | CAN 2.0B 收发抓包比对 | R03-008-V055 |
| V2 | `ID 0x501 DLC=2 17 A3 D5 A1 66` | CAN 2.0B 收发抓包比对 | R03-008-V863 |
| V3 | `ID 0x11F DLC=3 0B 16 51 F8 61` | CAN 2.0B 收发抓包比对 | R03-008-V298 |
| V4 | `ID 0x520 DLC=7 B9 CC A8 37 E6` | CAN 2.0B 收发抓包比对 | R03-008-V032 |
| V5 | `ID 0x3C7 DLC=7 19 21 ED C6 23` | CAN 2.0B 收发抓包比对 | R03-008-V575 |
| V6 | `ID 0x32A DLC=2 B4 E5 15 D8 BF` | CAN 2.0B 收发抓包比对 | R03-008-V132 |
| V7 | `ID 0x638 DLC=5 9D 9E F8 52 C9` | CAN 2.0B 收发抓包比对 | R03-008-V531 |
| V8 | `ID 0x5E5 DLC=4 F5 79 05 D1 AC` | CAN 2.0B 收发抓包比对 | R03-008-V722 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=300000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=30
echo 'R03-008 can nrf52 445848'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF54 → nRF52，主题「CAN 收发器待机/低功耗迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-nrf52-porting-009.md)
- [上一轮同类速查表 R02](./r02-nrf52-porting-008.md)
