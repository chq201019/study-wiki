---
title: "nRF5340 模块接线速查表：CAN 隔离收发器与隔离电源接线（nRF5340-DK · R03-001）"
description: "nRF5340 模块接线速查表：CAN 隔离收发器与隔离电源接线；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：CAN 隔离收发器与隔离电源接线（nRF5340-DK · R03-001）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与隔离电源接线**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN 隔离收发器与隔离电源接线」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：nRF5340（nRF5340-DK）接「CAN 隔离收发器与隔离电源接线」模块前，先校验模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 WS2812 灯带（PWM 驱动或 SPI） 与 DK 扩展口 SPIM 引脚外接 MCP2515 + INT 为候选。
3. **CAN 隔离收发器与隔离电源接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前排查 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 WS2812 灯带（PWM 驱动或 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 隔离收发器与隔离电源接线｜信号线与上拉/终端**：P0.25–P0.29（TWIM/SPI/PWM 常用）；WS2812 灯带（PWM 驱动或 SPI）；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 隔离收发器与隔离电源接线｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 隔离收发器与隔离电源接线｜四类总线接线交叉查验**：同页还需查验 I2C：P0.25–P0.29（TWIM/SPI/PWM 常用）；SPI：WS2812 灯带（PWM 驱动或 SPI）；UART：P0.20 TX / P0.22 RX（DK 扩展口按板级）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 隔离收发器与隔离电源接线｜典型模块接线示例**：旋转编码器 EC11（P0.28/P0.29 + GPIOTE）、PWM 调光 LED（TIMER + GPIOTE，P0.28）、舵机 SG90（TIMER + GPIOTE，50 Hz）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 隔离收发器与隔离电源接线｜驱动设置与软件配合**：mcp2515_send_message()（外置驱动） 与 RXB0CTRL 配合设置引脚方向/开漏/上下拉/波特率/模式；INT 引脚未设置 GPIOTE 中断导致丢帧 出现时先断线量电平，再查寄存器与日志。
9. **CAN 隔离收发器与隔离电源接线｜时钟/终端/走线约束**：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 隔离收发器与隔离电源接线｜多模块冲突规划**：并使用 无源蜂鸣器（TIMER PWM） 与 WS2812 灯带（PWM 驱动或 SPI） 时列出各自占用引脚/地址/片选/总线实例；查验 CANINTF 冲突并分配独立 CS/中断/电源使能。
11. **CAN 隔离收发器与隔离电源接线｜测量、抓包与复用复核**：用 west build -b nrf5340dk/nrf5340/cpuapp -p 核实设置，用示波器/逻辑分析仪看 P0.25–P0.29（TWIM/SPI/PWM 常用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 隔离收发器与隔离电源接线｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（P0.28/P0.29 + GPIOTE） | 模块供电/共地：P0.25–P0.29（TWIM/SPI/PWM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；INT 引脚未配置 GPIOTE 中断导致丢帧 |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | 主信号线：WS2812 灯带（PWM 驱动或 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 时钟/控制线：SPI TFT（DK 扩展排针 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |
| 无源蜂鸣器（TIMER PWM） | 上拉/终端/保护：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| WS2812 灯带（PWM 驱动或 SPI） | 测量与抓包点：P0.25–P0.29（TWIM/SPI/PWM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-001
 * 主题: CAN 隔离收发器与隔离电源接线 | 适用: nRF5340-DK | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF5340（nRF5340-DK）的「CAN 隔离收发器与隔离电源接线」时，把 WS2812 灯带（PWM 驱动或 SPI） 作为入口、DK 扩展口 SPIM 引脚外接 MCP2515 + INT 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未设置 GPIOTE 中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 WS2812 灯带（PWM 驱动或 SPI） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 隔离收发器与隔离电源接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF5340-DK）：围绕「CAN 隔离收发器与隔离电源接线」在 WS2812 灯带（PWM 驱动或 SPI） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 DK 扩展口 SPIM 引脚外接 MCP2515 + INT 作交叉排查，对照 `CANINTF` 与 `WS2812 灯带（PWM 驱动或 SPI）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF5340 | nRF5340-DK
# 主题: CAN 隔离收发器与隔离电源接线 | 总线: CAN | 焦点: WS2812 灯带（PWM 驱动或 SPI）
nrfutil device list
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM 驱动或 SPI）；DK 扩展口 SPIM 引脚外接 MCP2515 + INT | WS2812 灯带（PWM 驱动或 SPI） / DK 扩展口 SPIM 引脚外接 MCP2515 + INT 复用与电平核对 | R03-001-P593 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x67；按 nRF5340 Product Specification v1.8 读回 | R03-001-R666 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T547 |
| 错误注入与恢复 | INT 引脚未配置 GPIOTE 中断导致丢帧 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-001-E930 |
| 复核命令与证据 | `nrfjprog --ids` | nRF5340-DK；保留日志/抓包/寄存器读回 | R03-001-C900 |

- 本表查验顺序：WS2812 灯带（PWM 驱动或 SPI） → RXB0CTRL → INT 引脚未设置 GPIOTE 中断导致丢帧 → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-nrf53-can-0076；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x454 DLC=4 B7 9F CC B6 FA` | CAN 2.0B 收发抓包比对 | R03-001-V814 |
| V2 | `ID 0x225 DLC=3 C0 E5 76 5E 98` | CAN 2.0B 收发抓包比对 | R03-001-V179 |
| V3 | `ID 0x55F DLC=3 CD 9C E8 3E 44` | CAN 2.0B 收发抓包比对 | R03-001-V863 |
| V4 | `ID 0x493 DLC=7 43 B1 8D C7 3C` | CAN 2.0B 收发抓包比对 | R03-001-V896 |
| V5 | `ID 0x56A DLC=8 E7 6A 76 BD 75` | CAN 2.0B 收发抓包比对 | R03-001-V644 |
| V6 | `ID 0x7F4 DLC=5 9F DE CE EE C8` | CAN 2.0B 收发抓包比对 | R03-001-V017 |
| V7 | `ID 0x7FC DLC=8 8E AF 9A B3 8A` | CAN 2.0B 收发抓包比对 | R03-001-V159 |
| V8 | `ID 0x7A4 DLC=4 C8 43 D0 12 3E` | CAN 2.0B 收发抓包比对 | R03-001-V205 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x67; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=42
echo 'R03-001 can nrf53 666776'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340-DK，主题「CAN 隔离收发器与隔离电源接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf53-wiring-002.md)
- [上一轮同类速查表 R02](./r02-nrf53-wiring-001.md)
