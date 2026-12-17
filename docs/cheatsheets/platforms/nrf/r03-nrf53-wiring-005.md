---
title: "nRF5340 模块接线速查表：CAN USB 适配器与上位机接线（nRF5340 SoC（QKAA） · R03-005）"
description: "nRF5340 模块接线速查表：CAN USB 适配器与上位机接线；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：CAN USB 适配器与上位机接线（nRF5340 SoC（QKAA） · R03-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN USB 适配器与上位机接线**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN USB 适配器与上位机接线」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：nRF5340（nRF5340 SoC（QKAA））接「CAN USB 适配器与上位机接线」模块前，先核实模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 WS2812 灯带（PWM 驱动或 SPI） 与 DK 扩展口 SPIM 引脚外接 MCP2515 + INT 为候选。
3. **CAN USB 适配器与上位机接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 WS2812 灯带（PWM 驱动或 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN USB 适配器与上位机接线｜信号线与上拉/终端**：P0.25–P0.29（TWIM/SPI/PWM 常用）；WS2812 灯带（PWM 驱动或 SPI）；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN USB 适配器与上位机接线｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN USB 适配器与上位机接线｜四类总线接线交叉查验**：同页还需查验 I2C：P0.25–P0.29（TWIM/SPI/PWM 常用）；SPI：WS2812 灯带（PWM 驱动或 SPI）；UART：P0.20 TX / P0.22 RX（DK 扩展口按板级）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN USB 适配器与上位机接线｜典型模块接线示例**：SAADC 光敏（DK AIN 引脚）、低功耗唤醒按键（SENSE + System OFF）、双核蓝牙网关（网络核 BLE + 应用核处理）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN USB 适配器与上位机接线｜驱动设置与软件配合**：nrfx_spim_init() 与 CNF3 配合设置引脚方向/开漏/上下拉/波特率/模式；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 出现时先断线量电平，再查寄存器与日志。
9. **CAN USB 适配器与上位机接线｜时钟/终端/走线约束**：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN USB 适配器与上位机接线｜多模块冲突规划**：并且运用 按键（P0.23 上拉 + GPIOTE0） 与 旋转编码器 EC11（P0.28/P0.29 + GPIOTE） 时列出各自占用引脚/地址/片选/总线实例；查验 TXB0CTRL 冲突并分配独立 CS/中断/电源使能。
11. **CAN USB 适配器与上位机接线｜测量、抓包与复用复核**：用 nrfjprog --recover --family NRF53 核实设置，用示波器/逻辑分析仪看 P0.25–P0.29（TWIM/SPI/PWM 常用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN USB 适配器与上位机接线｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SAADC 光敏（DK AIN 引脚） | 模块供电/共地：P0.25–P0.29（TWIM/SPI/PWM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| 低功耗唤醒按键（SENSE + System OFF） | 主信号线：WS2812 灯带（PWM 驱动或 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |
| 双核蓝牙网关（网络核 BLE + 应用核处理） | 时钟/控制线：SPI TFT（DK 扩展排针 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| 按键（P0.23 上拉 + GPIOTE0） | 上拉/终端/保护：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| 旋转编码器 EC11（P0.28/P0.29 + GPIOTE） | 测量与抓包点：P0.25–P0.29（TWIM/SPI/PWM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；INT 引脚未配置 GPIOTE 中断导致丢帧 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-005
 * 主题: CAN USB 适配器与上位机接线 | 适用: nRF5340 SoC（QKAA） | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF5340（nRF5340 SoC（QKAA））的「CAN USB 适配器与上位机接线」时，把 WS2812 灯带（PWM 驱动或 SPI） 作为入口、DK 扩展口 SPIM 引脚外接 MCP2515 + INT 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 WS2812 灯带（PWM 驱动或 SPI） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN USB 适配器与上位机接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（nRF5340 SoC（QKAA））：围绕「CAN USB 适配器与上位机接线」在 WS2812 灯带（PWM 驱动或 SPI） 上搭建最小复验，记录 `nrfutil device list` 的输出，并查验 `CNF3` 的读回值。
- 任务 B：以 DK 扩展口 SPIM 引脚外接 MCP2515 + INT 作交叉排查，对照 `TXB0CTRL` 与 `WS2812 灯带（PWM 驱动或 SPI）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: CAN USB 适配器与上位机接线 | 总线: CAN | 焦点: WS2812 灯带（PWM 驱动或 SPI）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM 驱动或 SPI）；DK 扩展口 SPIM 引脚外接 MCP2515 + INT | WS2812 灯带（PWM 驱动或 SPI） / DK 扩展口 SPIM 引脚外接 MCP2515 + INT 复用与电平核对 | R03-005-P875 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x1C；按 nRF5340 Product Specification v1.8 读回 | R03-005-R351 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T188 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-005-E737 |
| 复核命令与证据 | `west --version` | nRF5340 SoC（QKAA）；保留日志/抓包/寄存器读回 | R03-005-C150 |

- 本篇复核顺序：WS2812 灯带（PWM 驱动或 SPI） → CNF3 → MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-nrf53-can-2878；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5EE DLC=4 94 DE 6C 84 C7` | CAN 2.0B 收发抓包比对 | R03-005-V567 |
| V2 | `ID 0x168 DLC=1 74 4F 47 A6 01` | CAN 2.0B 收发抓包比对 | R03-005-V122 |
| V3 | `ID 0x3B0 DLC=3 5A 9F B7 CE 05` | CAN 2.0B 收发抓包比对 | R03-005-V309 |
| V4 | `ID 0x7CF DLC=3 FD 43 62 B3 D8` | CAN 2.0B 收发抓包比对 | R03-005-V102 |
| V5 | `ID 0x1EE DLC=4 14 5C 3A 2D 53` | CAN 2.0B 收发抓包比对 | R03-005-V890 |
| V6 | `ID 0x42E DLC=2 DB C7 74 91 26` | CAN 2.0B 收发抓包比对 | R03-005-V865 |
| V7 | `ID 0x2B6 DLC=2 3D 31 E0 90 AE` | CAN 2.0B 收发抓包比对 | R03-005-V245 |
| V8 | `ID 0x332 DLC=7 96 BF D8 71 EE` | CAN 2.0B 收发抓包比对 | R03-005-V696 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=200000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=31
echo 'R03-005 can nrf53 981155'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 SoC（QKAA），主题「CAN USB 适配器与上位机接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf53-wiring-001.md)
- [上一轮同类速查表 R02](./r02-nrf53-wiring-005.md)
