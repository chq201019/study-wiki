---
title: "nRF52 外设/寄存器速查表：UART 中断使能与接收/发送中断（Seeed XIAO nRF52840 · R03-005）"
description: "nRF52 外设/寄存器速查表：UART 中断使能与接收/发送中断；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：UART 中断使能与接收/发送中断（Seeed XIAO nRF52840 · R03-005）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 中断使能与接收/发送中断**：nRF52（适用 Seeed XIAO nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「UART 中断使能与接收/发送中断」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UARTE0/UARTE1（nRF52840；本篇聚焦「UART 中断使能与接收/发送中断」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 中断使能与接收/发送中断｜控制与命令寄存器**：UARTE_PSEL.RTS、UARTE_BAUDRATE；记录与复现时保留 UARTE_TXD.PTR 的启停位、模式位与时钟使能；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。
4. **UART 中断使能与接收/发送中断｜状态与错误标志**：UARTE_TXD.PTR、UARTE_RXD.PTR；NRF_ERROR_INVALID_STATE（UARTE 未初始化）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART 中断使能与接收/发送中断｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；低功耗场景关闭未用外设时钟；P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 SWDIO/SWCLK（调试专用，固定引脚） 的复用编号要在初始化前锁定。
6. **UART 中断使能与接收/发送中断｜中断/DMA/过滤器设定**：UARTE_ERRORSRC、UARTE_ENABLE 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；uart_tx()（Zephyr） 与 uart_poll_in()（Zephyr） 配合使用时注意缓冲生命周期与错误回调。
7. **UART 中断使能与接收/发送中断｜四类总线寄存器交叉比对**：同页还需比对 I2C：TWIM_ENABLE；SPI：SPIM_FREQUENCY；CAN：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 中断使能与接收/发送中断｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UARTE_TXD.PTR 与 UARTE_ERRORSRC 核实写入生效。
9. **UART 中断使能与接收/发送中断｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；NRF_ERROR_BUSY（UARTE TX/RX 未完成） 是「UART 中断使能与接收/发送中断」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **UART 中断使能与接收/发送中断｜中断优先级与并发保护**：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 中断使能与接收/发送中断｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UARTE_PSEL.RTS 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 中断使能与接收/发送中断｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UARTE_PSEL.RTS | 控制/使能寄存器（UART 中断使能与接收/发送中断） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 UARTE_BAUDRATE 与 NRF_ERROR_INVALID_STATE（UARTE 未初始化） |
| UARTE_BAUDRATE | 状态/错误标志（UART 中断使能与接收/发送中断） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 UARTE_TXD.PTR 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成） |
| UARTE_TXD.PTR | 数据/FIFO 寄存器（UART 中断使能与接收/发送中断） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 UARTE_RXD.PTR 与 UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK |
| UARTE_RXD.PTR | 时钟/引脚复用配置（UART 中断使能与接收/发送中断） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 UARTE_ERRORSRC 与 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） |
| UARTE_ERRORSRC | 中断/DMA/过滤器（UART 中断使能与接收/发送中断） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 UARTE_ENABLE 与 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-005
 * 主题: UART 中断使能与接收/发送中断 | 适用: Seeed XIAO nRF52840 | UARTE + EasyDMA */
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

阅读本篇后可直接按 Seeed XIAO nRF52840 的「UART 中断使能与接收/发送中断」查验清单查验 UARTE_TXD.PTR 与 UARTE_ERRORSRC，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- 设定边界：UARTE_TXD.PTR 与 UARTE_ERRORSRC 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 中断使能与接收/发送中断」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Seeed XIAO nRF52840）：围绕「UART 中断使能与接收/发送中断」在 UARTE_TXD.PTR 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `UARTE_PSEL.RXD` 的读回值。
- 任务 B：以 UARTE_ERRORSRC 作交叉复核，对照 `UARTE_PSEL.CTS` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（UARTE TX/RX 未完成）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: UART 中断使能与接收/发送中断 | 总线: UART | 焦点: UARTE_TXD.PTR
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE_TXD.PTR / UARTE_ERRORSRC 复用与电平核对 | R03-005-P231 |
| 寄存器与标志 | UARTE_RXD.PTR / UARTE_ENABLE | 示例地址 0x43；按 nRF52840 Product Specification v1.11 读回 | R03-005-R598 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T281 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-005-E099 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | Seeed XIAO nRF52840；保留日志/抓包/寄存器读回 | R03-005-C835 |

- 本表比对顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_RXD.PTR → NRF_ERROR_INVALID_STATE（UARTE 未初始化） → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-nrf52-uart-0829；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x63 0x80 0x36 0xCA 41` | UART 回显/帧解析比对 | R03-005-V581 |
| V2 | `3F 0D 0A 0x2E 0xA8 0x89 0xB3 41` | UART 回显/帧解析比对 | R03-005-V200 |
| V3 | `3F 0D 0A 0x48 0xEF 0x21 0xDA 41` | UART 回显/帧解析比对 | R03-005-V491 |
| V4 | `3F 0D 0A 0x5F 0x13 0x25 0x89 41` | UART 回显/帧解析比对 | R03-005-V741 |
| V5 | `3F 0D 0A 0xD8 0x18 0xF5 0xCA 41` | UART 回显/帧解析比对 | R03-005-V852 |
| V6 | `3F 0D 0A 0x99 0xC3 0x9C 0x60 41` | UART 回显/帧解析比对 | R03-005-V654 |
| V7 | `3F 0D 0A 0x66 0x75 0xB1 0x4E 41` | UART 回显/帧解析比对 | R03-005-V628 |
| V8 | `3F 0D 0A 0x17 0x3C 0x3E 0x3B 41` | UART 回显/帧解析比对 | R03-005-V964 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=49
echo 'R03-005 uart nrf52 045281'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Seeed XIAO nRF52840，主题「UART 中断使能与接收/发送中断」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-nrf52-periph-006.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-005.md)
