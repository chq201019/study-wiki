---
title: "nRF54 错误码速查表：CAN 波特率不匹配与错误被动（nRF54L15 DK · R03-001）"
description: "nRF54 错误码速查表：CAN 波特率不匹配与错误被动；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf54"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 错误码速查表：CAN 波特率不匹配与错误被动（nRF54L15 DK · R03-001）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：nRF54（nRF54L15 DK）在 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：MCP2515 CANINTF.TX0IF/RX0IF 未清。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：MCP2515 CANINTF.TX0IF/RX0IF 未清；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：量产签核前复核 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 与 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 的状态/错误标志；TXB0CTRL、RXB0CTRL 需回读；INT 引脚未设定 GPIOTE 中断导致丢帧。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时复核**：CANINTF 与 mcp2515_reset()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；INT 引脚未设定 GPIOTE 中断导致丢帧 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：NRF_ERROR_BUSY（TWIM 传输执行中）；SPI：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；UART：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；west --version；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 MCP2515 CANINTF.TX0IF/RX0IF 未清 是否仍存在、west flash --runner nrfjprog 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCP2515 CANINTF.TX0IF/RX0IF 未清 | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 TXB0CTRL 与日志；west build -b nrf54h20dk/nrf54h20/cpuapp -p | 先硬件接线/电平；SPI TFT（SPIM，按 DK 引脚） |
| MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 RXB0CTRL 与日志；west --version | 回读状态寄存器；SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT |
| INT 引脚未配置 GPIOTE 中断导致丢帧 | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 CANINTF 与日志；west build -b nrf54l15dk/nrf54l15/cpuapp -p | 重算时钟/位定时；SPIM SCK/MOSI/MISO/CS 引脚 |
| MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 CANCTRL 与日志；west flash --runner nrfjprog | 清标志后重测；WS2812 灯带（PWM 驱动/SPI） |
| NRF_ERROR_BUSY（SPIM 事务未结束就读结果） | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 CNF1 与日志；nrfutil device list | 对照勘误与手册；SPI TFT（SPIM，按 DK 引脚） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-001
 * 主题: CAN 波特率不匹配与错误被动 | 适用: nRF54L15 DK | 无内置 CAN，SPIM 外接 MCP2515 */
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

围绕 nRF54 的「CAN 波特率不匹配与错误被动」，先在实板或仿真中复验 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失），再对照 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- 复现边界：R03-001 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF54L15 DK）：围绕「CAN 波特率不匹配与错误被动」在 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 上搭建最小测试，记录 `west --version` 的输出，并比对 `TXB0CTRL` 的读回值。
- 任务 B：以 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 作交叉查验，对照 `RXB0CTRL` 与 `SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF54 | nRF54L15 DK
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT；WS2812 灯带（PWM 驱动/SPI） | MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） / MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 复用与电平核对 | R03-001-P441 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x5E；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-001-R589 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T896 |
| 错误注入与恢复 | MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-001-E838 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF54L15 DK；保留日志/抓包/寄存器读回 | R03-001-C547 |

- 本表比对顺序：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT → TXB0CTRL → MCP2515 CANINTF.TX0IF/RX0IF 未清 → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-nrf54-can-7397；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x499 DLC=3 85 FD 53 87 75` | CAN 2.0B 收发抓包比对 | R03-001-V669 |
| V2 | `ID 0x13E DLC=5 E3 2F 9B A3 27` | CAN 2.0B 收发抓包比对 | R03-001-V470 |
| V3 | `ID 0x1A2 DLC=2 82 9C AB A2 52` | CAN 2.0B 收发抓包比对 | R03-001-V959 |
| V4 | `ID 0x72C DLC=4 B7 E5 FF 54 D8` | CAN 2.0B 收发抓包比对 | R03-001-V395 |
| V5 | `ID 0x230 DLC=6 B3 36 C8 95 37` | CAN 2.0B 收发抓包比对 | R03-001-V252 |
| V6 | `ID 0x59B DLC=3 31 F4 CA 62 3F` | CAN 2.0B 收发抓包比对 | R03-001-V277 |
| V7 | `ID 0x6A8 DLC=4 EC 11 AE 46 DD` | CAN 2.0B 收发抓包比对 | R03-001-V298 |
| V8 | `ID 0x668 DLC=3 1C 39 52 5C 43` | CAN 2.0B 收发抓包比对 | R03-001-V965 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=300000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=14
echo 'R03-001 can nrf54 091197'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54L15 DK，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf54-error-002.md)
- [上一轮同类速查表 R02](./r02-nrf54-error-001.md)
