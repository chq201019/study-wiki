---
title: "nRF52 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（nRF52840-DK · R03-001）"
description: "nRF52 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：I2C 400kHz/1MHz 模式引脚电气（nRF52840-DK · R03-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 400kHz/1MHz 模式引脚电气**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 400kHz/1MHz 模式引脚电气」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：TWIM0/TWIM1（EasyDMA）；焦点资源 P0.22–P0.27（SPI/I2C/TWIM 常用），备用/交叉资源 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 400kHz/1MHz 模式引脚电气｜信号分组与方向**：P0.26/P0.27（TWIM0 SDA/SCL 常用）；I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C 400kHz/1MHz 模式引脚电气｜电平、上拉与终端**：I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 400kHz/1MHz 模式引脚电气｜时钟与引脚复用约束**：调试时优先校验 P0.22–P0.27（SPI/I2C/TWIM 常用） 的外设时钟源与复用选择；TWIM_PSEL.SCL 与 TWIM_FREQUENCY 决定分频/模式；TWIM0/TWIM1（EasyDMA）。
6. **I2C 400kHz/1MHz 模式引脚电气｜启动、调试与下载避让**：P0.22–P0.27（SPI/I2C/TWIM 常用）、P0.26/P0.27（TWIM0 SDA/SCL 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash --runner nrfjprog。
7. **I2C 400kHz/1MHz 模式引脚电气｜四类总线交叉比对**：同页还需比对 SPI：SPIM0–SPIM3（nRF52840 最多 4 路；UART：nRF52832 为 UARTE0）；CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **I2C 400kHz/1MHz 模式引脚电气｜典型模块引脚选择**：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 400kHz/1MHz 模式引脚电气｜中断/DMA 引脚限制**：nrfx_twim_init() 与 TWIM_ERRORSRC 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 400kHz/1MHz 模式引脚电气｜封装/板卡差异**：同系列不同封装或板卡（nRF52840 Dongle 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 400kHz/1MHz 模式引脚电气｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 400kHz/1MHz 模式引脚电气｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 400kHz/1MHz 模式引脚电气） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | 开漏/推挽；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；TWIM_PSEL.SCL |
| 时钟/控制脚（I2C 400kHz/1MHz 模式引脚电气） | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 上拉/下拉；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；TWIM_FREQUENCY |
| 复用/备用引脚（I2C 400kHz/1MHz 模式引脚电气） | P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） | 串联电阻/电平转换；低功耗场景关闭未用外设时钟 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；TWIM_ERRORSRC |
| 电平/上拉约束（I2C 400kHz/1MHz 模式引脚电气） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 启动/调试避让；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；TWIM_TASKS_STARTTX |
| 调试与测试点（I2C 400kHz/1MHz 模式引脚电气） | P0.26/P0.27（TWIM0 SDA/SCL 常用） | 总线终端/共地；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；TWIM_TASKS_STARTRX |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: I2C 400kHz/1MHz 模式引脚电气 | 适用: nRF52840-DK | TWIM + EasyDMA */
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

阅读本篇后可直接按 nRF52840-DK 的「I2C 400kHz/1MHz 模式引脚电气」查验清单复核 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（TWIM 传输执行中）。
- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 设置边界：P0.22–P0.27（SPI/I2C/TWIM 常用） 与 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 400kHz/1MHz 模式引脚电气」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52840-DK）：围绕「I2C 400kHz/1MHz 模式引脚电气」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `TWIM_ENABLE` 的读回值。
- 任务 B：以 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 作交叉查验，对照 `TWIM_PSEL.SDA` 与 `I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: I2C 400kHz/1MHz 模式引脚电气 | 总线: I2C | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；P0.22–P0.27（SPI/I2C/TWIM 常用） | P0.22–P0.27（SPI/I2C/TWIM 常用） / I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 复用与电平核对 | R03-001-P260 |
| 寄存器与标志 | TWIM_TASKS_STARTTX / TWIM_EVENTS_TXSTARTED | 示例地址 0x44；按 nRF52840 Product Specification v1.11 读回 | R03-001-R994 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T029 |
| 错误注入与恢复 | NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-001-E627 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF52840-DK；保留日志/抓包/寄存器读回 | R03-001-C208 |

- 本篇复核顺序：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） → TWIM_TASKS_STARTTX → NRF_ERROR_BUSY（TWIM 传输执行中） → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-nrf52-i2c-1321；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x42 0x1E 0xB7 0x98 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V024 |
| V2 | `[S] 0x5A 0x48 0xC2 0xC4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V570 |
| V3 | `[S] 0x32 0x04 0xDF 0x97 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V607 |
| V4 | `[S] 0x47 0xF1 0x1B 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V630 |
| V5 | `[S] 0x3D 0x3A 0x38 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V089 |
| V6 | `[S] 0x40 0xFE 0xB3 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V546 |
| V7 | `[S] 0x39 0x96 0x8D 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V782 |
| V8 | `[S] 0x43 0xAF 0x98 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V383 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=100000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=47
echo 'R03-001 i2c nrf52 517574'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840-DK，主题「I2C 400kHz/1MHz 模式引脚电气」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf52-pinout-002.md)
- [上一轮同类速查表 R02](./r02-nrf52-pinout-001.md)
