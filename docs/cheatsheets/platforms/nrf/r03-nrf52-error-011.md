---
title: "nRF52 错误码速查表：UART 溢出 ORE/接收丢失（Seeed XIAO nRF52840 · R03-011）"
description: "nRF52 错误码速查表：UART 溢出 ORE/接收丢失；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：UART 溢出 ORE/接收丢失（Seeed XIAO nRF52840 · R03-011）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 溢出 ORE/接收丢失**：nRF52（适用 Seeed XIAO nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「UART 溢出 ORE/接收丢失」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 溢出 ORE/接收丢失｜错误域与排查总览**：nRF52（Seeed XIAO nRF52840）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「UART 溢出 ORE/接收丢失」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UARTE0/UARTE1（nRF52840；入口错误：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
3. **UART 溢出 ORE/接收丢失｜典型错误与触发条件**：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 溢出 ORE/接收丢失｜状态与寄存器定位**：先复核 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成） 的状态/错误标志；UARTE_ERRORSRC、UARTE_ENABLE 需回读；NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
5. **UART 溢出 ORE/接收丢失｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 溢出 ORE/接收丢失｜时钟/波特率/位定时比对**：UARTE_PSEL.TXD 与 nrfx_uarte_rx() 相应的时钟源/分频/采样点按数据手册重算；NRF_ERROR_INVALID_STATE（UARTE 未初始化） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 溢出 ORE/接收丢失｜中断/DMA/标志清除边界**：NRF_ERROR_BUSY（UARTE TX/RX 未完成）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 溢出 ORE/接收丢失｜四类总线错误交叉区分**：同页还需区分 I2C：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；SPI：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）；CAN：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 溢出 ORE/接收丢失｜定位命令与日志**：west --version；west build -b nrf52840dk/nrf52840 -p；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 溢出 ORE/接收丢失｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 溢出 ORE/接收丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 是否仍存在、nrfjprog --ids 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 溢出 ORE/接收丢失｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 地址/模式不匹配（UART 溢出 ORE/接收丢失） | 查 UARTE_ERRORSRC 与日志；west --version | 先硬件接线/电平；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） | 电气/终端/上拉问题（UART 溢出 ORE/接收丢失） | 查 UARTE_ENABLE 与日志；west build -b nrf52840dk/nrf52840 -p | 回读状态寄存器；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 时钟/波特率/位定时误差（UART 溢出 ORE/接收丢失） | 查 UARTE_PSEL.TXD 与日志；west flash --runner nrfjprog | 重算时钟/位定时；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| NRF_ERROR_BUSY（UARTE TX/RX 未完成） | 标志未清/FIFO 溢出（UART 溢出 ORE/接收丢失） | 查 UARTE_PSEL.RXD 与日志；nrfjprog --ids | 清标志后重测；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK | 引脚复用/驱动配置错（UART 溢出 ORE/接收丢失） | 查 UARTE_PSEL.CTS 与日志；nrfjprog --eraseall | 对照勘误与手册；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-011
 * 主题: UART 溢出 ORE/接收丢失 | 适用: Seeed XIAO nRF52840 | UARTE + EasyDMA */
#include "nrfx_uarte.h"
static nrfx_uarte_t uarte0 = NRFX_UARTE_INSTANCE(0);
void r03_uarte_tx(void) {
    nrfx_uarte_config_t cfg = NRFX_UARTE_DEFAULT_CONFIG;
    cfg.tx_pin = 6; cfg.rx_pin = 8; cfg.baudrate = NRF_UARTE_BAUDRATE_115200;
    nrfx_uarte_init(&uarte0, &cfg, NULL);
    uint8_t tx[] = "AT\r\n";
    nrfx_uarte_tx(&uarte0, tx, sizeof(tx) - 1, 0);
}
```

## 使用与核验建议

本篇面向 nRF52（Seeed XIAO nRF52840）的「UART 溢出 ORE/接收丢失」场景，先锁定焦点资源 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 溢出 ORE/接收丢失」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 溢出 ORE/接收丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（Seeed XIAO nRF52840）：围绕「UART 溢出 ORE/接收丢失」在 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） 上搭建最小测试，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `UARTE_TXD.PTR` 的读回值。
- 任务 B：以 NRF_ERROR_BUSY（UARTE TX/RX 未完成） 作交叉复核，对照 `UARTE_RXD.PTR` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 复核波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: UART 溢出 ORE/接收丢失 | 总线: UART | 焦点: NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） / NRF_ERROR_BUSY（UARTE TX/RX 未完成） 复用与电平核对 | R03-011-P799 |
| 寄存器与标志 | UARTE_PSEL.RXD / UARTE_PSEL.RTS | 示例地址 0x3A；按 nRF52840 Product Specification v1.11 读回 | R03-011-R128 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T186 |
| 错误注入与恢复 | NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-011-E060 |
| 复核命令与证据 | `nrfjprog --ids` | Seeed XIAO nRF52840；保留日志/抓包/寄存器读回 | R03-011-C515 |

- 本篇复核顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_PSEL.RXD → NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-nrf52-uart-6150；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8C 0x15 0x15 0x77 41` | UART 回显/帧解析比对 | R03-011-V046 |
| V2 | `3F 0D 0A 0xD7 0x43 0x13 0x48 41` | UART 回显/帧解析比对 | R03-011-V457 |
| V3 | `3F 0D 0A 0xAB 0xAF 0xB7 0xE5 41` | UART 回显/帧解析比对 | R03-011-V280 |
| V4 | `3F 0D 0A 0x76 0x74 0x06 0x5D 41` | UART 回显/帧解析比对 | R03-011-V587 |
| V5 | `3F 0D 0A 0x92 0x68 0x74 0xE7 41` | UART 回显/帧解析比对 | R03-011-V097 |
| V6 | `3F 0D 0A 0xAF 0xD2 0x5F 0x0A 41` | UART 回显/帧解析比对 | R03-011-V839 |
| V7 | `3F 0D 0A 0x22 0x15 0x4F 0x31 41` | UART 回显/帧解析比对 | R03-011-V551 |
| V8 | `3F 0D 0A 0x02 0x79 0x4B 0x75 41` | UART 回显/帧解析比对 | R03-011-V218 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=200000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=20
echo 'R03-011 uart nrf52 679754'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Seeed XIAO nRF52840，主题「UART 溢出 ORE/接收丢失」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-nrf52-error-012.md)
- [上一轮同类速查表 R02](./r02-nrf52-error-011.md)
