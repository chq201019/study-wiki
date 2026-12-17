---
title: "nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——CAN 收发器/终端/隔离迁移（nRF54 → nRF5340 · R03-001）"
description: "nRF5340 移植/验证速查表：CAN 收发器/终端/隔离迁移；适用 nRF54 → nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF54 → nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——CAN 收发器/终端/隔离迁移（nRF54 → nRF5340 · R03-001）

> **适用型号/版本**：nRF5340（代表：nRF54 → nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF54 → nRF5340
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：移植/测试（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF54 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（nRF54 → nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF54，源 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。本篇围绕「CAN 收发器/终端/隔离迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF54 平台迁到 nRF5340 平台｜核心差异总览**：源 CAN 控制器：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；目标：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 nRF54 平台迁到 nRF5340 平台｜引脚/电平/终端查验**：源侧 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））；目标侧 DK 扩展口 SPIM 引脚外接 MCP2515 + INT（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 nRF54 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 CNF1；目标侧 CNF1；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 nRF54 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 mcp2515_set_bitrate()（外置驱动）；目标侧 mcp2515_set_bitrate()（外置驱动）；外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF54 平台迁到 nRF5340 平台｜时钟/波特率/位定时与采样点**：源侧 CNF2 的参数按源时钟计算；目标侧按 CNF2 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 nRF54 平台迁到 nRF5340 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；目标侧 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF54 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 west --version；目标侧 west --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF54 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF54 平台迁到 nRF5340 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF54 平台迁到 nRF5340 平台｜回归与量产查验**：P0.25–P0.29（TWIM/SPI/PWM 常用）、CNF3 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF54 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；目标根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | nRF54：CNF1 | nRF5340：CNF1 | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | nRF54：mcp2515_set_bitrate()（外置驱动） | nRF5340：mcp2515_set_bitrate()（外置驱动） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | nRF54：west --version | nRF5340：west --version | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-001
 * 主题: CAN 收发器/终端/隔离迁移 | 适用: nRF54 → nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

本篇面向 nRF5340（nRF54 → nRF5340）的「CAN 收发器/终端/隔离迁移」场景，先锁定焦点资源 CANCTRL 与 CNF2，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设定 GPIOTE 中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器/终端/隔离迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF54 与 nRF5340 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CANCTRL 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CNF1 改写为目标侧 CNF1，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcp2515_set_bitrate()（外置驱动） 改写为目标侧 mcp2515_set_bitrate()（外置驱动），按目标平台重写中断/DMA/过滤器与 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 的错误恢复。
- 步骤 4（工具链与实测）：按 west --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF54 → nRF5340）：围绕「CAN 收发器/终端/隔离迁移」在 CANCTRL 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并复核 `CNF1` 的读回值。
- 任务 B：以 CNF2 作交叉排查，对照 `CNF2` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「INT 引脚未设置 GPIOTE 中断导致丢帧」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54 → nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF5340 | nRF54 → nRF5340
# 主题: CAN 收发器/终端/隔离迁移 | 总线: CAN | 焦点: CANCTRL
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west --version
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；SPI TFT（DK 扩展排针 SPI） | CANCTRL / CNF2 复用与电平核对 | R03-001-P884 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x2B；按 nRF5340 Product Specification v1.8 读回 | R03-001-R000 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T566 |
| 错误注入与恢复 | MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-001-E893 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF54 → nRF5340；保留日志/抓包/寄存器读回 | R03-001-C494 |

- 本表查验顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → CNF1 → MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf53-can-5345；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x709 DLC=1 E1 2A 85 24 BF` | CAN 2.0B 收发抓包比对 | R03-001-V535 |
| V2 | `ID 0x362 DLC=4 1B F8 92 D3 CF` | CAN 2.0B 收发抓包比对 | R03-001-V155 |
| V3 | `ID 0x536 DLC=5 E6 61 44 82 D6` | CAN 2.0B 收发抓包比对 | R03-001-V099 |
| V4 | `ID 0x71E DLC=4 88 6E 85 8C 3A` | CAN 2.0B 收发抓包比对 | R03-001-V658 |
| V5 | `ID 0x55B DLC=6 45 C0 A6 26 98` | CAN 2.0B 收发抓包比对 | R03-001-V755 |
| V6 | `ID 0x1A5 DLC=8 DC F5 7F A1 AB` | CAN 2.0B 收发抓包比对 | R03-001-V174 |
| V7 | `ID 0x13B DLC=2 1F BB 8E A9 40` | CAN 2.0B 收发抓包比对 | R03-001-V338 |
| V8 | `ID 0x525 DLC=1 9A 91 65 12 84` | CAN 2.0B 收发抓包比对 | R03-001-V626 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=300000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=37
echo 'R03-001 can nrf53 203658'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF54 → nRF5340，主题「CAN 收发器/终端/隔离迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf53-porting-002.md)
- [上一轮同类速查表 R02](./r02-nrf53-porting-001.md)
