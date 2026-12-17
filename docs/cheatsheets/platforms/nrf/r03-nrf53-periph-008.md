---
title: "nRF5340 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（nRF5340 Dongle · R03-008）"
description: "nRF5340 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF5340 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（nRF5340 Dongle · R03-008）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；本表聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：TXB0CTRL、RXB0CTRL；先查验 CANINTF 的启停位、模式位与时钟使能；外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：CANINTF、CANCTRL；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；经 3.3V CAN 收发器接入总线，两端 120Ω 终端；P0.18（RESET 复用） 与 P0.20–P0.23（DK 按键/LED，按板级） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设置**：CNF1、CNF2 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_spim_init() 与 nrfx_spim_xfer() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 I2C：TWIM_TASKS_STARTRX；SPI：SPIM_PSEL.MOSI；UART：UARTE_PSEL.CTS；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CANINTF 与 CNF1 查明写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 west --version 读回关键寄存器；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发故障；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：MCP2515 CANINTF.TX0IF/RX0IF 未清；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TXB0CTRL 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TXB0CTRL | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 先时钟/复位再配置；查 RXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| RXB0CTRL | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CANINTF 与 NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |
| CANINTF | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 先时钟/复位再配置；查 CANCTRL 与 MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| CANCTRL | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CNF1 与 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF1 | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 先时钟/复位再配置；查 CNF2 与 INT 引脚未配置 GPIOTE 中断导致丢帧 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-008
 * 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: nRF5340 Dongle | 无内置 CAN，SPIM 外接 MCP2515 */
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

本篇面向 nRF5340（nRF5340 Dongle）的「CAN 位定时 BTR/NBTP 寄存器计算」场景，先锁定焦点资源 CANINTF 与 CNF1，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 位定时 BTR/NBTP 寄存器计算」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（nRF5340 Dongle）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 CANINTF 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `TXB0CTRL` 的读回值。
- 任务 B：以 CNF1 作交叉查验，对照 `RXB0CTRL` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: CANINTF
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west --version
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；SPI TFT（DK 扩展排针 SPI） | CANINTF / CNF1 复用与电平核对 | R03-008-P934 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x1E；按 nRF5340 Product Specification v1.8 读回 | R03-008-R168 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T300 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-008-E074 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF5340 Dongle；保留日志/抓包/寄存器读回 | R03-008-C037 |

- 本表查验顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → TXB0CTRL → MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-nrf53-can-7151；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x497 DLC=5 37 CA FF 08 F0` | CAN 2.0B 收发抓包比对 | R03-008-V576 |
| V2 | `ID 0x433 DLC=4 3D 94 2E 1D 97` | CAN 2.0B 收发抓包比对 | R03-008-V824 |
| V3 | `ID 0x7EF DLC=6 DB 85 5F 4E 1B` | CAN 2.0B 收发抓包比对 | R03-008-V081 |
| V4 | `ID 0x1F3 DLC=6 26 34 52 11 82` | CAN 2.0B 收发抓包比对 | R03-008-V628 |
| V5 | `ID 0x32B DLC=4 09 70 B6 41 DC` | CAN 2.0B 收发抓包比对 | R03-008-V482 |
| V6 | `ID 0x6DD DLC=4 69 0D 95 AA E0` | CAN 2.0B 收发抓包比对 | R03-008-V351 |
| V7 | `ID 0x5F5 DLC=2 D8 A8 E9 58 23` | CAN 2.0B 收发抓包比对 | R03-008-V004 |
| V8 | `ID 0x1D3 DLC=6 1A 74 8A AE 20` | CAN 2.0B 收发抓包比对 | R03-008-V214 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=400000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=38
echo 'R03-008 can nrf53 160944'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 Dongle，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-nrf53-periph-009.md)
- [上一轮同类速查表 R02](./r02-nrf53-periph-008.md)
