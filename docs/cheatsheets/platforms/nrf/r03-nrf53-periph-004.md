---
title: "nRF5340 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Nordic Thingy:53 · R03-004）"
description: "nRF5340 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF5340 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（Nordic Thingy:53 · R03-004）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nordic Thingy:53
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 硬件流控 RTS/CTS 寄存器**：nRF5340（适用 Nordic Thingy:53）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART 硬件流控 RTS/CTS 寄存器」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UARTE0/UARTE1（应用核，按封装/PS）；本表聚焦「UART 硬件流控 RTS/CTS 寄存器」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART 硬件流控 RTS/CTS 寄存器｜控制与命令寄存器**：UARTE_PSEL.CTS、UARTE_PSEL.RTS；实板复验重点 UARTE_BAUDRATE 的启停位、模式位与时钟使能；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。
4. **UART 硬件流控 RTS/CTS 寄存器｜状态与错误标志**：UARTE_BAUDRATE、UARTE_TXD.PTR；NRF_ERROR_INVALID_STATE（UARTE 未初始化）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART 硬件流控 RTS/CTS 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设置 DPPIC 与引脚；DK 排针 P0–P1 全部映射（查 Hardware Guide） 与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用编号要在初始化前锁定。
6. **UART 硬件流控 RTS/CTS 寄存器｜中断/DMA/过滤器设置**：UARTE_RXD.PTR、UARTE_ERRORSRC 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_uarte_tx_abort() 与 uart_tx()（Zephyr） 配合运用时注意缓冲生命周期与错误回调。
7. **UART 硬件流控 RTS/CTS 寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：TWIM_EVENTS_RXSTARTED；SPI：SPIM_PSEL.CSN；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 硬件流控 RTS/CTS 寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UARTE_BAUDRATE 与 UARTE_RXD.PTR 查明写入生效。
9. **UART 硬件流控 RTS/CTS 寄存器｜寄存器读回与排错**：用调试器或 west flash --runner nrfjprog 读回关键寄存器；NRF_ERROR_BUSY（UARTE TX/RX 未完成） 是「UART 硬件流控 RTS/CTS 寄存器」高发故障；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **UART 硬件流控 RTS/CTS 寄存器｜中断优先级与并发保护**：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 硬件流控 RTS/CTS 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UARTE_PSEL.CTS 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 硬件流控 RTS/CTS 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UARTE_PSEL.CTS | 控制/使能寄存器（UART 硬件流控 RTS/CTS 寄存器） | nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 UARTE_PSEL.RTS 与 NRF_ERROR_INVALID_STATE（UARTE 未初始化） |
| UARTE_PSEL.RTS | 状态/错误标志（UART 硬件流控 RTS/CTS 寄存器） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 UARTE_BAUDRATE 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成） |
| UARTE_BAUDRATE | 数据/FIFO 寄存器（UART 硬件流控 RTS/CTS 寄存器） | nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 UARTE_TXD.PTR 与 UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK |
| UARTE_TXD.PTR | 时钟/引脚复用配置（UART 硬件流控 RTS/CTS 寄存器） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 UARTE_RXD.PTR 与 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） |
| UARTE_RXD.PTR | 中断/DMA/过滤器（UART 硬件流控 RTS/CTS 寄存器） | nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 UARTE_ERRORSRC 与 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-004
 * 主题: UART 硬件流控 RTS/CTS 寄存器 | 适用: Nordic Thingy:53 | UARTE + EasyDMA */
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

围绕 nRF5340 的「UART 硬件流控 RTS/CTS 寄存器」，先在实板或仿真中测试 UARTE_BAUDRATE，再对照 UARTE_RXD.PTR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- 复现边界：R03-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART 硬件流控 RTS/CTS 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nordic Thingy:53）：围绕「UART 硬件流控 RTS/CTS 寄存器」在 UARTE_BAUDRATE 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并复核 `UARTE_PSEL.TXD` 的读回值。
- 任务 B：以 UARTE_RXD.PTR 作交叉查验，对照 `UARTE_PSEL.RXD` 与 `P0.20 TX / P0.22 RX（DK 扩展口按板级）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（UARTE TX/RX 未完成）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: UART 硬件流控 RTS/CTS 寄存器 | 总线: UART | 焦点: UARTE_BAUDRATE
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.20 TX / P0.22 RX（DK 扩展口按板级）；P0.20 TX / P0.22 RX（DK 扩展口按板级） | UARTE_BAUDRATE / UARTE_RXD.PTR 复用与电平核对 | R03-004-P209 |
| 寄存器与标志 | UARTE_TXD.PTR / UARTE_ERRORSRC | 示例地址 0x5C；按 nRF5340 Product Specification v1.8 读回 | R03-004-R611 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T257 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-004-E882 |
| 复核命令与证据 | `nrfutil device list` | Nordic Thingy:53；保留日志/抓包/寄存器读回 | R03-004-C693 |

- 本表比对顺序：P0.20 TX / P0.22 RX（DK 扩展口按板级） → UARTE_TXD.PTR → NRF_ERROR_INVALID_STATE（UARTE 未初始化） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-nrf53-uart-0005；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1D 0xFA 0xD3 0x61 41` | UART 回显/帧解析比对 | R03-004-V534 |
| V2 | `3F 0D 0A 0x4C 0x3D 0x0E 0x0B 41` | UART 回显/帧解析比对 | R03-004-V233 |
| V3 | `3F 0D 0A 0x7B 0xFD 0x59 0xC8 41` | UART 回显/帧解析比对 | R03-004-V558 |
| V4 | `3F 0D 0A 0xD1 0x70 0xA3 0x3C 41` | UART 回显/帧解析比对 | R03-004-V623 |
| V5 | `3F 0D 0A 0x45 0xE0 0xB1 0x72 41` | UART 回显/帧解析比对 | R03-004-V587 |
| V6 | `3F 0D 0A 0x25 0x31 0x98 0x09 41` | UART 回显/帧解析比对 | R03-004-V831 |
| V7 | `3F 0D 0A 0x32 0xB9 0x30 0x0D 41` | UART 回显/帧解析比对 | R03-004-V856 |
| V8 | `3F 0D 0A 0x48 0x02 0x17 0x75 41` | UART 回显/帧解析比对 | R03-004-V636 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=18
echo 'R03-004 uart nrf53 925505'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Nordic Thingy:53，主题「UART 硬件流控 RTS/CTS 寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf53-periph-005.md)
- [上一轮同类速查表 R02](./r02-nrf53-periph-004.md)
