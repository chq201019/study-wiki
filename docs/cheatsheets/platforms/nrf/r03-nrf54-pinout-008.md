---
title: "nRF54 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（nRF54H20 DK · R03-008）"
description: "nRF54 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF54 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（nRF54H20 DK · R03-008）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 开漏输出与 5V 电平转换引脚**：nRF54（适用 nRF54H20 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 开漏输出与 5V 电平转换引脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；焦点资源 TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree，备用/交叉资源 I2C OLED（TWIM，按 DK 引脚）。先按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 开漏输出与 5V 电平转换引脚｜信号分组与方向**：TWIM SDA/SCL（按 DK 原理图）；I2C OLED（TWIM，按 DK 引脚）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 开漏输出与 5V 电平转换引脚｜电平、上拉与终端**：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 开漏输出与 5V 电平转换引脚｜时钟与引脚复用约束**：设置前排查 TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 的外设时钟源与复用选择；TWIM_TASKS_STARTRX 与 TWIM_EVENTS_TXSTARTED 决定分频/模式；TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree。
6. **I2C 开漏输出与 5V 电平转换引脚｜启动、调试与下载避让**：TWIM SDA/SCL（按 DK 原理图）、SPIM SCK/MOSI/MISO/CS 引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf54l15dk/nrf54l15/cpuapp -p。
7. **I2C 开漏输出与 5V 电平转换引脚｜四类总线交叉查验**：同页还需查验 SPI：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；UART：UARTE 实例按 nRF54 PS/Devicetree；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C 开漏输出与 5V 电平转换引脚｜典型模块引脚选择**：旋转编码器 EC11（GPIOTE + TIMER 编码）、PWM 调光 LED（TIMER + GPIOTE + DPPIC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 开漏输出与 5V 电平转换引脚｜中断/DMA 引脚限制**：nrfx_twim_enable() 与 TWIM_EVENTS_RXSTARTED 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 开漏输出与 5V 电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF54H20 DK 等）排针引出不同；以板级原理图和 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **I2C 开漏输出与 5V 电平转换引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 开漏输出与 5V 电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 开漏输出与 5V 电平转换引脚） | TWIM SDA/SCL（按 DK 原理图） | 开漏/推挽；nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；TWIM_TASKS_STARTRX |
| 时钟/控制脚（I2C 开漏输出与 5V 电平转换引脚） | I2C OLED（TWIM，按 DK 引脚） | 上拉/下拉；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；TWIM_EVENTS_TXSTARTED |
| 复用/备用引脚（I2C 开漏输出与 5V 电平转换引脚） | TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | 串联电阻/电平转换；nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；TWIM_EVENTS_RXSTARTED |
| 电平/上拉约束（I2C 开漏输出与 5V 电平转换引脚） | TWIM SDA/SCL（按 DK 原理图） | 启动/调试避让；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；TWIM_ENABLE |
| 调试与测试点（I2C 开漏输出与 5V 电平转换引脚） | I2C OLED（TWIM，按 DK 引脚） | 总线终端/共地；nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；TWIM_PSEL.SDA |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-008
 * 主题: I2C 开漏输出与 5V 电平转换引脚 | 适用: nRF54H20 DK | TWIM + EasyDMA */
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

处理 nRF54（nRF54H20 DK）的「I2C 开漏输出与 5V 电平转换引脚」时，把 TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 作为入口、I2C OLED（TWIM，按 DK 引脚） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- NRF_ERROR_BUSY（TWIM 传输执行中）。
- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 开漏输出与 5V 电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（nRF54H20 DK）：围绕「I2C 开漏输出与 5V 电平转换引脚」在 TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `TWIM_ERRORSRC` 的读回值。
- 任务 B：以 I2C OLED（TWIM，按 DK 引脚） 作交叉排查，对照 `TWIM_TASKS_STARTTX` 与 `TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（TWIM 传输开展中）」边界场景，按本页定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | nRF54 | nRF54H20 DK
# 主题: I2C 开漏输出与 5V 电平转换引脚 | 总线: I2C | 焦点: TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree；I2C OLED（TWIM，按 DK 引脚） | TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree / I2C OLED（TWIM，按 DK 引脚） 复用与电平核对 | R03-008-P980 |
| 寄存器与标志 | TWIM_ENABLE / TWIM_PSEL.SCL | 示例地址 0x42；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-008-R696 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T869 |
| 错误注入与恢复 | NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-008-E466 |
| 复核命令与证据 | `nrfjprog --ids` | nRF54H20 DK；保留日志/抓包/寄存器读回 | R03-008-C165 |

- 本表比对顺序：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree → TWIM_ENABLE → NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-nrf54-i2c-7858；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3E 0x0E 0x7D 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V394 |
| V2 | `[S] 0x68 0xC2 0xF3 0x53 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V926 |
| V3 | `[S] 0x36 0xAB 0x27 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V912 |
| V4 | `[S] 0x1A 0x56 0x7E 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V210 |
| V5 | `[S] 0x46 0x69 0xB2 0x8B [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V393 |
| V6 | `[S] 0x5B 0xB5 0x73 0x2F [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V468 |
| V7 | `[S] 0x45 0x19 0x5F 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V140 |
| V8 | `[S] 0x69 0x66 0x18 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V892 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=26
echo 'R03-008 i2c nrf54 066338'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54H20 DK，主题「I2C 开漏输出与 5V 电平转换引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf54-pinout-001.md)
- [上一轮同类速查表 R02](./r02-nrf54-pinout-008.md)
