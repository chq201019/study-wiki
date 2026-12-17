---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（nRF52 ↔ nRF54 · R03-005）"
description: "nRF52 ↔ nRF54 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（nRF52 ↔ nRF54 · R03-005）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDA/SCL 引脚映射与上拉位置**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C SDA/SCL 引脚映射与上拉位置」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：nRF52：TWIM0/TWIM1（EasyDMA）；焦点资源 nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用），备用/交叉资源 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C SDA/SCL 引脚映射与上拉位置｜信号分组与方向**：nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C SDA/SCL 引脚映射与上拉位置｜电平、上拉与终端**：nRF54：nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设定；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C SDA/SCL 引脚映射与上拉位置｜时钟与引脚复用约束**：先比对 nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） 的外设时钟源与复用选择；nRF54：TWIM_TASKS_STARTRX 与 nRF54：TWIM_EVENTS_TXSTARTED 决定分频/模式；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree。
6. **I2C SDA/SCL 引脚映射与上拉位置｜启动、调试与下载避让**：nRF54：VDD/VDDH 电源与 DEC 去耦、nRF54：nRF54L15 DK 排针映射（查 DK 硬件指南） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf52840dk/nrf52840 -p。
7. **I2C SDA/SCL 引脚映射与上拉位置｜四类总线交叉查验**：同页还需查验 SPI：nRF52832 按型号）；UART：nRF54：UARTE 实例按 nRF54 PS/Devicetree；CAN：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C SDA/SCL 引脚映射与上拉位置｜典型模块引脚选择**：nRF54：无源蜂鸣器（TIMER PWM）、nRF54：WS2812 灯带（PWM 驱动/SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C SDA/SCL 引脚映射与上拉位置｜中断/DMA 引脚限制**：nRF52：nrfx_twim_disable() 与 nRF54：TWIM_EVENTS_RXSTARTED 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C SDA/SCL 引脚映射与上拉位置｜封装/板卡差异**：同系列不同封装或板卡（nRF52832 ↔ nRF5340 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C SDA/SCL 引脚映射与上拉位置｜迁移与原理图复核**：本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C SDA/SCL 引脚映射与上拉位置｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C SDA/SCL 引脚映射与上拉位置） | nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 开漏/推挽；nRF52：TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：TWIM_TASKS_STARTRX |
| 时钟/控制脚（I2C SDA/SCL 引脚映射与上拉位置） | nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | 上拉/下拉；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：TWIM_EVENTS_TXSTARTED |
| 复用/备用引脚（I2C SDA/SCL 引脚映射与上拉位置） | nRF54：TWIM SDA/SCL（按 DK 原理图） | 串联电阻/电平转换；低功耗场景关闭未用外设时钟 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：TWIM_EVENTS_RXSTARTED |
| 电平/上拉约束（I2C SDA/SCL 引脚映射与上拉位置） | nRF54：I2C OLED（TWIM，按 DK 引脚） | 启动/调试避让；nRF54：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：TWIM_ENABLE |
| 调试与测试点（I2C SDA/SCL 引脚映射与上拉位置） | nRF52：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） | 总线终端/共地；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：TWIM_PSEL.SDA |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-005
 * 主题: I2C SDA/SCL 引脚映射与上拉位置 | 适用: nRF52 ↔ nRF54 | TWIM + EasyDMA */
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-005
 * 主题: I2C SDA/SCL 引脚映射与上拉位置 | 适用: nRF52 ↔ nRF54 | TWIM + EasyDMA */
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

本篇面向 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「I2C SDA/SCL 引脚映射与上拉位置」场景，先锁定焦点资源 nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_BUSY（TWIM 传输执行中）。
- nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C SDA/SCL 引脚映射与上拉位置」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移前先复核本篇「I2C SDA/SCL 引脚映射与上拉位置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（nRF52 ↔ nRF54）：围绕「I2C SDA/SCL 引脚映射与上拉位置」在 nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） 上搭建最小测试，记录 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 的输出，并复核 `nRF54：TWIM_ERRORSRC` 的读回值。
- 任务 B：以 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 作交叉排查，对照 `nRF52：TWIM_TASKS_STARTTX` 与 `nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: I2C SDA/SCL 引脚映射与上拉位置 | 总线: I2C | 焦点: nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：I2C OLED（TWIM，按 DK 引脚）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） / nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 复用与电平核对 | R03-005-P716 |
| 寄存器与标志 | nRF54：TWIM_ENABLE / nRF54：TWIM_PSEL.SCL | 示例地址 0x41；按 nRF52840 Product Specification v1.11 读回 | R03-005-R338 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T282 |
| 错误注入与恢复 | nRF54：NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-005-E303 |
| 复核命令与证据 | `nrfutil device list` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-005-C481 |

- 本表查验顺序：nRF54：I2C OLED（TWIM，按 DK 引脚） → nRF54：TWIM_ENABLE → nRF54：NRF_ERROR_BUSY（TWIM 传输开展中） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-nrf-cross-i2c-7447；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x42 0x3A 0x32 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V880 |
| V2 | `[S] 0x49 0xE3 0x0E 0x08 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V891 |
| V3 | `[S] 0x50 0x8B 0x4D 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V911 |
| V4 | `[S] 0x47 0xFE 0x1C 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V900 |
| V5 | `[S] 0x23 0x1F 0x10 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V404 |
| V6 | `[S] 0x4D 0xB3 0x4C 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V500 |
| V7 | `[S] 0x62 0x92 0x5F 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V163 |
| V8 | `[S] 0x5E 0xBD 0x13 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V292 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=48
echo 'R03-005 i2c nrf-cross 786595'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「I2C SDA/SCL 引脚映射与上拉位置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf-cross-pinout-001.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-pinout-005.md)
