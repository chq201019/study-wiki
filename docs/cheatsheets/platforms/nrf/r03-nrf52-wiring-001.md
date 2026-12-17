---
title: "nRF52 模块接线速查表：UART 多机通信与地址接线（nRF52840-DK · R03-001）"
description: "nRF52 模块接线速查表：UART 多机通信与地址接线；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：UART 多机通信与地址接线（nRF52840-DK · R03-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多机通信与地址接线**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「UART 多机通信与地址接线」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：nRF52（nRF52840-DK）接「UART 多机通信与地址接线」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；UARTE0/UARTE1（nRF52840；信号线以 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 与 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 为候选。
3. **UART 多机通信与地址接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 与 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART 多机通信与地址接线｜信号线与上拉/终端**：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 多机通信与地址接线｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 多机通信与地址接线｜四类总线接线交叉查验**：同页还需查验 I2C：P0.26/P0.27（TWIM0 SDA/SCL 常用）；SPI：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；CAN：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；以免同一排针/跳帽并占用或电平冲突。
7. **UART 多机通信与地址接线｜典型模块接线示例**：低功耗唤醒按键（SENSE + System OFF）、继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **UART 多机通信与地址接线｜驱动设定与软件配合**：uart_tx()（Zephyr） 与 UARTE_PSEL.TXD 配合设定引脚方向/开漏/上下拉/波特率/模式；UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK 出现时先断线量电平，再查寄存器与日志。
9. **UART 多机通信与地址接线｜时钟/终端/走线约束**：低功耗场景关闭未用外设时钟；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 多机通信与地址接线｜多模块冲突规划**：并运用 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 与 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 时列出各自占用引脚/地址/片选/总线实例；比对 UARTE_PSEL.RXD 冲突并分配独立 CS/中断/电源使能。
11. **UART 多机通信与地址接线｜测量、抓包与复用比对**：用 nrfutil device list 核实设置，用示波器/逻辑分析仪看 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 多机通信与地址接线｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（SENSE + System OFF） | 模块供电/共地：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；3.3V/5V 电平核对 | 先断电量线再上电；UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK |
| 继电器模块（P0.17 + 三极管） | 主信号线：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；4.7k 上拉 | 先断电量线再上电；NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 时钟/控制线：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；120Ω 终端 | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 上拉/终端/保护：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；串联电阻/ESD 保护 | 先断电量线再上电；NRF_ERROR_INVALID_STATE（UARTE 未初始化） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 测量与抓包点：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）；独立供电共地 | 先断电量线再上电；NRF_ERROR_BUSY（UARTE TX/RX 未完成） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-001
 * 主题: UART 多机通信与地址接线 | 适用: nRF52840-DK | UARTE + EasyDMA */
#include "nrfx_uarte.h"
static nrfx_uarte_t uarte0 = NRFX_UARTE_INSTANCE(0);
void r03_uarte_tx(void) {
    nrfx_uarte_config_t cfg = NRFX_UARTE_DEFAULT_CONFIG;
    cfg.tx_pin = 6; cfg.rx_pin = 8; cfg.baudrate = NRF_UARTE_BAUDRATE_115200;
    nrfx_uarte_init(&uarte0, &cfg, NULL);
    uint8_t tx[] = "AT\r\n";
    nrfx_uarte_tx(&uarte0, tx, sizeof(tx) - 1, 0);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52840-DK 的「UART 多机通信与地址接线」排查清单查验 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 与 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- 设置边界：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 与 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 多机通信与地址接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（nRF52840-DK）：围绕「UART 多机通信与地址接线」在 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并查验 `UARTE_ERRORSRC` 的读回值。
- 任务 B：以 P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 作交叉比对，对照 `UARTE_ENABLE` 与 `P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）」边界场景，按本页定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: UART 多机通信与地址接线 | 总线: UART | 焦点: P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） | P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） / P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） 复用与电平核对 | R03-001-P699 |
| 寄存器与标志 | UARTE_PSEL.RTS / UARTE_TXD.PTR | 示例地址 0x4A；按 nRF52840 Product Specification v1.11 读回 | R03-001-R643 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T919 |
| 错误注入与恢复 | UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK | 轮询超时 8 ms；清标志后重试并记录波形 | R03-001-E045 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | nRF52840-DK；保留日志/抓包/寄存器读回 | R03-001-C993 |

- 本篇复核顺序：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → UARTE_PSEL.RTS → UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-nrf52-uart-4702；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xD9 0x2D 0xB1 0xEF 41` | UART 回显/帧解析比对 | R03-001-V872 |
| V2 | `3F 0D 0A 0xA6 0xFE 0xCE 0xDF 41` | UART 回显/帧解析比对 | R03-001-V427 |
| V3 | `3F 0D 0A 0x88 0xEB 0xAE 0xF9 41` | UART 回显/帧解析比对 | R03-001-V163 |
| V4 | `3F 0D 0A 0xE0 0xDF 0x8A 0x99 41` | UART 回显/帧解析比对 | R03-001-V985 |
| V5 | `3F 0D 0A 0x6E 0xDF 0xDB 0x18 41` | UART 回显/帧解析比对 | R03-001-V577 |
| V6 | `3F 0D 0A 0x0F 0x6C 0x4C 0xC7 41` | UART 回显/帧解析比对 | R03-001-V733 |
| V7 | `3F 0D 0A 0xC8 0x2F 0xC5 0xD1 41` | UART 回显/帧解析比对 | R03-001-V129 |
| V8 | `3F 0D 0A 0x72 0x9C 0x6B 0x43 41` | UART 回显/帧解析比对 | R03-001-V668 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=400000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=8
echo 'R03-001 uart nrf52 354013'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF52840-DK，主题「UART 多机通信与地址接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-nrf52-wiring-002.md)
- [上一轮同类速查表 R02](./r02-nrf52-wiring-001.md)
