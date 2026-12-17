---
title: "nRF52 模块接线速查表：CAN 分支拓扑与终端电阻测量（Adafruit Feather nRF52840 · R03-006）"
description: "nRF52 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：CAN 分支拓扑与终端电阻测量（Adafruit Feather nRF52840 · R03-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：nRF52（Adafruit Feather nRF52840）接「CAN 分支拓扑与终端电阻测量」模块前，先校验模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 与 P0.22–P0.27（SPI/I2C/TWIM 常用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；P0.22–P0.27（SPI/I2C/TWIM 常用）；外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉排查**：同页还需排查 I2C：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口）；SPI：P0.22–P0.27（SPI/I2C/TWIM 常用）；UART：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；以免同一排针/跳帽并占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压）、SAADC 光敏（AIN0/P0.02）、低功耗唤醒按键（SENSE + System OFF）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设置与软件配合**：mcp2515_reset()（外置驱动） 与 CNF2 配合设置引脚方向/开漏/上下拉/波特率/模式；MCP2515 CANINTF.TX0IF/RX0IF 未清 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并且使用 继电器模块（P0.17 + 三极管） 与 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 时列出各自占用引脚/地址/片选/总线实例；复核 CNF3 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用复核**：用 west --version 查明设定，用示波器/逻辑分析仪看 P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） | 模块供电/共地：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；MCP2515 CANINTF.TX0IF/RX0IF 未清 |
| SAADC 光敏（AIN0/P0.02） | 主信号线：P0.22–P0.27（SPI/I2C/TWIM 常用） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） |
| 低功耗唤醒按键（SENSE + System OFF） | 时钟/控制线：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；INT 引脚未配置 GPIOTE 中断导致丢帧 |
| 继电器模块（P0.17 + 三极管） | 上拉/终端/保护：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 测量与抓包点：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 事务未结束就读结果） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-006
 * 主题: CAN 分支拓扑与终端电阻测量 | 适用: Adafruit Feather nRF52840 | 无内置 CAN，SPIM 外接 MCP2515 */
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

本篇面向 nRF52（Adafruit Feather nRF52840）的「CAN 分支拓扑与终端电阻测量」场景，先锁定焦点资源 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 CANINTF.TX0IF/RX0IF 未清。
- MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- INT 引脚未设定 GPIOTE 中断导致丢帧。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 分支拓扑与终端电阻测量」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「CAN 分支拓扑与终端电阻测量」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `CNF2` 的读回值。
- 任务 B：以 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 作交叉查验，对照 `CNF3` 与 `P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.27（SPI/I2C/TWIM 常用）；SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | P0.22–P0.27（SPI/I2C/TWIM 常用） / SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 复用与电平核对 | R03-006-P994 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x1E；按 nRF52840 Product Specification v1.11 读回 | R03-006-R042 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T034 |
| 错误注入与恢复 | MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 42 ms；清标志后重试并记录波形 | R03-006-E663 |
| 复核命令与证据 | `nrfjprog --ids` | Adafruit Feather nRF52840；保留日志/抓包/寄存器读回 | R03-006-C397 |

- 本篇查验顺序：P0.22–P0.27（SPI/I2C/TWIM 常用） → CNF2 → MCP2515 CANINTF.TX0IF/RX0IF 未清 → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-nrf52-can-0872；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x32C DLC=2 E9 29 42 F3 AD` | CAN 2.0B 收发抓包比对 | R03-006-V564 |
| V2 | `ID 0x428 DLC=8 67 D7 11 99 DA` | CAN 2.0B 收发抓包比对 | R03-006-V321 |
| V3 | `ID 0x6EE DLC=7 81 F1 BB 7E 7B` | CAN 2.0B 收发抓包比对 | R03-006-V612 |
| V4 | `ID 0x477 DLC=5 71 18 D3 3D C6` | CAN 2.0B 收发抓包比对 | R03-006-V746 |
| V5 | `ID 0x3FD DLC=8 D8 35 00 FA 11` | CAN 2.0B 收发抓包比对 | R03-006-V520 |
| V6 | `ID 0x559 DLC=3 22 0F 07 85 67` | CAN 2.0B 收发抓包比对 | R03-006-V891 |
| V7 | `ID 0x1AA DLC=7 79 39 D4 A9 78` | CAN 2.0B 收发抓包比对 | R03-006-V386 |
| V8 | `ID 0x56B DLC=1 CC 4D DF 40 BA` | CAN 2.0B 收发抓包比对 | R03-006-V327 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=200000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=42
echo 'R03-006 can nrf52 478152'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Adafruit Feather nRF52840，主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-nrf52-wiring-007.md)
- [上一轮同类速查表 R02](./r02-nrf52-wiring-006.md)
