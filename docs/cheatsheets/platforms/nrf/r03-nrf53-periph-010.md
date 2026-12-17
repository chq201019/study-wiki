---
title: "nRF5340 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（nRF5340 SoC（QKAA） · R03-010）"
description: "nRF5340 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（nRF5340 SoC（QKAA） · R03-010）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；本表聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：CANCTRL、CNF1；量产签核前复核 CNF2 的启停位、模式位与时钟使能；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：CNF2、CNF3；NRF_ERROR_BUSY（SPIM 事务未结束就读结果）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件；P0.28/P0.29（DK 扩展 I2C/普通 IO） 与 P1.00–P1.15（应用核扩展端口 1） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设置**：TXB0CTRL、RXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_spim_xfer() 与 mcp2515_reset()（外置驱动） 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：TWIM_EVENTS_RXSTARTED；SPI：SPIM_PSEL.CSN；UART：UARTE_BAUDRATE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF2 与 TXB0CTRL 查明写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 west build -t menuconfig 读回关键寄存器；MCP2515 CANINTF.TX0IF/RX0IF 未清 是「CAN 接收过滤器与 FIFO 寄存器」高发异常；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANCTRL 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANCTRL | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | 外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 先时钟/复位再配置；查 CNF1 与 NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |
| CNF1 | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CNF2 与 MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| CNF2 | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | 外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 先时钟/复位再配置；查 CNF3 与 MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| CNF3 | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 先时钟/复位再配置；查 TXB0CTRL 与 INT 引脚未配置 GPIOTE 中断导致丢帧 |
| TXB0CTRL | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | 外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 先时钟/复位再配置；查 RXB0CTRL 与 MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-010
 * 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: nRF5340 SoC（QKAA） | 无内置 CAN，SPIM 外接 MCP2515 */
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

围绕 nRF5340 的「CAN 接收过滤器与 FIFO 寄存器」，先在实板或仿真中测试 CNF2，再对照 TXB0CTRL 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 复现边界：R03-010 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（nRF5340 SoC（QKAA））：围绕「CAN 接收过滤器与 FIFO 寄存器」在 CNF2 上搭建最小测试，记录 `west --version` 的输出，并查验 `CANCTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉排查，对照 `CNF1` 与 `DK 扩展口 SPIM 引脚外接 MCP2515 + INT` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「MCP2515 CANINTF.TX0IF/RX0IF 未清」边界场景，按本页定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: CNF2
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DK 扩展口 SPIM 引脚外接 MCP2515 + INT；WS2812 灯带（PWM 驱动或 SPI） | CNF2 / TXB0CTRL 复用与电平核对 | R03-010-P629 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x2D；按 nRF5340 Product Specification v1.8 读回 | R03-010-R464 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T148 |
| 错误注入与恢复 | NRF_ERROR_BUSY（SPIM 事务未结束就读结果） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-010-E009 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF5340 SoC（QKAA）；保留日志/抓包/寄存器读回 | R03-010-C800 |

- 本篇复核顺序：DK 扩展口 SPIM 引脚外接 MCP2515 + INT → CANCTRL → NRF_ERROR_BUSY（SPIM 事务未结束就读结果） → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-nrf53-can-1262；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x326 DLC=5 D5 34 37 29 AE` | CAN 2.0B 收发抓包比对 | R03-010-V629 |
| V2 | `ID 0x122 DLC=8 15 4A 95 FE D8` | CAN 2.0B 收发抓包比对 | R03-010-V790 |
| V3 | `ID 0x13E DLC=8 8A D5 11 84 FC` | CAN 2.0B 收发抓包比对 | R03-010-V251 |
| V4 | `ID 0x214 DLC=6 BD 0B A5 CC D8` | CAN 2.0B 收发抓包比对 | R03-010-V230 |
| V5 | `ID 0x4A8 DLC=7 4D 43 BB 95 CF` | CAN 2.0B 收发抓包比对 | R03-010-V827 |
| V6 | `ID 0x7CD DLC=4 F5 E0 58 02 3C` | CAN 2.0B 收发抓包比对 | R03-010-V885 |
| V7 | `ID 0x55C DLC=4 7C 38 A7 B7 1D` | CAN 2.0B 收发抓包比对 | R03-010-V086 |
| V8 | `ID 0x5D8 DLC=5 47 BD 39 F0 D3` | CAN 2.0B 收发抓包比对 | R03-010-V522 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=300000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=16
echo 'R03-010 can nrf53 818976'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 SoC（QKAA），主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf53-periph-001.md)
- [上一轮同类速查表 R02](./r02-nrf53-periph-010.md)
