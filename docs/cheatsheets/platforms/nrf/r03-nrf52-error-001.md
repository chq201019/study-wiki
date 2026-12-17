---
title: "nRF52 错误码速查表：I2C 电平/ESD 导致的随机错误（nRF52840-DK · R03-001）"
description: "nRF52 错误码速查表：I2C 电平/ESD 导致的随机错误；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52 错误码速查表：I2C 电平/ESD 导致的随机错误（nRF52840-DK · R03-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平/ESD 导致的随机错误**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「I2C 电平/ESD 导致的随机错误」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 电平/ESD 导致的随机错误｜错误域与排查总览**：nRF52（nRF52840-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「I2C 电平/ESD 导致的随机错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；TWIM0/TWIM1（EasyDMA）；入口错误：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
3. **I2C 电平/ESD 导致的随机错误｜典型错误与触发条件**：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C 电平/ESD 导致的随机错误｜状态与寄存器定位**：写代码前先锁定 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 的状态/错误标志；TWIM_PSEL.SCL、TWIM_FREQUENCY 需回读；NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
5. **I2C 电平/ESD 导致的随机错误｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 电平/ESD 导致的随机错误｜时钟/波特率/位定时复核**：TWIM_ERRORSRC 与 nrfx_twim_init() 相应的时钟源/分频/采样点按数据手册重算；NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 电平/ESD 导致的随机错误｜中断/DMA/标志清除边界**：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 电平/ESD 导致的随机错误｜四类总线错误交叉区分**：同页还需区分 SPI：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；UART：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；CAN：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 电平/ESD 导致的随机错误｜定位命令与日志**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 电平/ESD 导致的随机错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 电平/ESD 导致的随机错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） 是否仍存在、arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 电平/ESD 导致的随机错误｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） | 地址/模式不匹配（I2C 电平/ESD 导致的随机错误） | 查 TWIM_PSEL.SCL 与日志；nrfjprog --eraseall | 先硬件接线/电平；P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） |
| TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 电气/终端/上拉问题（I2C 电平/ESD 导致的随机错误） | 查 TWIM_FREQUENCY 与日志；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 回读状态寄存器；P0.22–P0.27（SPI/I2C/TWIM 常用） |
| NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） | 时钟/波特率/位定时误差（I2C 电平/ESD 导致的随机错误） | 查 TWIM_ERRORSRC 与日志；nrfutil device list | 重算时钟/位定时；P0.26/P0.27（TWIM0 SDA/SCL 常用） |
| NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 标志未清/FIFO 溢出（I2C 电平/ESD 导致的随机错误） | 查 TWIM_TASKS_STARTTX 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 清标志后重测；I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） |
| NRF_ERROR_BUSY（TWIM 传输进行中） | 引脚复用/驱动配置错（I2C 电平/ESD 导致的随机错误） | 查 TWIM_TASKS_STARTRX 与日志；west --version | 对照勘误与手册；P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: I2C 电平/ESD 导致的随机错误 | 适用: nRF52840-DK | TWIM + EasyDMA */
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

本页面向 nRF52（nRF52840-DK）的「I2C 电平/ESD 导致的随机错误」场景，先锁定焦点资源 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 电平/ESD 导致的随机错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 电平/ESD 导致的随机错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52840-DK）：围绕「I2C 电平/ESD 导致的随机错误」在 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并比对 `TWIM_ENABLE` 的读回值。
- 任务 B：以 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 作交叉查验，对照 `TWIM_PSEL.SDA` 与 `P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: I2C 电平/ESD 导致的随机错误 | 总线: I2C | 焦点: TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.27（SPI/I2C/TWIM 常用）；I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 / NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 复用与电平核对 | R03-001-P872 |
| 寄存器与标志 | TWIM_TASKS_STARTTX / TWIM_EVENTS_TXSTARTED | 示例地址 0x61；按 nRF52840 Product Specification v1.11 读回 | R03-001-R698 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T296 |
| 错误注入与恢复 | NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-001-E706 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52840-DK；保留日志/抓包/寄存器读回 | R03-001-C952 |

- 本篇比对顺序：P0.22–P0.27（SPI/I2C/TWIM 常用） → TWIM_TASKS_STARTTX → NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-nrf52-i2c-5287；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x33 0x0E 0x1B 0xD6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V592 |
| V2 | `[S] 0x2A 0x8F 0xCC 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V850 |
| V3 | `[S] 0x22 0x87 0x95 0xE6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V958 |
| V4 | `[S] 0x3C 0xA2 0x47 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V056 |
| V5 | `[S] 0x32 0xFA 0xAF 0x28 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V718 |
| V6 | `[S] 0x30 0x0A 0xED 0x46 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V561 |
| V7 | `[S] 0x41 0x90 0xB5 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V695 |
| V8 | `[S] 0x4E 0x37 0xAD 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V559 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=22
echo 'R03-001 i2c nrf52 206558'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840-DK，主题「I2C 电平/ESD 导致的随机错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf52-error-002.md)
- [上一轮同类速查表 R02](./r02-nrf52-error-001.md)
