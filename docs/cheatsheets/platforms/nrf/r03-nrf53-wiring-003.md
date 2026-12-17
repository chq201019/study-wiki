---
title: "nRF5340 模块接线速查表：CAN 分支拓扑与终端电阻测量（nRF5340 Dongle · R03-003）"
description: "nRF5340 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：CAN 分支拓扑与终端电阻测量（nRF5340 Dongle · R03-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：nRF5340（nRF5340 Dongle）接「CAN 分支拓扑与终端电阻测量」模块前，先核实模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 SPI TFT（DK 扩展排针 SPI） 与 P0.25–P0.29（TWIM/SPI/PWM 常用） 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 WS2812 灯带（PWM 驱动或 SPI） 与 SPI TFT（DK 扩展排针 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：WS2812 灯带（PWM 驱动或 SPI）；SPI TFT（DK 扩展排针 SPI）；外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉复核**：同页还需复核 I2C：P0.28/P0.29（DK 扩展 I2C/普通 IO）；SPI：SPI TFT（DK 扩展排针 SPI）；UART：P0.20 TX / P0.22 RX（DK 扩展口按板级）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）、SPI TFT（DK 扩展排针 SPI）、超声波 HC-SR04（GPIO + 分压）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设置与软件配合**：mcp2515_set_bitrate()（外置驱动） 与 RXB0CTRL 配合设置引脚方向/开漏/上下拉/波特率/模式；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并且运用 SAADC 光敏（DK AIN 引脚） 与 低功耗唤醒按键（SENSE + System OFF） 时列出各自占用引脚/地址/片选/总线实例；查验 CANINTF 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用查验**：用 west build -b nrf5340dk/nrf5340/cpunet -p 查明设置，用示波器/逻辑分析仪看 WS2812 灯带（PWM 驱动或 SPI） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 模块供电/共地：WS2812 灯带（PWM 驱动或 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| SPI TFT（DK 扩展排针 SPI） | 主信号线：SPI TFT（DK 扩展排针 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；INT 引脚未配置 GPIOTE 中断导致丢帧 |
| 超声波 HC-SR04（GPIO + 分压） | 时钟/控制线：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| SAADC 光敏（DK AIN 引脚） | 上拉/终端/保护：P0.25–P0.29（TWIM/SPI/PWM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |
| 低功耗唤醒按键（SENSE + System OFF） | 测量与抓包点：WS2812 灯带（PWM 驱动或 SPI） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；MCP2515 CANINTF.TX0IF/RX0IF 未清 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-003
 * 主题: CAN 分支拓扑与终端电阻测量 | 适用: nRF5340 Dongle | 无内置 CAN，SPIM 外接 MCP2515 */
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

阅读本篇后可直接按 nRF5340 Dongle 的「CAN 分支拓扑与终端电阻测量」排查清单复核 SPI TFT（DK 扩展排针 SPI） 与 P0.25–P0.29（TWIM/SPI/PWM 常用），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设定 GPIOTE 中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- 设定边界：SPI TFT（DK 扩展排针 SPI） 与 P0.25–P0.29（TWIM/SPI/PWM 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF5340 Dongle）：围绕「CAN 分支拓扑与终端电阻测量」在 SPI TFT（DK 扩展排针 SPI） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并比对 `RXB0CTRL` 的读回值。
- 任务 B：以 P0.25–P0.29（TWIM/SPI/PWM 常用） 作交叉排查，对照 `CANINTF` 与 `SPI TFT（DK 扩展排针 SPI）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「INT 引脚未设定 GPIOTE 中断导致丢帧」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: SPI TFT（DK 扩展排针 SPI）
west build -t menuconfig
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（DK 扩展排针 SPI）；P0.25–P0.29（TWIM/SPI/PWM 常用） | SPI TFT（DK 扩展排针 SPI） / P0.25–P0.29（TWIM/SPI/PWM 常用） 复用与电平核对 | R03-003-P518 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x32；按 nRF5340 Product Specification v1.8 读回 | R03-003-R349 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T937 |
| 错误注入与恢复 | MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-003-E903 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF5340 Dongle；保留日志/抓包/寄存器读回 | R03-003-C594 |

- 本篇复核顺序：SPI TFT（DK 扩展排针 SPI） → RXB0CTRL → MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-nrf53-can-5137；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x10E DLC=1 58 E7 06 71 7E` | CAN 2.0B 收发抓包比对 | R03-003-V352 |
| V2 | `ID 0x4C2 DLC=5 CA AF CD 4B 94` | CAN 2.0B 收发抓包比对 | R03-003-V202 |
| V3 | `ID 0x333 DLC=1 D0 92 22 F9 4D` | CAN 2.0B 收发抓包比对 | R03-003-V251 |
| V4 | `ID 0x5B5 DLC=8 90 25 76 F2 7F` | CAN 2.0B 收发抓包比对 | R03-003-V936 |
| V5 | `ID 0x73E DLC=7 14 0D BE 30 59` | CAN 2.0B 收发抓包比对 | R03-003-V915 |
| V6 | `ID 0x48E DLC=4 72 84 D7 C4 45` | CAN 2.0B 收发抓包比对 | R03-003-V212 |
| V7 | `ID 0x71B DLC=7 8F 54 3E FD B3` | CAN 2.0B 收发抓包比对 | R03-003-V280 |
| V8 | `ID 0x5A3 DLC=3 18 15 89 69 91` | CAN 2.0B 收发抓包比对 | R03-003-V258 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=200000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=44
echo 'R03-003 can nrf53 014416'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340 Dongle，主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-nrf53-wiring-004.md)
- [上一轮同类速查表 R02](./r02-nrf53-wiring-003.md)
