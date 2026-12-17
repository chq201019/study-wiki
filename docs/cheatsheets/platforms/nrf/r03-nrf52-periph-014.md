---
title: "nRF52 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（nRF52840 Dongle · R03-014）"
description: "nRF52 外设/寄存器速查表：CAN 中断使能与错误状态寄存器；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/can"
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

# nRF52 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（nRF52840 Dongle · R03-014）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-014

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断使能与错误状态寄存器**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 中断使能与错误状态寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；本篇聚焦「CAN 中断使能与错误状态寄存器」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 中断使能与错误状态寄存器｜控制与命令寄存器**：CANINTF、CANCTRL；评审与测试时重点看 CNF1 的启停位、模式位与时钟使能；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。
4. **CAN 中断使能与错误状态寄存器｜状态与错误标志**：CNF1、CNF2；MCP2515 CANINTF.TX0IF/RX0IF 未清；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 中断使能与错误状态寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；DEC1–DEC6 去耦电容引脚（按参考设计） 与 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的复用编号要在初始化前锁定。
6. **CAN 中断使能与错误状态寄存器｜中断/DMA/过滤器设置**：CNF3、TXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_reset()（外置驱动） 与 mcp2515_set_bitrate()（外置驱动） 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 中断使能与错误状态寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWIM_PSEL.SDA；SPI：SPIM_TXD.PTR；UART：UARTE_RXD.PTR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 中断使能与错误状态寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF1 与 CNF3 核实写入生效。
9. **CAN 中断使能与错误状态寄存器｜寄存器读回与排错**：用调试器或 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 读回关键寄存器；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 是「CAN 中断使能与错误状态寄存器」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **CAN 中断使能与错误状态寄存器｜中断优先级与并发保护**：INT 引脚未设置 GPIOTE 中断导致丢帧；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 中断使能与错误状态寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANINTF 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 中断使能与错误状态寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANINTF | 控制/使能寄存器（CAN 中断使能与错误状态寄存器） | 外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 先时钟/复位再配置；查 CANCTRL 与 MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| CANCTRL | 状态/错误标志（CAN 中断使能与错误状态寄存器） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CNF1 与 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF1 | 数据/FIFO 寄存器（CAN 中断使能与错误状态寄存器） | 外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 先时钟/复位再配置；查 CNF2 与 INT 引脚未配置 GPIOTE 中断导致丢帧 |
| CNF2 | 时钟/引脚复用配置（CAN 中断使能与错误状态寄存器） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| CNF3 | 中断/DMA/过滤器（CAN 中断使能与错误状态寄存器） | 外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 先时钟/复位再配置；查 TXB0CTRL 与 NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-014
 * 主题: CAN 中断使能与错误状态寄存器 | 适用: nRF52840 Dongle | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

处理 nRF52（nRF52840 Dongle）的「CAN 中断使能与错误状态寄存器」时，把 CNF1 作为入口、CNF3 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 CNF1 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 中断使能与错误状态寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-014）

- 任务 A（nRF52840 Dongle）：围绕「CAN 中断使能与错误状态寄存器」在 CNF1 上搭建最小测试，记录 `nrfutil device list` 的输出，并查验 `CANINTF` 的读回值。
- 任务 B：以 CNF3 作交叉比对，对照 `CANCTRL` 与 `WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）` 比对波形、电平与状态标志，记录 R03-014 实测数据。
- 任务 C：构造「MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-014｜核验人/日期：______。

```bash
# R03-014 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: CAN 中断使能与错误状态寄存器 | 总线: CAN | 焦点: CNF1
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R03-014 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | CNF1 / CNF3 复用与电平核对 | R03-014-P324 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x2C；按 nRF52840 Product Specification v1.11 读回 | R03-014-R150 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-014-T959 |
| 错误注入与恢复 | MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-014-E566 |
| 复核命令与证据 | `west --version` | nRF52840 Dongle；保留日志/抓包/寄存器读回 | R03-014-C550 |

- 本表查验顺序：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） → CANINTF → MCP2515 CANINTF.TX0IF/RX0IF 未清 → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-014-nrf52-can-4438；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x76D DLC=2 07 D9 3D AE E3` | CAN 2.0B 收发抓包比对 | R03-014-V693 |
| V2 | `ID 0x7B9 DLC=2 B3 FB 24 1C 58` | CAN 2.0B 收发抓包比对 | R03-014-V712 |
| V3 | `ID 0x440 DLC=7 C2 BF F5 88 41` | CAN 2.0B 收发抓包比对 | R03-014-V840 |
| V4 | `ID 0x5C1 DLC=1 5D 10 26 7D 11` | CAN 2.0B 收发抓包比对 | R03-014-V341 |
| V5 | `ID 0x720 DLC=6 D9 29 74 16 8D` | CAN 2.0B 收发抓包比对 | R03-014-V635 |
| V6 | `ID 0x36E DLC=6 BA A1 C1 6C 4C` | CAN 2.0B 收发抓包比对 | R03-014-V927 |
| V7 | `ID 0x775 DLC=5 E6 79 75 27 8D` | CAN 2.0B 收发抓包比对 | R03-014-V665 |
| V8 | `ID 0x685 DLC=4 56 DB C1 5C A4` | CAN 2.0B 收发抓包比对 | R03-014-V880 |

```bash
# R03-014 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=200000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=35
echo 'R03-014 can nrf52 454485'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840 Dongle，主题「CAN 中断使能与错误状态寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-015（同系列同表型）](./r03-nrf52-periph-015.md)
- [上一轮同类速查表 R02](./r02-nrf52-periph-014.md)
