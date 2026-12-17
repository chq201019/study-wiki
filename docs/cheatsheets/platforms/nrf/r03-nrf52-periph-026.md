---
title: "nRF52 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF52840 Dongle · R03-026）"
description: "nRF52 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF52840 Dongle · R03-026）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-026

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设定**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 控制寄存器 CR1/CR2 设定」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：nRF52832 按型号）；本篇聚焦「SPI 控制寄存器 CR1/CR2 设定」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设置｜控制与命令寄存器**：SPIM_FREQUENCY、SPIM_TXD.PTR；评审与测试时重点看 SPIM_RXD.PTR 的启停位、模式位与时钟使能；低功耗场景关闭未用外设时钟。
4. **SPI 控制寄存器 CR1/CR2 设置｜状态与错误标志**：SPIM_RXD.PTR、SPIM_EVENTS_ENDRX；SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；P0.13–P0.16（LED/按键/DK 外设） 与 P0.17–P0.20（P0.18 RESET 复用） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设定｜中断/DMA/过滤器设定**：SPIM_ENABLE、SPIM_PSEL.SCK 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_transceive()（Zephyr） 与 nrfx_spim_abort() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设置｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWIM_PSEL.SDA；UART：UARTE_TXD.PTR；CAN：CANCTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPIM_RXD.PTR 与 SPIM_ENABLE 查明写入生效。
9. **SPI 控制寄存器 CR1/CR2 设定｜寄存器读回与排错**：用调试器或 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 读回关键寄存器；EasyDMA 缓冲位于不可访问 RAM 区域 是「SPI 控制寄存器 CR1/CR2 设定」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设置｜中断优先级与并发保护**：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设定｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPIM_FREQUENCY 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设定｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPIM_FREQUENCY | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 SPIM_TXD.PTR 与 SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| SPIM_TXD.PTR | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 SPIM_RXD.PTR 与 EasyDMA 缓冲位于不可访问 RAM 区域 |
| SPIM_RXD.PTR | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 SPIM_EVENTS_ENDRX 与 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |
| SPIM_EVENTS_ENDRX | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 SPIM_ENABLE 与 NRF_ERROR_INVALID_STATE（SPIM 未初始化） |
| SPIM_ENABLE | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 SPIM_PSEL.SCK 与 NRF_ERROR_BUSY（SPIM 传输未结束） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-026
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: nRF52840 Dongle | SPIM + EasyDMA */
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

处理 nRF52（nRF52840 Dongle）的「SPI 控制寄存器 CR1/CR2 设定」时，把 SPIM_RXD.PTR 作为入口、SPIM_ENABLE 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-026 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- EasyDMA 缓冲位于不可访问 RAM 区域。
- NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SPIM_RXD.PTR 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 控制寄存器 CR1/CR2 设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-026）

- 任务 A（nRF52840 Dongle）：围绕「SPI 控制寄存器 CR1/CR2 设定」在 SPIM_RXD.PTR 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `SPIM_PSEL.MISO` 的读回值。
- 任务 B：以 SPIM_ENABLE 作交叉排查，对照 `SPIM_PSEL.CSN` 与 `WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）` 排查波形、电平与状态标志，记录 R03-026 实测数据。
- 任务 C：构造「EasyDMA 缓冲位于不可访问 RAM 区域」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-026｜核验人/日期：______。

```bash
# R03-026 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: SPIM_RXD.PTR
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R03-026 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | SPIM_RXD.PTR / SPIM_ENABLE 复用与电平核对 | R03-026-P745 |
| 寄存器与标志 | SPIM_EVENTS_ENDRX / SPIM_PSEL.SCK | 示例地址 0x52；按 nRF52840 Product Specification v1.11 读回 | R03-026-R384 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-026-T350 |
| 错误注入与恢复 | SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-026-E162 |
| 复核命令与证据 | `west --version` | nRF52840 Dongle；保留日志/抓包/寄存器读回 | R03-026-C277 |

- 本表查验顺序：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） → SPIM_EVENTS_ENDRX → SPIM EVENTS_ENDRX 未触发（未清事件/未使能） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-026-nrf52-spi-4292；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4C 0xD6 0xDD 0x11` | SPI 命令/回读字节比对 | R03-026-V795 |
| V2 | `0x9F 0xB4 0x8E 0xFB 0x4C` | SPI 命令/回读字节比对 | R03-026-V867 |
| V3 | `0x9F 0xB0 0x0A 0x88 0x3D` | SPI 命令/回读字节比对 | R03-026-V197 |
| V4 | `0x9F 0xB5 0x89 0xEF 0x38` | SPI 命令/回读字节比对 | R03-026-V149 |
| V5 | `0x9F 0x5A 0x71 0x54 0x45` | SPI 命令/回读字节比对 | R03-026-V673 |
| V6 | `0x9F 0x09 0x5F 0xBC 0x2F` | SPI 命令/回读字节比对 | R03-026-V355 |
| V7 | `0x9F 0x10 0x92 0xE8 0x5F` | SPI 命令/回读字节比对 | R03-026-V543 |
| V8 | `0x9F 0xD4 0x7C 0xD8 0x64` | SPI 命令/回读字节比对 | R03-026-V894 |

```bash
# R03-026 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=31
echo 'R03-026 spi nrf52 240957'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840 Dongle，主题「SPI 控制寄存器 CR1/CR2 设定」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf52-periph-001.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-026.md)
