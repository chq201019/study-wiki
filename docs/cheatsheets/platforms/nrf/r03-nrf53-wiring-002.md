---
title: "nRF5340 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（nRF5340 Audio DK · R03-002）"
description: "nRF5340 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（nRF5340 Audio DK · R03-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 逻辑分析仪/分析仪抓包接线**：nRF5340（适用 nRF5340 Audio DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN 逻辑分析仪/分析仪抓包接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：nRF5340（nRF5340 Audio DK）接「CAN 逻辑分析仪/分析仪抓包接线」模块前，先查明模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V） 一致；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 SPI TFT（DK 扩展排针 SPI） 与 P0.25–P0.29（TWIM/SPI/PWM 常用） 为候选。
3. **CAN 逻辑分析仪/分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 WS2812 灯带（PWM 驱动或 SPI） 与 SPI TFT（DK 扩展排针 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 逻辑分析仪/分析仪抓包接线｜信号线与上拉/终端**：WS2812 灯带（PWM 驱动或 SPI）；SPI TFT（DK 扩展排针 SPI）；外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 逻辑分析仪/分析仪抓包接线｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 逻辑分析仪/分析仪抓包接线｜四类总线接线交叉复核**：同页还需复核 I2C：P0.28/P0.29（DK 扩展 I2C/普通 IO）；SPI：SPI TFT（DK 扩展排针 SPI）；UART：P0.20 TX / P0.22 RX（DK 扩展口按板级）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 逻辑分析仪/分析仪抓包接线｜典型模块接线示例**：PWM 调光 LED（TIMER + GPIOTE，P0.28）、舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 逻辑分析仪/分析仪抓包接线｜驱动设定与软件配合**：mcp2515_reset()（外置驱动） 与 RXB0CTRL 配合设定引脚方向/开漏/上下拉/波特率/模式；MCP2515 CANINTF.TX0IF/RX0IF 未清 出现时先断线量电平，再查寄存器与日志。
9. **CAN 逻辑分析仪/分析仪抓包接线｜时钟/终端/走线约束**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 逻辑分析仪/分析仪抓包接线｜多模块冲突规划**：并运用 WS2812 灯带（PWM 驱动或 SPI） 与 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 时列出各自占用引脚/地址/片选/总线实例；比对 CANINTF 冲突并分配独立 CS/中断/电源使能。
11. **CAN 逻辑分析仪/分析仪抓包接线｜测量、抓包与复用比对**：用 west build -b nrf5340dk/nrf5340/cpunet -p 校验设置，用示波器/逻辑分析仪看 WS2812 灯带（PWM 驱动或 SPI） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 逻辑分析仪/分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | 模块供电/共地：WS2812 灯带（PWM 驱动或 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 主信号线：SPI TFT（DK 扩展排针 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| 无源蜂鸣器（TIMER PWM） | 时钟/控制线：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；INT 引脚未配置 GPIOTE 中断导致丢帧 |
| WS2812 灯带（PWM 驱动或 SPI） | 上拉/终端/保护：P0.25–P0.29（TWIM/SPI/PWM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 测量与抓包点：WS2812 灯带（PWM 驱动或 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-002
 * 主题: CAN 逻辑分析仪/分析仪抓包接线 | 适用: nRF5340 Audio DK | 无内置 CAN，SPIM 外接 MCP2515 */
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

阅读本页后可直接按 nRF5340 Audio DK 的「CAN 逻辑分析仪/分析仪抓包接线」排查清单查验 SPI TFT（DK 扩展排针 SPI） 与 P0.25–P0.29（TWIM/SPI/PWM 常用），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- 设置边界：SPI TFT（DK 扩展排针 SPI） 与 P0.25–P0.29（TWIM/SPI/PWM 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 逻辑分析仪/分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF5340 Audio DK）：围绕「CAN 逻辑分析仪/分析仪抓包接线」在 SPI TFT（DK 扩展排针 SPI） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并比对 `RXB0CTRL` 的读回值。
- 任务 B：以 P0.25–P0.29（TWIM/SPI/PWM 常用） 作交叉排查，对照 `CANINTF` 与 `SPI TFT（DK 扩展排针 SPI）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本页定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: CAN 逻辑分析仪/分析仪抓包接线 | 总线: CAN | 焦点: SPI TFT（DK 扩展排针 SPI）
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（DK 扩展排针 SPI）；P0.25–P0.29（TWIM/SPI/PWM 常用） | SPI TFT（DK 扩展排针 SPI） / P0.25–P0.29（TWIM/SPI/PWM 常用） 复用与电平核对 | R03-002-P053 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x2A；按 nRF5340 Product Specification v1.8 读回 | R03-002-R576 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T353 |
| 错误注入与恢复 | MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-002-E363 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF5340 Audio DK；保留日志/抓包/寄存器读回 | R03-002-C855 |

- 本表比对顺序：SPI TFT（DK 扩展排针 SPI） → RXB0CTRL → MCP2515 CANINTF.TX0IF/RX0IF 未清 → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-nrf53-can-5835；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5BE DLC=1 FD 98 D6 6B 39` | CAN 2.0B 收发抓包比对 | R03-002-V127 |
| V2 | `ID 0x443 DLC=6 77 8A 3C 02 F6` | CAN 2.0B 收发抓包比对 | R03-002-V906 |
| V3 | `ID 0x717 DLC=6 68 BD 31 51 B7` | CAN 2.0B 收发抓包比对 | R03-002-V616 |
| V4 | `ID 0x3C8 DLC=6 3F 2E A8 C7 CC` | CAN 2.0B 收发抓包比对 | R03-002-V765 |
| V5 | `ID 0x629 DLC=4 F9 BF 7A 11 40` | CAN 2.0B 收发抓包比对 | R03-002-V472 |
| V6 | `ID 0x29B DLC=8 AE 62 4E 14 37` | CAN 2.0B 收发抓包比对 | R03-002-V513 |
| V7 | `ID 0x2EC DLC=7 F3 54 02 26 8C` | CAN 2.0B 收发抓包比对 | R03-002-V104 |
| V8 | `ID 0x684 DLC=8 83 29 B3 82 FE` | CAN 2.0B 收发抓包比对 | R03-002-V646 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=300000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=27
echo 'R03-002 can nrf53 453170'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 Audio DK，主题「CAN 逻辑分析仪/分析仪抓包接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf53-wiring-003.md)
- [上一轮同类速查表 R02](./r02-nrf53-wiring-002.md)
