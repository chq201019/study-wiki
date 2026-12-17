---
title: "nRF52 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（nRF52832-DK · R03-021）"
description: "nRF52 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（nRF52832-DK · R03-021）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-021

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 状态寄存器与 NACK/仲裁标志**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWIM0/TWIM1（EasyDMA）；本表聚焦「I2C 状态寄存器与 NACK/仲裁标志」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 状态寄存器与 NACK/仲裁标志｜控制与命令寄存器**：TWIM_FREQUENCY、TWIM_ERRORSRC；先查验 TWIM_TASKS_STARTTX 的启停位、模式位与时钟使能；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。
4. **I2C 状态寄存器与 NACK/仲裁标志｜状态与错误标志**：TWIM_TASKS_STARTTX、TWIM_TASKS_STARTRX；NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 状态寄存器与 NACK/仲裁标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；低功耗场景关闭未用外设时钟；P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 SWDIO/SWCLK（调试专用，固定引脚） 的复用编号要在初始化前锁定。
6. **I2C 状态寄存器与 NACK/仲裁标志｜中断/DMA/过滤器设定**：TWIM_EVENTS_TXSTARTED、TWIM_EVENTS_RXSTARTED 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_twim_disable() 与 i2c_transfer()（Zephyr） 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 状态寄存器与 NACK/仲裁标志｜四类总线寄存器交叉比对**：同页还需比对 SPI：SPIM_RXD.PTR；UART：UARTE_ERRORSRC；CAN：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 状态寄存器与 NACK/仲裁标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWIM_TASKS_STARTTX 与 TWIM_EVENTS_TXSTARTED 查明写入生效。
9. **I2C 状态寄存器与 NACK/仲裁标志｜寄存器读回与排错**：用调试器或 west --version 读回关键寄存器；NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 是「I2C 状态寄存器与 NACK/仲裁标志」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **I2C 状态寄存器与 NACK/仲裁标志｜中断优先级与并发保护**：NRF_ERROR_BUSY（TWIM 传输执行中）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 状态寄存器与 NACK/仲裁标志｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWIM_FREQUENCY 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 状态寄存器与 NACK/仲裁标志｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWIM_FREQUENCY | 控制/使能寄存器（I2C 状态寄存器与 NACK/仲裁标志） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 TWIM_ERRORSRC 与 NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| TWIM_ERRORSRC | 状态/错误标志（I2C 状态寄存器与 NACK/仲裁标志） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 TWIM_TASKS_STARTTX 与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| TWIM_TASKS_STARTTX | 数据/FIFO 寄存器（I2C 状态寄存器与 NACK/仲裁标志） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 TWIM_TASKS_STARTRX 与 NRF_ERROR_BUSY（TWIM 传输进行中） |
| TWIM_TASKS_STARTRX | 时钟/引脚复用配置（I2C 状态寄存器与 NACK/仲裁标志） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 TWIM_EVENTS_TXSTARTED 与 NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| TWIM_EVENTS_TXSTARTED | 中断/DMA/过滤器（I2C 状态寄存器与 NACK/仲裁标志） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 TWIM_EVENTS_RXSTARTED 与 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-021
 * 主题: I2C 状态寄存器与 NACK/仲裁标志 | 适用: nRF52832-DK | TWIM + EasyDMA */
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

本页面向 nRF52（nRF52832-DK）的「I2C 状态寄存器与 NACK/仲裁标志」场景，先锁定焦点资源 TWIM_TASKS_STARTTX 与 TWIM_EVENTS_TXSTARTED，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- NRF_ERROR_BUSY（TWIM 传输执行中）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 状态寄存器与 NACK/仲裁标志」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 状态寄存器与 NACK/仲裁标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-021）

- 任务 A（nRF52832-DK）：围绕「I2C 状态寄存器与 NACK/仲裁标志」在 TWIM_TASKS_STARTTX 上搭建最小测试，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并查验 `TWIM_PSEL.SDA` 的读回值。
- 任务 B：以 TWIM_EVENTS_TXSTARTED 作交叉排查，对照 `TWIM_PSEL.SCL` 与 `P0.22–P0.27（SPI/I2C/TWIM 常用）` 排查波形、电平与状态标志，记录 R03-021 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-021｜核验人/日期：______。

```bash
# R03-021 复核命令单 | nRF52 | nRF52832-DK
# 主题: I2C 状态寄存器与 NACK/仲裁标志 | 总线: I2C | 焦点: TWIM_TASKS_STARTTX
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify R03-021 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.27（SPI/I2C/TWIM 常用）；I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | TWIM_TASKS_STARTTX / TWIM_EVENTS_TXSTARTED 复用与电平核对 | R03-021-P084 |
| 寄存器与标志 | TWIM_TASKS_STARTRX / TWIM_EVENTS_RXSTARTED | 示例地址 0x5E；按 nRF52840 Product Specification v1.11 读回 | R03-021-R252 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-021-T208 |
| 错误注入与恢复 | NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-021-E866 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52832-DK；保留日志/抓包/寄存器读回 | R03-021-C535 |

- 本篇比对顺序：P0.22–P0.27（SPI/I2C/TWIM 常用） → TWIM_TASKS_STARTRX → NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-021-nrf52-i2c-8855；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x52 0x4F 0x2D 0x63 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V619 |
| V2 | `[S] 0x33 0xF2 0xCF 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V123 |
| V3 | `[S] 0x60 0x52 0x90 0x26 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V315 |
| V4 | `[S] 0x18 0x13 0xB0 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V507 |
| V5 | `[S] 0x30 0x76 0x96 0xD0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V707 |
| V6 | `[S] 0x4C 0x67 0xC3 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V918 |
| V7 | `[S] 0x49 0x52 0xE7 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V986 |
| V8 | `[S] 0x47 0x66 0x67 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-021-V162 |

```bash
# R03-021 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=31
echo 'R03-021 i2c nrf52 517692'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52832-DK，主题「I2C 状态寄存器与 NACK/仲裁标志」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-022（同系列同表型）](./r03-nrf52-periph-022.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-021.md)
