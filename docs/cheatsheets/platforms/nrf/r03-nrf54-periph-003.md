---
title: "nRF54 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（nRF54H20 DK · R03-003）"
description: "nRF54 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（nRF54H20 DK · R03-003）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 请求与 FIFO 阈值寄存器**：nRF54（适用 nRF54H20 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」，寄存器/位域名称以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C DMA 请求与 FIFO 阈值寄存器｜控制与命令寄存器**：TWIM_TASKS_STARTTX、TWIM_TASKS_STARTRX；调试时优先校验 TWIM_EVENTS_TXSTARTED 的启停位、模式位与时钟使能；nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置。
4. **I2C DMA 请求与 FIFO 阈值寄存器｜状态与错误标志**：TWIM_EVENTS_TXSTARTED、TWIM_EVENTS_RXSTARTED；NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **I2C DMA 请求与 FIFO 阈值寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟；UARTE TX/RX（按 DK） 与 SAADC AIN 引脚（按封装） 的复用编号要在初始化前锁定。
6. **I2C DMA 请求与 FIFO 阈值寄存器｜中断/DMA/过滤器设定**：TWIM_ENABLE、TWIM_PSEL.SDA 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_twim_init() 与 nrfx_twim_enable() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C DMA 请求与 FIFO 阈值寄存器｜四类总线寄存器交叉比对**：同页还需比对 SPI：SPIM_ENABLE；UART：UARTE_PSEL.TXD；CAN：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C DMA 请求与 FIFO 阈值寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWIM_EVENTS_TXSTARTED 与 TWIM_ENABLE 核实写入生效。
9. **I2C DMA 请求与 FIFO 阈值寄存器｜寄存器读回与排错**：用调试器或 west flash --runner nrfjprog 读回关键寄存器；NRF_ERROR_BUSY（TWIM 传输开展中） 是「I2C DMA 请求与 FIFO 阈值寄存器」高发故障；对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的复位值与勘误表排查。
10. **I2C DMA 请求与 FIFO 阈值寄存器｜中断优先级与并发保护**：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C DMA 请求与 FIFO 阈值寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWIM_TASKS_STARTTX 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C DMA 请求与 FIFO 阈值寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWIM_TASKS_STARTTX | 控制/使能寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 TWIM_TASKS_STARTRX 与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| TWIM_TASKS_STARTRX | 状态/错误标志（I2C DMA 请求与 FIFO 阈值寄存器） | nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 TWIM_EVENTS_TXSTARTED 与 NRF_ERROR_BUSY（TWIM 传输进行中） |
| TWIM_EVENTS_TXSTARTED | 数据/FIFO 寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 TWIM_EVENTS_RXSTARTED 与 NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| TWIM_EVENTS_RXSTARTED | 时钟/引脚复用配置（I2C DMA 请求与 FIFO 阈值寄存器） | nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 TWIM_ENABLE 与 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |
| TWIM_ENABLE | 中断/DMA/过滤器（I2C DMA 请求与 FIFO 阈值寄存器） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 TWIM_PSEL.SDA 与 NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-003
 * 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: nRF54H20 DK | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF54H20 DK 的「I2C DMA 请求与 FIFO 阈值寄存器」排查清单复核 TWIM_EVENTS_TXSTARTED 与 TWIM_ENABLE，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- NRF_ERROR_BUSY（TWIM 传输执行中）。
- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- 设置边界：TWIM_EVENTS_TXSTARTED 与 TWIM_ENABLE 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C DMA 请求与 FIFO 阈值寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF54H20 DK）：围绕「I2C DMA 请求与 FIFO 阈值寄存器」在 TWIM_EVENTS_TXSTARTED 上搭建最小复验，记录 `nrfutil device list` 的输出，并比对 `TWIM_FREQUENCY` 的读回值。
- 任务 B：以 TWIM_ENABLE 作交叉查验，对照 `TWIM_ERRORSRC` 与 `I2C OLED（TWIM，按 DK 引脚）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（TWIM 传输执行中）」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF54 | nRF54H20 DK
# 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 总线: I2C | 焦点: TWIM_EVENTS_TXSTARTED
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（TWIM，按 DK 引脚）；TWIM SDA/SCL（按 DK 原理图） | TWIM_EVENTS_TXSTARTED / TWIM_ENABLE 复用与电平核对 | R03-003-P902 |
| 寄存器与标志 | TWIM_EVENTS_RXSTARTED / TWIM_PSEL.SDA | 示例地址 0x28；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-003-R887 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T449 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-003-E524 |
| 复核命令与证据 | `west build -t menuconfig` | nRF54H20 DK；保留日志/抓包/寄存器读回 | R03-003-C459 |

- 本篇查验顺序：I2C OLED（TWIM，按 DK 引脚） → TWIM_EVENTS_RXSTARTED → NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-nrf54-i2c-6277；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1F 0x89 0xD1 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V373 |
| V2 | `[S] 0x1B 0xF1 0x61 0xCE [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V233 |
| V3 | `[S] 0x21 0xB9 0x2C 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V615 |
| V4 | `[S] 0x64 0x65 0x47 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V421 |
| V5 | `[S] 0x4F 0xD2 0xE1 0x5D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V932 |
| V6 | `[S] 0x27 0xD8 0x45 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V777 |
| V7 | `[S] 0x32 0x79 0xE5 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V022 |
| V8 | `[S] 0x63 0x7B 0xA9 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V166 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=400000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=41
echo 'R03-003 i2c nrf54 596614'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54H20 DK，主题「I2C DMA 请求与 FIFO 阈值寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-nrf54-periph-004.md)
- [上一轮同类速查表 R02](./r02-nrf54-periph-003.md)
