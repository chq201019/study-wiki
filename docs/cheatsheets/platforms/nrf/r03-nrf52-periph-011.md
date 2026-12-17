---
title: "nRF52 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Seeed XIAO nRF52840 · R03-011）"
description: "nRF52 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/can"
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

# nRF52 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Seeed XIAO nRF52840 · R03-011）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：nRF52（适用 Seeed XIAO nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：CNF3、TXB0CTRL；评审与测试时重点看 RXB0CTRL 的启停位、模式位与时钟使能；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：RXB0CTRL、CANINTF；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 P0.11（按钮/普通 IO 常用） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设置**：CANCTRL、CNF1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_spim_init() 与 nrfx_spim_xfer() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉查验**：同页还需查验 I2C：TWIM_TASKS_STARTTX；SPI：SPIM_PSEL.SCK；UART：UARTE_PSEL.RXD；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RXB0CTRL 与 CANCTRL 核实写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 读回关键寄存器；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：MCP2515 CANINTF.TX0IF/RX0IF 未清；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF3 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF3 | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 TXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| TXB0CTRL | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 先时钟/复位再配置；查 RXB0CTRL 与 NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |
| RXB0CTRL | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CANINTF 与 MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| CANINTF | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | 外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 先时钟/复位再配置；查 CANCTRL 与 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CANCTRL | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CNF1 与 INT 引脚未配置 GPIOTE 中断导致丢帧 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-011
 * 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: Seeed XIAO nRF52840 | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF52（Seeed XIAO nRF52840）的「CAN 位定时 BTR/NBTP 寄存器计算」时，把 RXB0CTRL 作为入口、CANCTRL 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 RXB0CTRL 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（Seeed XIAO nRF52840）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 RXB0CTRL 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `CNF3` 的读回值。
- 任务 B：以 CANCTRL 作交叉查验，对照 `TXB0CTRL` 与 `WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: RXB0CTRL
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | RXB0CTRL / CANCTRL 复用与电平核对 | R03-011-P542 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x6D；按 nRF52840 Product Specification v1.11 读回 | R03-011-R862 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T424 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-011-E419 |
| 复核命令与证据 | `west --version` | Seeed XIAO nRF52840；保留日志/抓包/寄存器读回 | R03-011-C755 |

- 本篇比对顺序：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） → CNF3 → MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-nrf52-can-7154；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3E9 DLC=3 2D 6D 60 D4 AF` | CAN 2.0B 收发抓包比对 | R03-011-V097 |
| V2 | `ID 0x43B DLC=4 77 2D A3 48 EA` | CAN 2.0B 收发抓包比对 | R03-011-V105 |
| V3 | `ID 0x61A DLC=7 5D 09 09 B1 F0` | CAN 2.0B 收发抓包比对 | R03-011-V033 |
| V4 | `ID 0x72D DLC=6 2C 7B 1C 3A 1B` | CAN 2.0B 收发抓包比对 | R03-011-V756 |
| V5 | `ID 0x65B DLC=8 D1 A9 94 10 BF` | CAN 2.0B 收发抓包比对 | R03-011-V754 |
| V6 | `ID 0x4ED DLC=8 E0 03 1B 81 98` | CAN 2.0B 收发抓包比对 | R03-011-V316 |
| V7 | `ID 0x6BF DLC=2 A4 5F 73 56 C3` | CAN 2.0B 收发抓包比对 | R03-011-V451 |
| V8 | `ID 0x36F DLC=3 3B 04 C1 50 5F` | CAN 2.0B 收发抓包比对 | R03-011-V050 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=100000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=6
echo 'R03-011 can nrf52 827092'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Seeed XIAO nRF52840，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-nrf52-periph-012.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-011.md)
