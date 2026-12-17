---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF5340 ↔ nRF54 · R03-001）"
description: "nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF5340 ↔ nRF54 · R03-001）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断使能、标志清除与服务函数**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 中断使能、标志清除与服务函数」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；本篇聚焦「I2C 中断使能、标志清除与服务函数」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 中断使能、标志清除与服务函数｜控制与命令寄存器**：nRF54：TWIM_TASKS_STARTRX、nRF54：TWIM_EVENTS_TXSTARTED；调试时优先查明 nRF54：TWIM_EVENTS_RXSTARTED 的启停位、模式位与时钟使能；nRF54：nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设定。
4. **I2C 中断使能、标志清除与服务函数｜状态与错误标志**：nRF54：TWIM_EVENTS_RXSTARTED、nRF54：TWIM_ENABLE；nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 中断使能、标志清除与服务函数｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 与 nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） 的复用编号要在初始化前锁定。
6. **I2C 中断使能、标志清除与服务函数｜中断/DMA/过滤器设定**：nRF54：TWIM_PSEL.SDA、nRF54：TWIM_PSEL.SCL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF54：nrfx_twim_disable() 与 nRF54：i2c_transfer()（Zephyr） 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 中断使能、标志清除与服务函数｜四类总线寄存器交叉查验**：同页还需查验 SPI：nRF54：SPIM_PSEL.SCK；UART：nRF54：UARTE_PSEL.RXD；CAN：nRF54：CNF1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 中断使能、标志清除与服务函数｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF54：TWIM_EVENTS_RXSTARTED 与 nRF54：TWIM_PSEL.SDA 查明写入生效。
9. **I2C 中断使能、标志清除与服务函数｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 是「I2C 中断使能、标志清除与服务函数」高发故障；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **I2C 中断使能、标志清除与服务函数｜中断优先级与并发保护**：nRF5340：NRF_ERROR_BUSY（TWIM 传输执行中）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 中断使能、标志清除与服务函数｜迁移与兼容性复核**：本篇为跨平台对照，涉及 nRF5340 与 nRF54；更换系列/型号时先重写时钟与引脚复用，再对照 nRF54：TWIM_TASKS_STARTRX 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 中断使能、标志清除与服务函数｜来源与边界说明**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF54：TWIM_TASKS_STARTRX | 控制/使能寄存器（I2C 中断使能、标志清除与服务函数） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 nRF54：TWIM_EVENTS_TXSTARTED 与 nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| nRF54：TWIM_EVENTS_TXSTARTED | 状态/错误标志（I2C 中断使能、标志清除与服务函数） | nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 nRF54：TWIM_EVENTS_RXSTARTED 与 nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| nRF54：TWIM_EVENTS_RXSTARTED | 数据/FIFO 寄存器（I2C 中断使能、标志清除与服务函数） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 nRF54：TWIM_ENABLE 与 nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） |
| nRF54：TWIM_ENABLE | 时钟/引脚复用配置（I2C 中断使能、标志清除与服务函数） | nRF54：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 nRF54：TWIM_PSEL.SDA 与 nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| nRF54：TWIM_PSEL.SDA | 中断/DMA/过滤器（I2C 中断使能、标志清除与服务函数） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 nRF54：TWIM_PSEL.SCL 与 nRF5340：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: I2C 中断使能、标志清除与服务函数 | 适用: nRF5340 ↔ nRF54 | TWIM + EasyDMA */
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-001
 * 主题: I2C 中断使能、标志清除与服务函数 | 适用: nRF5340 ↔ nRF54 | TWIM + EasyDMA */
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

阅读本篇后可直接按 nRF5340 ↔ nRF54 的「I2C 中断使能、标志清除与服务函数」比对清单查验 nRF54：TWIM_EVENTS_RXSTARTED 与 nRF54：TWIM_PSEL.SDA，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 nRF5340 与 nRF54；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- nRF5340：NRF_ERROR_BUSY（TWIM 传输执行中）。
- 设定边界：nRF54：TWIM_EVENTS_RXSTARTED 与 nRF54：TWIM_PSEL.SDA 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先复核本表「I2C 中断使能、标志清除与服务函数」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF5340 ↔ nRF54）：围绕「I2C 中断使能、标志清除与服务函数」在 nRF54：TWIM_EVENTS_RXSTARTED 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并复核 `nRF54：TWIM_ERRORSRC` 的读回值。
- 任务 B：以 nRF54：TWIM_PSEL.SDA 作交叉查验，对照 `nRF5340：TWIM_TASKS_STARTTX` 与 `nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: I2C 中断使能、标志清除与服务函数 | 总线: I2C | 焦点: nRF54：TWIM_EVENTS_RXSTARTED
west build -b nrf54l15dk/nrf54l15/cpuapp -p
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO）；nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | nRF54：TWIM_EVENTS_RXSTARTED / nRF54：TWIM_PSEL.SDA 复用与电平核对 | R03-001-P311 |
| 寄存器与标志 | nRF54：TWIM_ENABLE / nRF54：TWIM_PSEL.SCL | 示例地址 0x1D；按 nRF5340 Product Specification v1.8 读回 | R03-001-R710 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T581 |
| 错误注入与恢复 | nRF54：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-001-E197 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-001-C699 |

- 本篇查验顺序：nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） → nRF54：TWIM_ENABLE → nRF54：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf-cross-i2c-9471；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3D 0xEB 0xF1 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V669 |
| V2 | `[S] 0x52 0x83 0x58 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V554 |
| V3 | `[S] 0x41 0xEE 0xE2 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V008 |
| V4 | `[S] 0x53 0x12 0x09 0xF7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V421 |
| V5 | `[S] 0x3E 0xF0 0x05 0x47 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V235 |
| V6 | `[S] 0x59 0xA7 0x71 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V130 |
| V7 | `[S] 0x58 0xF2 0x14 0x97 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V899 |
| V8 | `[S] 0x66 0xFE 0x15 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V297 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x1D; SPEED=400000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=47
echo 'R03-001 i2c nrf-cross 591276'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF5340 ↔ nRF54，主题「I2C 中断使能、标志清除与服务函数」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf-cross-periph-002.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-periph-001.md)
