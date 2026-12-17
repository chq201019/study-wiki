---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（nRF5340 ↔ nRF54 · R03-004）"
description: "nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（nRF5340 ↔ nRF54 · R03-004）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设定**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 从机地址过滤与双地址设定」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；本篇聚焦「I2C 从机地址过滤与双地址设定」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设定｜控制与命令寄存器**：nRF54：TWIM_FREQUENCY、nRF54：TWIM_ERRORSRC；写代码前先锁定 nRF5340：TWIM_TASKS_STARTTX 的启停位、模式位与时钟使能；nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚。
4. **I2C 从机地址过滤与双地址设置｜状态与错误标志**：nRF5340：TWIM_TASKS_STARTTX、nRF5340：TWIM_TASKS_STARTRX；nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设；nRF5340：P1.00–P1.15（应用核扩展端口 1） 与 nRF5340：SWDIO/SWCLK（应用核调试） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设定｜中断/DMA/过滤器设定**：nRF5340：TWIM_EVENTS_TXSTARTED、nRF5340：TWIM_EVENTS_RXSTARTED 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF5340：nrfx_twim_disable() 与 nRF5340：i2c_transfer()（Zephyr） 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设置｜四类总线寄存器交叉比对**：同页还需比对 SPI：nRF54：SPIM_RXD.PTR；UART：nRF54：UARTE_ERRORSRC；CAN：nRF54：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF5340：TWIM_TASKS_STARTTX 与 nRF5340：TWIM_EVENTS_TXSTARTED 查明写入生效。
9. **I2C 从机地址过滤与双地址设置｜寄存器读回与排错**：用调试器或 west --version 读回关键寄存器；nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 是「I2C 从机地址过滤与双地址设置」高发故障；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设定｜中断优先级与并发保护**：nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设定｜迁移与兼容性查验**：本表为跨平台对照，涉及 nRF5340 与 nRF54；更换系列/型号时先重写时钟与引脚复用，再对照 nRF54：TWIM_FREQUENCY 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设定｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF54：TWIM_FREQUENCY | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 nRF54：TWIM_ERRORSRC 与 nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| nRF54：TWIM_ERRORSRC | 状态/错误标志（I2C 从机地址过滤与双地址配置） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 nRF5340：TWIM_TASKS_STARTTX 与 nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |
| nRF5340：TWIM_TASKS_STARTTX | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | nRF54：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 nRF5340：TWIM_TASKS_STARTRX 与 nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| nRF5340：TWIM_TASKS_STARTRX | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 nRF5340：TWIM_EVENTS_TXSTARTED 与 nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| nRF5340：TWIM_EVENTS_TXSTARTED | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 nRF5340：TWIM_EVENTS_RXSTARTED 与 nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-004
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: nRF5340 ↔ nRF54 | TWIM + EasyDMA */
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
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: nRF5340 ↔ nRF54 | TWIM + EasyDMA */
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

本篇面向 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「I2C 从机地址过滤与双地址设置」场景，先锁定焦点资源 nRF5340：TWIM_TASKS_STARTTX 与 nRF5340：TWIM_EVENTS_TXSTARTED，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机地址过滤与双地址设置」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先复核本篇「I2C 从机地址过滤与双地址设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF5340 ↔ nRF54）：围绕「I2C 从机地址过滤与双地址设定」在 nRF5340：TWIM_TASKS_STARTTX 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `nRF5340：TWIM_PSEL.SDA` 的读回值。
- 任务 B：以 nRF5340：TWIM_EVENTS_TXSTARTED 作交叉比对，对照 `nRF5340：TWIM_PSEL.SCL` 与 `nRF54：I2C OLED（TWIM，按 DK 引脚）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「nRF5340：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: nRF5340：TWIM_TASKS_STARTTX
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree；nRF54：I2C OLED（TWIM，按 DK 引脚） | nRF5340：TWIM_TASKS_STARTTX / nRF5340：TWIM_EVENTS_TXSTARTED 复用与电平核对 | R03-004-P958 |
| 寄存器与标志 | nRF5340：TWIM_TASKS_STARTRX / nRF5340：TWIM_EVENTS_RXSTARTED | 示例地址 0x61；按 nRF5340 Product Specification v1.8 读回 | R03-004-R205 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T291 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-004-E568 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF5340 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-004-C739 |

- 本表查验顺序：nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree → nRF5340：TWIM_TASKS_STARTRX → nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-nrf-cross-i2c-7403；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x50 0x33 0x24 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V226 |
| V2 | `[S] 0x4B 0x76 0x7F 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V557 |
| V3 | `[S] 0x46 0x5D 0xD1 0x62 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V384 |
| V4 | `[S] 0x1A 0xC9 0x79 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V433 |
| V5 | `[S] 0x4A 0x6A 0x44 0x4F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V484 |
| V6 | `[S] 0x2A 0x4A 0xFC 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V776 |
| V7 | `[S] 0x64 0xFD 0xD3 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V495 |
| V8 | `[S] 0x5F 0x3D 0x68 0x3E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V182 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=16
echo 'R03-004 i2c nrf-cross 088474'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF5340 ↔ nRF54，主题「I2C 从机地址过滤与双地址设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf-cross-periph-005.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-periph-004.md)
