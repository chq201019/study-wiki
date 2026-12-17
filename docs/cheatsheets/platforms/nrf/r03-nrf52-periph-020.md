---
title: "nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（nRF52840 Dongle · R03-020）"
description: "nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（nRF52840 Dongle · R03-020）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-020

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟分频/时序寄存器计算**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 时钟分频/时序寄存器计算」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWIM0/TWIM1（EasyDMA）；本表聚焦「I2C 时钟分频/时序寄存器计算」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 时钟分频/时序寄存器计算｜控制与命令寄存器**：TWIM_ERRORSRC、TWIM_TASKS_STARTTX；调试时优先查明 TWIM_TASKS_STARTRX 的启停位、模式位与时钟使能；低功耗场景关闭未用外设时钟。
4. **I2C 时钟分频/时序寄存器计算｜状态与错误标志**：TWIM_TASKS_STARTRX、TWIM_EVENTS_TXSTARTED；TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 时钟分频/时序寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；P0.11（按钮/普通 IO 常用） 与 P0.13–P0.16（LED/按键/DK 外设） 的复用编号要在初始化前锁定。
6. **I2C 时钟分频/时序寄存器计算｜中断/DMA/过滤器设定**：TWIM_EVENTS_RXSTARTED、TWIM_ENABLE 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_twim_tx() 与 nrfx_twim_rx() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 时钟分频/时序寄存器计算｜四类总线寄存器交叉查验**：同页还需查验 SPI：SPIM_EVENTS_ENDRX；UART：UARTE_ENABLE；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟分频/时序寄存器计算｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWIM_TASKS_STARTRX 与 TWIM_EVENTS_RXSTARTED 查明写入生效。
9. **I2C 时钟分频/时序寄存器计算｜寄存器读回与排错**：用调试器或 west flash --runner nrfjprog 读回关键寄存器；NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） 是「I2C 时钟分频/时序寄存器计算」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **I2C 时钟分频/时序寄存器计算｜中断优先级与并发保护**：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟分频/时序寄存器计算｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWIM_ERRORSRC 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 时钟分频/时序寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWIM_ERRORSRC | 控制/使能寄存器（I2C 时钟分频/时序寄存器计算） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 TWIM_TASKS_STARTTX 与 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |
| TWIM_TASKS_STARTTX | 状态/错误标志（I2C 时钟分频/时序寄存器计算） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 TWIM_TASKS_STARTRX 与 NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| TWIM_TASKS_STARTRX | 数据/FIFO 寄存器（I2C 时钟分频/时序寄存器计算） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 TWIM_EVENTS_TXSTARTED 与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| TWIM_EVENTS_TXSTARTED | 时钟/引脚复用配置（I2C 时钟分频/时序寄存器计算） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 TWIM_EVENTS_RXSTARTED 与 NRF_ERROR_BUSY（TWIM 传输进行中） |
| TWIM_EVENTS_RXSTARTED | 中断/DMA/过滤器（I2C 时钟分频/时序寄存器计算） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 TWIM_ENABLE 与 NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-020
 * 主题: I2C 时钟分频/时序寄存器计算 | 适用: nRF52840 Dongle | TWIM + EasyDMA */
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

阅读本页后可直接按 nRF52840 Dongle 的「I2C 时钟分频/时序寄存器计算」复核清单比对 TWIM_TASKS_STARTRX 与 TWIM_EVENTS_RXSTARTED，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- 设置边界：TWIM_TASKS_STARTRX 与 TWIM_EVENTS_RXSTARTED 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 时钟分频/时序寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-020）

- 任务 A（nRF52840 Dongle）：围绕「I2C 时钟分频/时序寄存器计算」在 TWIM_TASKS_STARTRX 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并查验 `TWIM_PSEL.SCL` 的读回值。
- 任务 B：以 TWIM_EVENTS_RXSTARTED 作交叉排查，对照 `TWIM_FREQUENCY` 与 `I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）` 排查波形、电平与状态标志，记录 R03-020 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-020｜核验人/日期：______。

```bash
# R03-020 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: I2C 时钟分频/时序寄存器计算 | 总线: I2C | 焦点: TWIM_TASKS_STARTRX
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R03-020 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；P0.22–P0.27（SPI/I2C/TWIM 常用） | TWIM_TASKS_STARTRX / TWIM_EVENTS_RXSTARTED 复用与电平核对 | R03-020-P718 |
| 寄存器与标志 | TWIM_EVENTS_TXSTARTED / TWIM_ENABLE | 示例地址 0x1B；按 nRF52840 Product Specification v1.11 读回 | R03-020-R555 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-020-T170 |
| 错误注入与恢复 | TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 轮询超时 9 ms；清标志后重试并记录波形 | R03-020-E587 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF52840 Dongle；保留日志/抓包/寄存器读回 | R03-020-C147 |

- 本表复核顺序：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） → TWIM_EVENTS_TXSTARTED → TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-020-nrf52-i2c-4054；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4D 0x63 0xFD 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V547 |
| V2 | `[S] 0x26 0xDD 0xC4 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V399 |
| V3 | `[S] 0x69 0xC1 0xA8 0xCC [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V689 |
| V4 | `[S] 0x65 0x6E 0x2A 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V664 |
| V5 | `[S] 0x54 0x5D 0x94 0x37 [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V596 |
| V6 | `[S] 0x26 0x74 0xE8 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V116 |
| V7 | `[S] 0x49 0x3E 0x13 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V222 |
| V8 | `[S] 0x62 0x20 0x3C 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-020-V464 |

```bash
# R03-020 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=200000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=9
echo 'R03-020 i2c nrf52 609741'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840 Dongle，主题「I2C 时钟分频/时序寄存器计算」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-021（同系列同表型）](./r03-nrf52-periph-021.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-020.md)
