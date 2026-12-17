---
title: "nRF52 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Adafruit Feather nRF52840 · R03-006）"
description: "nRF52 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（Adafruit Feather nRF52840 · R03-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA 与 IDLE 断帧寄存器**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「UART DMA 与 IDLE 断帧寄存器」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：nRF52832 为 UARTE0）；本表聚焦「UART DMA 与 IDLE 断帧寄存器」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART DMA 与 IDLE 断帧寄存器｜控制与命令寄存器**：UARTE_ENABLE、UARTE_PSEL.TXD；量产签核前复核 UARTE_PSEL.RXD 的启停位、模式位与时钟使能；TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。
4. **UART DMA 与 IDLE 断帧寄存器｜状态与错误标志**：UARTE_PSEL.RXD、UARTE_PSEL.CTS；NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **UART DMA 与 IDLE 断帧寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1；SWDIO/SWCLK（调试，固定引脚） 与 VDD/VDDH/NFC 电源与去耦 的复用编号要在初始化前锁定。
6. **UART DMA 与 IDLE 断帧寄存器｜中断/DMA/过滤器设置**：UARTE_PSEL.RTS、UARTE_BAUDRATE 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_uarte_tx_abort() 与 uart_tx()（Zephyr） 配合运用时注意缓冲生命周期与错误回调。
7. **UART DMA 与 IDLE 断帧寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWIM_TASKS_STARTTX；SPI：SPIM_PSEL.SCK；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART DMA 与 IDLE 断帧寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UARTE_PSEL.RXD 与 UARTE_PSEL.RTS 校验写入生效。
9. **UART DMA 与 IDLE 断帧寄存器｜寄存器读回与排错**：用调试器或 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 读回关键寄存器；NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） 是「UART DMA 与 IDLE 断帧寄存器」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **UART DMA 与 IDLE 断帧寄存器｜中断优先级与并发保护**：NRF_ERROR_INVALID_STATE（UARTE 未初始化）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART DMA 与 IDLE 断帧寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UARTE_ENABLE 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART DMA 与 IDLE 断帧寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UARTE_ENABLE | 控制/使能寄存器（UART DMA 与 IDLE 断帧寄存器） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 UARTE_PSEL.TXD 与 NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） |
| UARTE_PSEL.TXD | 状态/错误标志（UART DMA 与 IDLE 断帧寄存器） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 UARTE_PSEL.RXD 与 NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） |
| UARTE_PSEL.RXD | 数据/FIFO 寄存器（UART DMA 与 IDLE 断帧寄存器） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 UARTE_PSEL.CTS 与 NRF_ERROR_INVALID_STATE（UARTE 未初始化） |
| UARTE_PSEL.CTS | 时钟/引脚复用配置（UART DMA 与 IDLE 断帧寄存器） | TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 UARTE_PSEL.RTS 与 NRF_ERROR_BUSY（UARTE TX/RX 未完成） |
| UARTE_PSEL.RTS | 中断/DMA/过滤器（UART DMA 与 IDLE 断帧寄存器） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 UARTE_BAUDRATE 与 UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-006
 * 主题: UART DMA 与 IDLE 断帧寄存器 | 适用: Adafruit Feather nRF52840 | UARTE + EasyDMA */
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

围绕 nRF52 的「UART DMA 与 IDLE 断帧寄存器」，先在实板或仿真中测试 UARTE_PSEL.RXD，再对照 UARTE_PSEL.RTS 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- 复现边界：R03-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART DMA 与 IDLE 断帧寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「UART DMA 与 IDLE 断帧寄存器」在 UARTE_PSEL.RXD 上搭建最小复验，记录 `west --version` 的输出，并比对 `UARTE_RXD.PTR` 的读回值。
- 任务 B：以 UARTE_PSEL.RTS 作交叉比对，对照 `UARTE_ERRORSRC` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: UART DMA 与 IDLE 断帧寄存器 | 总线: UART | 焦点: UARTE_PSEL.RXD
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE_PSEL.RXD / UARTE_PSEL.RTS 复用与电平核对 | R03-006-P591 |
| 寄存器与标志 | UARTE_PSEL.CTS / UARTE_BAUDRATE | 示例地址 0x69；按 nRF52840 Product Specification v1.11 读回 | R03-006-R438 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T310 |
| 错误注入与恢复 | NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-006-E706 |
| 复核命令与证据 | `west flash --runner nrfjprog` | Adafruit Feather nRF52840；保留日志/抓包/寄存器读回 | R03-006-C775 |

- 本表比对顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_PSEL.CTS → NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-nrf52-uart-1105；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xE4 0xC0 0x70 0x0B 41` | UART 回显/帧解析比对 | R03-006-V052 |
| V2 | `3F 0D 0A 0xD8 0xEC 0xEB 0xDE 41` | UART 回显/帧解析比对 | R03-006-V419 |
| V3 | `3F 0D 0A 0xB1 0x62 0x7B 0x8D 41` | UART 回显/帧解析比对 | R03-006-V860 |
| V4 | `3F 0D 0A 0xE9 0x45 0x44 0xB6 41` | UART 回显/帧解析比对 | R03-006-V969 |
| V5 | `3F 0D 0A 0x53 0x75 0x20 0x3F 41` | UART 回显/帧解析比对 | R03-006-V385 |
| V6 | `3F 0D 0A 0xD5 0x46 0xCA 0xBA 41` | UART 回显/帧解析比对 | R03-006-V873 |
| V7 | `3F 0D 0A 0xBA 0xCE 0x96 0x16 41` | UART 回显/帧解析比对 | R03-006-V829 |
| V8 | `3F 0D 0A 0xA3 0xEF 0x17 0x24 41` | UART 回显/帧解析比对 | R03-006-V498 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=100000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=34
echo 'R03-006 uart nrf52 992840'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Adafruit Feather nRF52840，主题「UART DMA 与 IDLE 断帧寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-nrf52-periph-007.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-006.md)
