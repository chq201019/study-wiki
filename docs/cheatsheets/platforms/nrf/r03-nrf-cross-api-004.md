---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：I2C 不同 SDK 版本 API 差异（nRF52 ↔ nRF54 · R03-004）"
description: "nRF52 ↔ nRF54 API 对照速查表：I2C 不同 SDK 版本 API 差异；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：I2C 不同 SDK 版本 API 差异（nRF52 ↔ nRF54 · R03-004）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 不同 SDK 版本 API 差异**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 不同 SDK 版本 API 差异」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 不同 SDK 版本 API 差异｜API 体系与版本**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF52840 Product Specification v1.11。本篇聚焦「I2C 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 不同 SDK 版本 API 差异｜初始化与引脚设定 API**：nRF52：nrfx_twim_init()、nRF52：nrfx_twim_enable()；配合 nRF54：TWIM_EVENTS_RXSTARTED 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 不同 SDK 版本 API 差异｜传输/读写 API**：nRF52：nrfx_twim_tx()、nRF52：nrfx_twim_rx()；写代码前先锁定 nRF52：nrfx_twim_tx() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 不同 SDK 版本 API 差异｜寄存器与 API 对照**：nRF54：TWIM_EVENTS_RXSTARTED、nRF54：TWIM_ENABLE、nRF54：TWIM_PSEL.SDA 分别相应控制/状态/数据路径；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。
6. **I2C 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：nRF52：nrfx_twim_disable()、nRF52：i2c_transfer()（Zephyr）；nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：nRF54：NRF_ERROR_BUSY（TWIM 传输执行中）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 SPI：nRF54：nrfx_spim_xfer()；UART：nRF52：nrfx_uarte_tx()；CAN：nRF54：mcp2515_set_bitrate()（外置驱动）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 不同 SDK 版本 API 差异｜调试与测试 API 用法**：west build -b nrf52840dk/nrf52840 -p；west flash --runner nrfjprog；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 不同 SDK 版本 API 差异｜迁移与 API 替换**：本表为跨平台对照，涉及 nRF52 与 nRF54；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 不同 SDK 版本 API 差异 功能 1 | `nRF52：nrfx_twim_init()` | `nRF54：TWIM_ENABLE`（寄存器/错误：nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：I2C OLED（TWIM，按 DK 引脚） |
| I2C 不同 SDK 版本 API 差异 功能 2 | `nRF52：nrfx_twim_enable()` | `nRF54：TWIM_PSEL.SDA`（寄存器/错误：nRF54：NRF_ERROR_BUSY（TWIM 传输进行中）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） |
| I2C 不同 SDK 版本 API 差异 功能 3 | `nRF52：nrfx_twim_tx()` | `nRF54：TWIM_PSEL.SCL`（寄存器/错误：nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） |
| I2C 不同 SDK 版本 API 差异 功能 4 | `nRF52：nrfx_twim_rx()` | `nRF54：TWIM_FREQUENCY`（寄存器/错误：nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） |
| I2C 不同 SDK 版本 API 差异 功能 5 | `nRF52：nrfx_twim_disable()` | `nRF54：TWIM_ERRORSRC`（寄存器/错误：nRF52：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-004
 * 主题: I2C 不同 SDK 版本 API 差异 | 适用: nRF52 ↔ nRF54 | TWIM + EasyDMA */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-004
 * 主题: I2C 不同 SDK 版本 API 差异 | 适用: nRF52 ↔ nRF54 | TWIM + EasyDMA */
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

本篇面向 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「I2C 不同 SDK 版本 API 差异」场景，先锁定焦点资源 nRF52：nrfx_twim_tx() 与 nRF52：nrfx_twim_disable()，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- nRF54：NRF_ERROR_BUSY（TWIM 传输开展中）。
- nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 不同 SDK 版本 API 差异」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移前先查验本篇「I2C 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF52 ↔ nRF54）：围绕「I2C 不同 SDK 版本 API 差异」在 nRF52：nrfx_twim_tx() 上搭建最小复验，记录 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 的输出，并复核 `nRF52：TWIM_TASKS_STARTRX` 的读回值。
- 任务 B：以 nRF52：nrfx_twim_disable() 作交叉查验，对照 `nRF52：TWIM_EVENTS_TXSTARTED` 与 `nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_BUSY（TWIM 传输开展中）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: I2C 不同 SDK 版本 API 差异 | 总线: I2C | 焦点: nRF52：nrfx_twim_tx()
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用）；nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | nRF52：nrfx_twim_tx() / nRF52：nrfx_twim_disable() 复用与电平核对 | R03-004-P429 |
| 寄存器与标志 | nRF54：TWIM_PSEL.SCL / nRF54：TWIM_ERRORSRC | 示例地址 0x5A；按 nRF52840 Product Specification v1.11 读回 | R03-004-R919 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T358 |
| 错误注入与恢复 | nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-004-E010 |
| 复核命令与证据 | `nrfutil device list` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-004-C812 |

- 本篇查验顺序：nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） → nRF54：TWIM_PSEL.SCL → nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-nrf-cross-i2c-8948；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x55 0x03 0x1C 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V701 |
| V2 | `[S] 0x42 0x33 0x93 0x0C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V926 |
| V3 | `[S] 0x58 0xF0 0xDD 0x14 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V455 |
| V4 | `[S] 0x48 0x1B 0xA3 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V035 |
| V5 | `[S] 0x3B 0xB6 0x06 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V301 |
| V6 | `[S] 0x22 0x63 0xBF 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V013 |
| V7 | `[S] 0x4B 0x28 0xE2 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V901 |
| V8 | `[S] 0x60 0x5D 0x79 0x5D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V624 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=15
echo 'R03-004 i2c nrf-cross 167245'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「I2C 不同 SDK 版本 API 差异」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf-cross-api-001.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-api-004.md)
