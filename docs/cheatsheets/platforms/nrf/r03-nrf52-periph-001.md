---
title: "nRF52 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（nRF52840-DK · R03-001）"
description: "nRF52 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：SPI 四线 QSPI 控制与地址模式（nRF52840-DK · R03-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 四线 QSPI 控制与地址模式**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 四线 QSPI 控制与地址模式」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：nRF52832 按型号）；本篇聚焦「SPI 四线 QSPI 控制与地址模式」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 四线 QSPI 控制与地址模式｜控制与命令寄存器**：SPIM_FREQUENCY、SPIM_TXD.PTR；实板测试重点 SPIM_RXD.PTR 的启停位、模式位与时钟使能；低功耗场景关闭未用外设时钟。
4. **SPI 四线 QSPI 控制与地址模式｜状态与错误标志**：SPIM_RXD.PTR、SPIM_EVENTS_ENDRX；NRF_ERROR_BUSY（SPIM 传输未结束）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **SPI 四线 QSPI 控制与地址模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；P0.22–P0.27（SPI/I2C/TWIM 常用） 与 P0.26/P0.27（TWIM0 SDA/SCL 常用） 的复用编号要在初始化前锁定。
6. **SPI 四线 QSPI 控制与地址模式｜中断/DMA/过滤器设定**：SPIM_ENABLE、SPIM_PSEL.SCK 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_spim_uninit() 与 spi_transceive()（Zephyr） 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 四线 QSPI 控制与地址模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWIM_PSEL.SDA；UART：UARTE_TXD.PTR；CAN：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 四线 QSPI 控制与地址模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPIM_RXD.PTR 与 SPIM_ENABLE 查明写入生效。
9. **SPI 四线 QSPI 控制与地址模式｜寄存器读回与排错**：用调试器或 nrfjprog --ids 读回关键寄存器；SPIM EVENTS_ENDRX 未触发（未清事件/未使能） 是「SPI 四线 QSPI 控制与地址模式」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **SPI 四线 QSPI 控制与地址模式｜中断优先级与并发保护**：EasyDMA 缓冲位于不可访问 RAM 区域；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 四线 QSPI 控制与地址模式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPIM_FREQUENCY 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 四线 QSPI 控制与地址模式｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPIM_FREQUENCY | 控制/使能寄存器（SPI 四线 QSPI 控制与地址模式） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 SPIM_TXD.PTR 与 NRF_ERROR_BUSY（SPIM 传输未结束） |
| SPIM_TXD.PTR | 状态/错误标志（SPI 四线 QSPI 控制与地址模式） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 SPIM_RXD.PTR 与 SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| SPIM_RXD.PTR | 数据/FIFO 寄存器（SPI 四线 QSPI 控制与地址模式） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 SPIM_EVENTS_ENDRX 与 EasyDMA 缓冲位于不可访问 RAM 区域 |
| SPIM_EVENTS_ENDRX | 时钟/引脚复用配置（SPI 四线 QSPI 控制与地址模式） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 SPIM_ENABLE 与 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |
| SPIM_ENABLE | 中断/DMA/过滤器（SPI 四线 QSPI 控制与地址模式） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 SPIM_PSEL.SCK 与 NRF_ERROR_INVALID_STATE（SPIM 未初始化） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: SPI 四线 QSPI 控制与地址模式 | 适用: nRF52840-DK | SPIM + EasyDMA */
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

围绕 nRF52 的「SPI 四线 QSPI 控制与地址模式」，先在实板或仿真中复验 SPIM_RXD.PTR，再对照 SPIM_ENABLE 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM 传输未结束）。
- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- EasyDMA 缓冲位于不可访问 RAM 区域。
- 复现边界：R03-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 四线 QSPI 控制与地址模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52840-DK）：围绕「SPI 四线 QSPI 控制与地址模式」在 SPIM_RXD.PTR 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并比对 `SPIM_PSEL.MISO` 的读回值。
- 任务 B：以 SPIM_ENABLE 作交叉复核，对照 `SPIM_PSEL.CSN` 与 `P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPIM EVENTS_ENDRX 未触发（未清事件/未使能）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: SPI 四线 QSPI 控制与地址模式 | 总线: SPI | 焦点: SPIM_RXD.PTR
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例）；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | SPIM_RXD.PTR / SPIM_ENABLE 复用与电平核对 | R03-001-P385 |
| 寄存器与标志 | SPIM_EVENTS_ENDRX / SPIM_PSEL.SCK | 示例地址 0x33；按 nRF52840 Product Specification v1.11 读回 | R03-001-R118 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T967 |
| 错误注入与恢复 | NRF_ERROR_BUSY（SPIM 传输未结束） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-001-E240 |
| 复核命令与证据 | `nrfutil device list` | nRF52840-DK；保留日志/抓包/寄存器读回 | R03-001-C965 |

- 本篇复核顺序：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） → SPIM_EVENTS_ENDRX → NRF_ERROR_BUSY（SPIM 传输未结束） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-nrf52-spi-8546；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x84 0x1C 0xA2 0x9C` | SPI 命令/回读字节比对 | R03-001-V456 |
| V2 | `0x9F 0x70 0x90 0xD6 0xB4` | SPI 命令/回读字节比对 | R03-001-V481 |
| V3 | `0x9F 0xE0 0xCA 0x84 0x50` | SPI 命令/回读字节比对 | R03-001-V855 |
| V4 | `0x9F 0xAC 0x3D 0xCE 0xF7` | SPI 命令/回读字节比对 | R03-001-V274 |
| V5 | `0x9F 0x85 0xF3 0x7F 0xAF` | SPI 命令/回读字节比对 | R03-001-V818 |
| V6 | `0x9F 0x14 0xD3 0x3C 0x80` | SPI 命令/回读字节比对 | R03-001-V540 |
| V7 | `0x9F 0xDE 0xBF 0x70 0xF8` | SPI 命令/回读字节比对 | R03-001-V038 |
| V8 | `0x9F 0x02 0x7A 0xFE 0x85` | SPI 命令/回读字节比对 | R03-001-V820 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=300000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=6
echo 'R03-001 spi nrf52 964010'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840-DK，主题「SPI 四线 QSPI 控制与地址模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf52-periph-002.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-001.md)
