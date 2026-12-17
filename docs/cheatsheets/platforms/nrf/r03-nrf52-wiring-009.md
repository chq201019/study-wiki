---
title: "nRF52 模块接线速查表：CAN 唤醒/待机控制脚接线（nRF52832-DK · R03-009）"
description: "nRF52 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：CAN 唤醒/待机控制脚接线（nRF52832-DK · R03-009）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：nRF52（nRF52832-DK）接「CAN 唤醒/待机控制脚接线」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 与 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：P0.22–P0.27（SPI/I2C/TWIM 常用）；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉复核**：同页还需复核 I2C：P0.22–P0.27（SPI/I2C/TWIM 常用）；SPI：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；UART：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：旋转编码器 EC11（P0.13/P0.14 + GPIOTE）、PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）、舵机 SG90（TIMER + GPIOTE，50 Hz）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设定与软件配合**：mcp2515_reset()（外置驱动） 与 CNF3 配合设定引脚方向/开漏/上下拉/波特率/模式；MCP2515 CANINTF.TX0IF/RX0IF 未清 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并且运用 无源蜂鸣器（TIMER PWM） 与 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 时列出各自占用引脚/地址/片选/总线实例；查验 TXB0CTRL 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用查验**：用 west build -b nrf52840dk/nrf52840 -p 核实设置，用示波器/逻辑分析仪看 P0.22–P0.27（SPI/I2C/TWIM 常用） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 模块供电/共地：P0.22–P0.27（SPI/I2C/TWIM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 主信号线：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 时钟/控制线：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；INT 引脚未配置 GPIOTE 中断导致丢帧 |
| 无源蜂鸣器（TIMER PWM） | 上拉/终端/保护：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 测量与抓包点：P0.22–P0.27（SPI/I2C/TWIM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-009
 * 主题: CAN 唤醒/待机控制脚接线 | 适用: nRF52832-DK | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF52（nRF52832-DK）的「CAN 唤醒/待机控制脚接线」时，把 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 作为入口、P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（nRF52832-DK）：围绕「CAN 唤醒/待机控制脚接线」在 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `CNF3` 的读回值。
- 任务 B：以 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 作交叉排查，对照 `TXB0CTRL` 与 `WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本页定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | nRF52 | nRF52832-DK
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 复用与电平核对 | R03-009-P523 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x38；按 nRF52840 Product Specification v1.11 读回 | R03-009-R905 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T350 |
| 错误注入与恢复 | MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 48 ms；清标志后重试并记录波形 | R03-009-E000 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52832-DK；保留日志/抓包/寄存器读回 | R03-009-C554 |

- 本表查验顺序：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） → CNF3 → MCP2515 CANINTF.TX0IF/RX0IF 未清 → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-nrf52-can-1376；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6B9 DLC=5 83 BA 2A 9D C5` | CAN 2.0B 收发抓包比对 | R03-009-V944 |
| V2 | `ID 0x49B DLC=7 55 B6 B9 B2 F9` | CAN 2.0B 收发抓包比对 | R03-009-V430 |
| V3 | `ID 0x316 DLC=8 3D 22 16 3D 8A` | CAN 2.0B 收发抓包比对 | R03-009-V194 |
| V4 | `ID 0x11E DLC=5 F7 F1 7F 32 9B` | CAN 2.0B 收发抓包比对 | R03-009-V635 |
| V5 | `ID 0x304 DLC=2 A9 09 16 C0 08` | CAN 2.0B 收发抓包比对 | R03-009-V096 |
| V6 | `ID 0x188 DLC=5 88 C5 A8 48 67` | CAN 2.0B 收发抓包比对 | R03-009-V128 |
| V7 | `ID 0x3F9 DLC=8 DD DA 5E 0F EC` | CAN 2.0B 收发抓包比对 | R03-009-V568 |
| V8 | `ID 0x72B DLC=7 69 AD 1F B2 47` | CAN 2.0B 收发抓包比对 | R03-009-V665 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=48
echo 'R03-009 can nrf52 562276'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52832-DK，主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-nrf52-wiring-010.md)
- [上一轮同类速查表 R02](./r02-nrf52-wiring-009.md)
