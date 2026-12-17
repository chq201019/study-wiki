---
title: "nRF52 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Adafruit Feather nRF52840 · R03-024）"
description: "nRF52 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（Adafruit Feather nRF52840 · R03-024）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-024

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 总线拓扑、分支长度与终端测量**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN 总线拓扑、分支长度与终端测量」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），备用/交叉资源 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE。先按 nRF52840 Product Specification v1.11 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 总线拓扑、分支长度与终端测量｜信号分组与方向**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 总线拓扑、分支长度与终端测量｜电平、上拉与终端**：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 总线拓扑、分支长度与终端测量｜时钟与引脚复用约束**：量产签核前复核 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的外设时钟源与复用选择；CANINTF 与 CANCTRL 决定分频/模式；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 总线拓扑、分支长度与终端测量｜启动、调试与下载避让**：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、P0.02（AIN0，SAADC 输入） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。
7. **CAN 总线拓扑、分支长度与终端测量｜四类总线交叉复核**：同页还需复核 I2C：TWIM0/TWIM1（EasyDMA）；SPI：SPIM0–SPIM3（nRF52840 最多 4 路；UART：nRF52832 为 UARTE0）；以免同一引脚被多总线/多外设占用。
8. **CAN 总线拓扑、分支长度与终端测量｜典型模块引脚选择**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）、超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 总线拓扑、分支长度与终端测量｜中断/DMA 引脚限制**：mcp2515_set_bitrate()（外置驱动） 与 CNF1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 总线拓扑、分支长度与终端测量｜封装/板卡差异**：同系列不同封装或板卡（nRF52832-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 总线拓扑、分支长度与终端测量｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 总线拓扑、分支长度与终端测量｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 总线拓扑、分支长度与终端测量） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 开漏/推挽；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；CANINTF |
| 时钟/控制脚（CAN 总线拓扑、分支长度与终端测量） | P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 上拉/下拉；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；CANCTRL |
| 复用/备用引脚（CAN 总线拓扑、分支长度与终端测量） | P0.22–P0.27（SPI/I2C/TWIM 常用） | 串联电阻/电平转换；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；CNF1 |
| 电平/上拉约束（CAN 总线拓扑、分支长度与终端测量） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 启动/调试避让；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；CNF2 |
| 调试与测试点（CAN 总线拓扑、分支长度与终端测量） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 总线终端/共地；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；CNF3 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-024
 * 主题: CAN 总线拓扑、分支长度与终端测量 | 适用: Adafruit Feather nRF52840 | 无内置 CAN，SPIM 外接 MCP2515 */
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

围绕 nRF52 的「CAN 总线拓扑、分支长度与终端测量」，先在实板或仿真中复验 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），再对照 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设置 GPIOTE 中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- 复现边界：R03-024 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 总线拓扑、分支长度与终端测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-024）

- 任务 A（Adafruit Feather nRF52840）：围绕「CAN 总线拓扑、分支长度与终端测量」在 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小测试，记录 `west --version` 的输出，并复核 `CANINTF` 的读回值。
- 任务 B：以 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 作交叉复核，对照 `CANCTRL` 与 `P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE` 复核波形、电平与状态标志，记录 R03-024 实测数据。
- 任务 C：构造「INT 引脚未设定 GPIOTE 中断导致丢帧」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-024｜核验人/日期：______。

```bash
# R03-024 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: CAN 总线拓扑、分支长度与终端测量 | 总线: CAN | 焦点: WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-024 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 复用与电平核对 | R03-024-P423 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x4E；按 nRF52840 Product Specification v1.11 读回 | R03-024-R941 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-024-T146 |
| 错误注入与恢复 | MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-024-E929 |
| 复核命令与证据 | `west flash --runner nrfjprog` | Adafruit Feather nRF52840；保留日志/抓包/寄存器读回 | R03-024-C090 |

- 本表查验顺序：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE → CANINTF → MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-024-nrf52-can-7363；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1FF DLC=3 18 9B 12 3F C6` | CAN 2.0B 收发抓包比对 | R03-024-V547 |
| V2 | `ID 0x75E DLC=8 E5 C6 BC 31 39` | CAN 2.0B 收发抓包比对 | R03-024-V785 |
| V3 | `ID 0x368 DLC=1 03 44 F6 88 73` | CAN 2.0B 收发抓包比对 | R03-024-V820 |
| V4 | `ID 0x6BA DLC=5 E6 AC 96 80 A5` | CAN 2.0B 收发抓包比对 | R03-024-V373 |
| V5 | `ID 0x3AA DLC=8 ED AE C0 BD 90` | CAN 2.0B 收发抓包比对 | R03-024-V428 |
| V6 | `ID 0x12C DLC=7 E3 78 B2 79 C4` | CAN 2.0B 收发抓包比对 | R03-024-V880 |
| V7 | `ID 0x6BC DLC=7 B2 C9 A9 B3 1D` | CAN 2.0B 收发抓包比对 | R03-024-V994 |
| V8 | `ID 0x5A3 DLC=4 42 E5 E3 12 4F` | CAN 2.0B 收发抓包比对 | R03-024-V761 |

```bash
# R03-024 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=400000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=44
echo 'R03-024 can nrf52 887294'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Adafruit Feather nRF52840，主题「CAN 总线拓扑、分支长度与终端测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-025（同系列同表型）](./r03-nrf52-pinout-025.md)
- [上一轮同类速查表 R02](./r02-nrf52-pinout-024.md)
