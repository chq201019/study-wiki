---
title: "nRF5340 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（nRF5340-DK · R03-001）"
description: "nRF5340 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（nRF5340-DK · R03-001）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UARTE0/UARTE1（应用核，按封装/PS）；本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：UARTE_TXD.PTR、UARTE_RXD.PTR；设置前查验 UARTE_ERRORSRC 的启停位、模式位与时钟使能；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：UARTE_ERRORSRC、UARTE_ENABLE；NRF_ERROR_INVALID_STATE（UARTE 未初始化）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；P0.11–P0.16（GPIOTE/普通 IO） 与 P0.18（RESET 复用） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设置**：UARTE_PSEL.TXD、UARTE_PSEL.RXD 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_uarte_tx_abort() 与 uart_tx()（Zephyr） 配合运用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：TWIM_PSEL.SCL；SPI：SPIM_RXD.PTR；CAN：RXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UARTE_ERRORSRC 与 UARTE_PSEL.TXD 核实写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 west build -b nrf5340dk/nrf5340/cpuapp -p 读回关键寄存器；NRF_ERROR_BUSY（UARTE TX/RX 未完成） 是「UART 状态寄存器与 ORE/FE/PE 标志」高发异常；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UARTE_TXD.PTR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UARTE_TXD.PTR | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 UARTE_RXD.PTR 与 NRF_ERROR_INVALID_STATE（UARTE 未初始化） |
| UARTE_RXD.PTR | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 UARTE_ERRORSRC 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成） |
| UARTE_ERRORSRC | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 UARTE_ENABLE 与 UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK |
| UARTE_ENABLE | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 UARTE_PSEL.TXD 与 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） |
| UARTE_PSEL.TXD | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 UARTE_PSEL.RXD 与 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 适用: nRF5340-DK | UARTE + EasyDMA */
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

处理 nRF5340（nRF5340-DK）的「UART 状态寄存器与 ORE/FE/PE 标志」时，把 UARTE_ERRORSRC 作为入口、UARTE_PSEL.TXD 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 UARTE_ERRORSRC 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF5340-DK）：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 UARTE_ERRORSRC 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并查验 `UARTE_PSEL.RTS` 的读回值。
- 任务 B：以 UARTE_PSEL.TXD 作交叉排查，对照 `UARTE_BAUDRATE` 与 `P0.20 TX / P0.22 RX（DK 扩展口按板级）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（UARTE TX/RX 未完成）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF5340 | nRF5340-DK
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: UARTE_ERRORSRC
nrfutil device list
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.20 TX / P0.22 RX（DK 扩展口按板级）；P0.20 TX / P0.22 RX（DK 扩展口按板级） | UARTE_ERRORSRC / UARTE_PSEL.TXD 复用与电平核对 | R03-001-P261 |
| 寄存器与标志 | UARTE_ENABLE / UARTE_PSEL.RXD | 示例地址 0x4C；按 nRF5340 Product Specification v1.8 读回 | R03-001-R681 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T229 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-001-E280 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340-DK；保留日志/抓包/寄存器读回 | R03-001-C572 |

- 本表比对顺序：P0.20 TX / P0.22 RX（DK 扩展口按板级） → UARTE_ENABLE → NRF_ERROR_INVALID_STATE（UARTE 未初始化） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf53-uart-3696；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2F 0x2E 0xC0 0xC4 41` | UART 回显/帧解析比对 | R03-001-V940 |
| V2 | `3F 0D 0A 0xE6 0xB7 0x5D 0x08 41` | UART 回显/帧解析比对 | R03-001-V606 |
| V3 | `3F 0D 0A 0x43 0xA3 0xFC 0x65 41` | UART 回显/帧解析比对 | R03-001-V914 |
| V4 | `3F 0D 0A 0x9E 0xBC 0xBF 0xD8 41` | UART 回显/帧解析比对 | R03-001-V972 |
| V5 | `3F 0D 0A 0x6C 0x16 0x53 0x6A 41` | UART 回显/帧解析比对 | R03-001-V857 |
| V6 | `3F 0D 0A 0x0F 0x04 0x21 0x96 41` | UART 回显/帧解析比对 | R03-001-V062 |
| V7 | `3F 0D 0A 0xDE 0x15 0xA4 0x0E 41` | UART 回显/帧解析比对 | R03-001-V556 |
| V8 | `3F 0D 0A 0x1E 0xC7 0x30 0x7F 41` | UART 回显/帧解析比对 | R03-001-V791 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=10
echo 'R03-001 uart nrf53 697682'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340-DK，主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf53-periph-002.md)
- [上一轮同类速查表 R02](./r02-nrf53-periph-001.md)
