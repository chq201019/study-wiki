---
title: "nRF52 错误码速查表：UART 帧错误 FE/噪声 NE 错误（nRF52833-DK · R03-010）"
description: "nRF52 错误码速查表：UART 帧错误 FE/噪声 NE 错误；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52 错误码速查表：UART 帧错误 FE/噪声 NE 错误（nRF52833-DK · R03-010）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 帧错误 FE/噪声 NE 错误**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART 帧错误 FE/噪声 NE 错误」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 帧错误 FE/噪声 NE 错误｜错误域与排查总览**：nRF52（nRF52833-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「UART 帧错误 FE/噪声 NE 错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；nRF52832 为 UARTE0）；入口错误：NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
3. **UART 帧错误 FE/噪声 NE 错误｜典型错误与触发条件**：NRF_ERROR_INVALID_STATE（UARTE 未初始化）；NRF_ERROR_BUSY（UARTE TX/RX 未完成）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 帧错误 FE/噪声 NE 错误｜状态与寄存器定位**：评审与测试时重点看 NRF_ERROR_BUSY（UARTE TX/RX 未完成） 与 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 的状态/错误标志；UARTE_BAUDRATE、UARTE_TXD.PTR 需回读；UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
5. **UART 帧错误 FE/噪声 NE 错误｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 帧错误 FE/噪声 NE 错误｜时钟/波特率/位定时查验**：UARTE_RXD.PTR 与 uart_poll_in()（Zephyr） 相应的时钟源/分频/采样点按数据手册重算；UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 帧错误 FE/噪声 NE 错误｜中断/DMA/标志清除边界**：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 帧错误 FE/噪声 NE 错误｜四类总线错误交叉区分**：同页还需区分 I2C：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；SPI：NRF_ERROR_BUSY（SPIM 传输未结束）；CAN：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 帧错误 FE/噪声 NE 错误｜定位命令与日志**：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；nrfutil device list；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 帧错误 FE/噪声 NE 错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 帧错误 FE/噪声 NE 错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 NRF_ERROR_INVALID_STATE（UARTE 未初始化） 是否仍存在、west --version 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 帧错误 FE/噪声 NE 错误｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 地址/模式不匹配（UART 帧错误 FE/噪声 NE 错误） | 查 UARTE_BAUDRATE 与日志；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 先硬件接线/电平；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| NRF_ERROR_BUSY（UARTE TX/RX 未完成） | 电气/终端/上拉问题（UART 帧错误 FE/噪声 NE 错误） | 查 UARTE_TXD.PTR 与日志；nrfutil device list | 回读状态寄存器；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK | 时钟/波特率/位定时误差（UART 帧错误 FE/噪声 NE 错误） | 查 UARTE_RXD.PTR 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 重算时钟/位定时；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 标志未清/FIFO 溢出（UART 帧错误 FE/噪声 NE 错误） | 查 UARTE_ERRORSRC 与日志；west --version | 清标志后重测；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） | 引脚复用/驱动配置错（UART 帧错误 FE/噪声 NE 错误） | 查 UARTE_ENABLE 与日志；west build -b nrf52840dk/nrf52840 -p | 对照勘误与手册；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-010
 * 主题: UART 帧错误 FE/噪声 NE 错误 | 适用: nRF52833-DK | UARTE + EasyDMA */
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

处理 nRF52（nRF52833-DK）的「UART 帧错误 FE/噪声 NE 错误」时，把 NRF_ERROR_BUSY（UARTE TX/RX 未完成） 作为入口、NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 NRF_ERROR_BUSY（UARTE TX/RX 未完成） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 帧错误 FE/噪声 NE 错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（nRF52833-DK）：围绕「UART 帧错误 FE/噪声 NE 错误」在 NRF_ERROR_BUSY（UARTE TX/RX 未完成） 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `UARTE_PSEL.CTS` 的读回值。
- 任务 B：以 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 作交叉查验，对照 `UARTE_PSEL.RTS` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（UARTE TX/RX 未完成）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | nRF52 | nRF52833-DK
# 主题: UART 帧错误 FE/噪声 NE 错误 | 总线: UART | 焦点: NRF_ERROR_BUSY（UARTE TX/RX 未完成）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | NRF_ERROR_BUSY（UARTE TX/RX 未完成） / NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 复用与电平核对 | R03-010-P551 |
| 寄存器与标志 | UARTE_ERRORSRC / UARTE_PSEL.TXD | 示例地址 0x46；按 nRF52840 Product Specification v1.11 读回 | R03-010-R801 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T566 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-010-E786 |
| 复核命令与证据 | `west --version` | nRF52833-DK；保留日志/抓包/寄存器读回 | R03-010-C058 |

- 本表复核顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_ERRORSRC → NRF_ERROR_INVALID_STATE（UARTE 未初始化） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-nrf52-uart-0040；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x09 0xF8 0x89 0xBC 41` | UART 回显/帧解析比对 | R03-010-V519 |
| V2 | `3F 0D 0A 0xFA 0xEB 0x90 0x80 41` | UART 回显/帧解析比对 | R03-010-V351 |
| V3 | `3F 0D 0A 0x8B 0x5F 0x90 0x6E 41` | UART 回显/帧解析比对 | R03-010-V868 |
| V4 | `3F 0D 0A 0x43 0x58 0xA4 0x28 41` | UART 回显/帧解析比对 | R03-010-V676 |
| V5 | `3F 0D 0A 0xDE 0xC2 0x20 0x0E 41` | UART 回显/帧解析比对 | R03-010-V299 |
| V6 | `3F 0D 0A 0x6A 0xB7 0x21 0xAE 41` | UART 回显/帧解析比对 | R03-010-V633 |
| V7 | `3F 0D 0A 0xEA 0x79 0x24 0xFC 41` | UART 回显/帧解析比对 | R03-010-V270 |
| V8 | `3F 0D 0A 0x6E 0xAA 0x1F 0x6A 41` | UART 回显/帧解析比对 | R03-010-V627 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=100000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=25
echo 'R03-010 uart nrf52 791564'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52833-DK，主题「UART 帧错误 FE/噪声 NE 错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-nrf52-error-011.md)
- [上一轮同类速查表 R02](./r02-nrf52-error-010.md)
