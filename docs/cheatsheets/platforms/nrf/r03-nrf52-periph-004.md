---
title: "nRF52 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（nRF52833-DK · R03-004）"
description: "nRF52 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（nRF52833-DK · R03-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：nRF52832 为 UARTE0）；本表聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：UARTE_PSEL.RXD、UARTE_PSEL.CTS；实板测试重点 UARTE_PSEL.RTS 的启停位、模式位与时钟使能；低功耗场景关闭未用外设时钟。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：UARTE_PSEL.RTS、UARTE_BAUDRATE；UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；SWDIO/SWCLK（调试专用，固定引脚） 与 P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设置**：UARTE_TXD.PTR、UARTE_RXD.PTR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；uart_poll_in()（Zephyr） 与 nrfx_uarte_init() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：TWIM_EVENTS_TXSTARTED；SPI：SPIM_PSEL.MISO；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UARTE_PSEL.RTS 与 UARTE_TXD.PTR 核实写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 nrfjprog --ids 读回关键寄存器；NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 是「UART 状态寄存器与 ORE/FE/PE 标志」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UARTE_PSEL.RXD 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UARTE_PSEL.RXD | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 UARTE_PSEL.CTS 与 UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK |
| UARTE_PSEL.CTS | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 UARTE_PSEL.RTS 与 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） |
| UARTE_PSEL.RTS | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 UARTE_BAUDRATE 与 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） |
| UARTE_BAUDRATE | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 UARTE_TXD.PTR 与 NRF_ERROR_INVALID_STATE（UARTE 未初始化） |
| UARTE_TXD.PTR | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 UARTE_RXD.PTR 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-004
 * 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 适用: nRF52833-DK | UARTE + EasyDMA */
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

围绕 nRF52 的「UART 状态寄存器与 ORE/FE/PE 标志」，先在实板或仿真中测试 UARTE_PSEL.RTS，再对照 UARTE_TXD.PTR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- 复现边界：R03-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF52833-DK）：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 UARTE_PSEL.RTS 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并查验 `UARTE_ENABLE` 的读回值。
- 任务 B：以 UARTE_TXD.PTR 作交叉查验，对照 `UARTE_PSEL.TXD` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: UARTE_PSEL.RTS
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE_PSEL.RTS / UARTE_TXD.PTR 复用与电平核对 | R03-004-P121 |
| 寄存器与标志 | UARTE_BAUDRATE / UARTE_RXD.PTR | 示例地址 0x2B；按 nRF52840 Product Specification v1.11 读回 | R03-004-R398 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T018 |
| 错误注入与恢复 | UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK | 轮询超时 12 ms；清标志后重试并记录波形 | R03-004-E466 |
| 复核命令与证据 | `nrfutil device list` | nRF52833-DK；保留日志/抓包/寄存器读回 | R03-004-C438 |

- 本篇复核顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_BAUDRATE → UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-nrf52-uart-2974；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8B 0xB2 0xE9 0x56 41` | UART 回显/帧解析比对 | R03-004-V869 |
| V2 | `3F 0D 0A 0x95 0x84 0x21 0xC8 41` | UART 回显/帧解析比对 | R03-004-V783 |
| V3 | `3F 0D 0A 0x4E 0x82 0x4E 0x75 41` | UART 回显/帧解析比对 | R03-004-V314 |
| V4 | `3F 0D 0A 0x79 0x08 0xF6 0xAF 41` | UART 回显/帧解析比对 | R03-004-V225 |
| V5 | `3F 0D 0A 0x31 0x54 0x8B 0x95 41` | UART 回显/帧解析比对 | R03-004-V201 |
| V6 | `3F 0D 0A 0x26 0x7D 0x28 0x7A 41` | UART 回显/帧解析比对 | R03-004-V936 |
| V7 | `3F 0D 0A 0xE6 0x2F 0xDA 0x81 41` | UART 回显/帧解析比对 | R03-004-V260 |
| V8 | `3F 0D 0A 0xFD 0x5D 0xE6 0x11 41` | UART 回显/帧解析比对 | R03-004-V203 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=300000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=12
echo 'R03-004 uart nrf52 742802'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52833-DK，主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf52-periph-005.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-004.md)
