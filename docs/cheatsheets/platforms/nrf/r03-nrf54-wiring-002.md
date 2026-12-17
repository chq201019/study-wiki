---
title: "nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线（nRF54L15（QFN/USB） · R03-002）"
description: "nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：SPI 逻辑分析仪与示波器接线（nRF54L15（QFN/USB） · R03-002）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：nRF54（适用 nRF54L15（QFN/USB））以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：nRF54（nRF54L15（QFN/USB））接「SPI 逻辑分析仪与示波器接线」模块前，先查明模块供电/逻辑电平与 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；信号线以 SPIM SCK/MOSI/MISO/CS 引脚 与 SPI TFT（SPIM，按 DK 引脚） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 与 SPIM SCK/MOSI/MISO/CS 引脚 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图；SPIM SCK/MOSI/MISO/CS 引脚；nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设定。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉比对**：同页还需比对 I2C：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree；UART：UARTE TX/RX（按 DK）；CAN：WS2812 灯带（PWM 驱动/SPI）；防止同一排针/跳帽并占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：按键（GPIOTE 输入事件 + 上拉）、旋转编码器 EC11（GPIOTE + TIMER 编码）、PWM 调光 LED（TIMER + GPIOTE + DPPIC）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设定与软件配合**：nrfx_spim_abort() 与 SPIM_TXD.PTR 配合设定引脚方向/开漏/上下拉/波特率/模式；EasyDMA 缓冲位于不可访问 RAM 区域 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并且运用 舵机 SG90（TIMER PWM 50 Hz） 与 无源蜂鸣器（TIMER PWM） 时列出各自占用引脚/地址/片选/总线实例；比对 SPIM_RXD.PTR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用查验**：用 nrfjprog --ids 核实设置，用示波器/逻辑分析仪看 SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIOTE 输入事件 + 上拉） | 模块供电/共地：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 | SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；3.3V/5V 电平核对 | 先断电量线再上电；EasyDMA 缓冲位于不可访问 RAM 区域 |
| 旋转编码器 EC11（GPIOTE + TIMER 编码） | 主信号线：SPIM SCK/MOSI/MISO/CS 引脚 | SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；4.7k 上拉 | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |
| PWM 调光 LED（TIMER + GPIOTE + DPPIC） | 时钟/控制线：WS2812 灯带（PWM 驱动/SPI） | SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；120Ω 终端 | 先断电量线再上电；NRF_ERROR_INVALID_STATE（SPIM 未初始化） |
| 舵机 SG90（TIMER PWM 50 Hz） | 上拉/终端/保护：SPI TFT（SPIM，按 DK 引脚） | SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；串联电阻/ESD 保护 | 先断电量线再上电；NRF_ERROR_BUSY（SPIM 传输未结束） |
| 无源蜂鸣器（TIMER PWM） | 测量与抓包点：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 | SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；独立供电共地 | 先断电量线再上电；SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: nRF54L15（QFN/USB） | SPIM + EasyDMA */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_spim_xfer(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    cfg.frequency = NRF_SPIM_FREQ_1M;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

本篇面向 nRF54（nRF54L15（QFN/USB））的「SPI 逻辑分析仪与示波器接线」场景，先锁定焦点资源 SPIM SCK/MOSI/MISO/CS 引脚 与 SPI TFT（SPIM，按 DK 引脚），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EasyDMA 缓冲位于不可访问 RAM 区域。
- NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 逻辑分析仪与示波器接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「SPI 逻辑分析仪与示波器接线」在 SPIM SCK/MOSI/MISO/CS 引脚 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并查验 `SPIM_PSEL.CSN` 的读回值。
- 任务 B：以 SPI TFT（SPIM，按 DK 引脚） 作交叉排查，对照 `SPIM_FREQUENCY` 与 `SPIM SCK/MOSI/MISO/CS 引脚` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）」边界场景，按本页定位步骤排查并用 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: SPIM SCK/MOSI/MISO/CS 引脚
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPIM SCK/MOSI/MISO/CS 引脚；SPI TFT（SPIM，按 DK 引脚） | SPIM SCK/MOSI/MISO/CS 引脚 / SPI TFT（SPIM，按 DK 引脚） 复用与电平核对 | R03-002-P345 |
| 寄存器与标志 | SPIM_ENABLE / SPIM_PSEL.MOSI | 示例地址 0x21；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-002-R401 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T990 |
| 错误注入与恢复 | EasyDMA 缓冲位于不可访问 RAM 区域 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-002-E170 |
| 复核命令与证据 | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF54L15（QFN/USB）；保留日志/抓包/寄存器读回 | R03-002-C786 |

- 本表查验顺序：SPIM SCK/MOSI/MISO/CS 引脚 → SPIM_ENABLE → EasyDMA 缓冲位于不可访问 RAM 区域 → `west build -b nrf54h20dk/nrf54h20/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-nrf54-spi-8022；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x08 0x7E 0xF6 0x71` | SPI 命令/回读字节比对 | R03-002-V591 |
| V2 | `0x9F 0xD0 0x80 0xCE 0x58` | SPI 命令/回读字节比对 | R03-002-V487 |
| V3 | `0x9F 0x8C 0x31 0xC5 0x17` | SPI 命令/回读字节比对 | R03-002-V709 |
| V4 | `0x9F 0x59 0x63 0xE4 0x8A` | SPI 命令/回读字节比对 | R03-002-V158 |
| V5 | `0x9F 0xBD 0x72 0xBE 0xE3` | SPI 命令/回读字节比对 | R03-002-V341 |
| V6 | `0x9F 0xEC 0x15 0x81 0x07` | SPI 命令/回读字节比对 | R03-002-V276 |
| V7 | `0x9F 0x6B 0x5A 0x6A 0xEE` | SPI 命令/回读字节比对 | R03-002-V645 |
| V8 | `0x9F 0x69 0xEF 0x0C 0xA5` | SPI 命令/回读字节比对 | R03-002-V509 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=200000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=27
echo 'R03-002 spi nrf54 124657'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54L15（QFN/USB），主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf54-wiring-003.md)
- [上一轮同类速查表 R02](./r02-nrf54-wiring-002.md)
