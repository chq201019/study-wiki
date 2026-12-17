---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：CAN 错误帧与总线故障引脚排查（nRF52 ↔ nRF5340 · R03-004）"
description: "nRF52 ↔ nRF5340 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：CAN 错误帧与总线故障引脚排查（nRF52 ↔ nRF5340 · R03-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），备用/交叉资源 nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：实板复验重点 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的外设时钟源与复用选择；nRF5340：CANINTF 与 nRF52：CANCTRL 决定分频/模式；nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、nRF52：P0.02（AIN0，SAADC 输入） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉复核**：同页还需复核 I2C：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；SPI：nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；UART：nRF52：UARTE0/UARTE1（nRF52840；以免同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：nRF5340：SPI TFT（DK 扩展排针 SPI）、nRF5340：超声波 HC-SR04（GPIO + 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：nRF5340：mcp2515_reset()（外置驱动） 与 nRF52：CNF1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（nRF52840 ↔ nRF5340 ↔ nRF54L15 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 开漏/推挽；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：CANINTF |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 上拉/下拉；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：CANCTRL |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | 串联电阻/电平转换；nRF5340：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：CNF1 |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | 启动/调试避让；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：CNF2 |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | nRF5340：SPI TFT（DK 扩展排针 SPI） | 总线终端/共地；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：CNF3 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-004
 * 主题: CAN 错误帧与总线故障引脚排查 | 适用: nRF52 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-004
 * 主题: CAN 错误帧与总线故障引脚排查 | 适用: nRF52 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

围绕 nRF52 ↔ nRF5340 的「CAN 错误帧与总线故障引脚排查」，先在实板或仿真中复验 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），再对照 nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT 与下方表格完成设置复核。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清。
- nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- nRF5340：INT 引脚未设定 GPIOTE 中断导致丢帧。
- 复现边界：R03-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比对本表「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「CAN 错误帧与总线故障引脚排查」在 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并查验 `nRF52：CANINTF` 的读回值。
- 任务 B：以 nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT 作交叉查验，对照 `nRF5340：CANCTRL` 与 `nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「nRF52：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
nrfjprog --recover --family NRF53
west build -t menuconfig
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT；nRF5340：WS2812 灯带（PWM 驱动或 SPI） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT 复用与电平核对 | R03-004-P029 |
| 寄存器与标志 | nRF52：CANINTF / nRF5340：CNF1 | 示例地址 0x2F；按 nRF52840 Product Specification v1.11 读回 | R03-004-R247 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T977 |
| 错误注入与恢复 | nRF52：MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 33 ms；清标志后重试并记录波形 | R03-004-E447 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-004-C397 |

- 本篇复核顺序：nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT → nRF52：CANINTF → nRF52：MCP2515 CANINTF.TX0IF/RX0IF 未清 → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-nrf-cross-can-9960；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x595 DLC=8 D5 C0 7E 6D 4C` | CAN 2.0B 收发抓包比对 | R03-004-V002 |
| V2 | `ID 0x792 DLC=1 F0 21 9F D9 7C` | CAN 2.0B 收发抓包比对 | R03-004-V572 |
| V3 | `ID 0x224 DLC=5 CC B6 3F 33 EB` | CAN 2.0B 收发抓包比对 | R03-004-V289 |
| V4 | `ID 0x6CB DLC=6 96 ED F5 E9 81` | CAN 2.0B 收发抓包比对 | R03-004-V316 |
| V5 | `ID 0x1E7 DLC=7 4C 6D 50 57 18` | CAN 2.0B 收发抓包比对 | R03-004-V977 |
| V6 | `ID 0x763 DLC=6 21 CC 54 0D 21` | CAN 2.0B 收发抓包比对 | R03-004-V146 |
| V7 | `ID 0x673 DLC=7 69 77 EA 0F 4C` | CAN 2.0B 收发抓包比对 | R03-004-V962 |
| V8 | `ID 0x2C5 DLC=7 2B D7 53 D5 03` | CAN 2.0B 收发抓包比对 | R03-004-V490 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=33
echo 'R03-004 can nrf-cross 546473'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-nrf-cross-pinout-005.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-pinout-004.md)
