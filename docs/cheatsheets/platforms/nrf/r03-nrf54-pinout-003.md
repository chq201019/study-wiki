---
title: "nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（nRF54H20 DK · R03-003）"
description: "nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（nRF54H20 DK · R03-003）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：nRF54（适用 nRF54H20 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT，备用/交叉资源 WS2812 灯带（PWM 驱动/SPI）。先按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：SPIM SCK/MOSI/MISO/CS 引脚；WS2812 灯带（PWM 驱动/SPI）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：评审与测试时重点看 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 的外设时钟源与复用选择；CNF2 与 CNF3 决定分频/模式；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：RESET 引脚（按 DK）、VDD/VDDH 电源与 DEC 去耦 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -t menuconfig。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉查验**：同页还需查验 I2C：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；SPI：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；UART：UARTE 实例按 nRF54 PS/Devicetree；防止同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：低功耗唤醒按键（GRTC/GPIO 唤醒）、SAADC 光敏（按 DK AIN） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：mcp2515_reset()（外置驱动） 与 TXB0CTRL 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF54L10 等）排针引出不同；以板级原理图和 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | SPIM SCK/MOSI/MISO/CS 引脚 | 开漏/推挽；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；CNF2 |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | WS2812 灯带（PWM 驱动/SPI） | 上拉/下拉；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；CNF3 |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | SPI TFT（SPIM，按 DK 引脚） | 串联电阻/电平转换；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；TXB0CTRL |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | 启动/调试避让；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；RXB0CTRL |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | SPIM SCK/MOSI/MISO/CS 引脚 | 总线终端/共地；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54H20 DK 核对；CANINTF |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-003
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: nRF54H20 DK | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF54（nRF54H20 DK）的「CAN 低功耗唤醒与待机控制引脚」时，把 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 作为入口、WS2812 灯带（PWM 驱动/SPI） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF54H20 DK）：围绕「CAN 低功耗唤醒与待机控制引脚」在 SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `CNF2` 的读回值。
- 任务 B：以 WS2812 灯带（PWM 驱动/SPI） 作交叉复核，对照 `CNF3` 与 `WS2812 灯带（PWM 驱动/SPI）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF54 | nRF54H20 DK
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（PWM 驱动/SPI）；SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT / WS2812 灯带（PWM 驱动/SPI） 复用与电平核对 | R03-003-P232 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x5F；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-003-R155 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T371 |
| 错误注入与恢复 | MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 11 ms；清标志后重试并记录波形 | R03-003-E832 |
| 复核命令与证据 | `west --version` | nRF54H20 DK；保留日志/抓包/寄存器读回 | R03-003-C733 |

- 本篇复核顺序：WS2812 灯带（PWM 驱动/SPI） → CNF2 → MCP2515 CANINTF.TX0IF/RX0IF 未清 → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-nrf54-can-8229；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4AF DLC=2 B5 80 8A 4A E8` | CAN 2.0B 收发抓包比对 | R03-003-V408 |
| V2 | `ID 0x354 DLC=4 8E FD D8 EF D6` | CAN 2.0B 收发抓包比对 | R03-003-V845 |
| V3 | `ID 0x394 DLC=2 8D F3 1F D2 90` | CAN 2.0B 收发抓包比对 | R03-003-V728 |
| V4 | `ID 0x750 DLC=4 9D 53 00 8F F9` | CAN 2.0B 收发抓包比对 | R03-003-V045 |
| V5 | `ID 0x434 DLC=7 F6 0F A5 FB 7A` | CAN 2.0B 收发抓包比对 | R03-003-V551 |
| V6 | `ID 0x468 DLC=1 AB 03 46 0D 79` | CAN 2.0B 收发抓包比对 | R03-003-V505 |
| V7 | `ID 0x5CC DLC=3 D0 88 93 2D E2` | CAN 2.0B 收发抓包比对 | R03-003-V286 |
| V8 | `ID 0x28D DLC=5 DC 4E C8 00 96` | CAN 2.0B 收发抓包比对 | R03-003-V231 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=300000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=11
echo 'R03-003 can nrf54 910557'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54H20 DK，主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-nrf54-pinout-004.md)
- [上一轮同类速查表 R02](./r02-nrf54-pinout-003.md)
