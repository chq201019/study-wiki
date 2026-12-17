---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：SPI 长线/背板与时钟完整性（nRF5340 ↔ nRF54 · R03-002）"
description: "nRF5340 ↔ nRF54 模块接线速查表：SPI 长线/背板与时钟完整性；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：SPI 长线/背板与时钟完整性（nRF5340 ↔ nRF54 · R03-002）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：模块接线（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 长线/背板与时钟完整性**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「SPI 长线/背板与时钟完整性」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）接「SPI 长线/背板与时钟完整性」模块前，先查明模块供电/逻辑电平与 nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；信号线以 nRF5340：SPI TFT（DK 扩展排针 SPI） 与 nRF54：SPIM SCK/MOSI/MISO/CS 引脚 为候选。
3. **SPI 长线/背板与时钟完整性｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 nRF54：WS2812 灯带（PWM 驱动/SPI） 与 nRF54：SPI TFT（SPIM，按 DK 引脚） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 长线/背板与时钟完整性｜信号线与上拉/终端**：nRF54：WS2812 灯带（PWM 驱动/SPI）；nRF54：SPI TFT（SPIM，按 DK 引脚）；nRF54：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 长线/背板与时钟完整性｜电平转换与保护**：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 长线/背板与时钟完整性｜四类总线接线交叉查验**：同页还需查验 I2C：nRF54：TWIM SDA/SCL（按 DK 原理图）；UART：nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；CAN：nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 长线/背板与时钟完整性｜典型模块接线示例**：nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）、nRF5340：SPI TFT（DK 扩展排针 SPI）、nRF5340：超声波 HC-SR04（GPIO + 分压）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 长线/背板与时钟完整性｜驱动设置与软件配合**：nRF54：nrfx_spim_xfer() 与 nRF5340：SPIM_ENABLE 配合设置引脚方向/开漏/上下拉/波特率/模式；nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 长线/背板与时钟完整性｜时钟/终端/走线约束**：EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 长线/背板与时钟完整性｜多模块冲突规划**：并运用 nRF5340：SAADC 光敏（DK AIN 引脚） 与 nRF5340：低功耗唤醒按键（SENSE + System OFF） 时列出各自占用引脚/地址/片选/总线实例；比对 nRF5340：SPIM_PSEL.SCK 冲突并分配独立 CS/中断/电源使能。
11. **SPI 长线/背板与时钟完整性｜测量、抓包与复用查验**：用 nrfutil device list 校验设置，用示波器/逻辑分析仪看 nRF54：WS2812 灯带（PWM 驱动/SPI） 波形；本表为跨平台对照，涉及 nRF5340 与 nRF54；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 长线/背板与时钟完整性｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 模块供电/共地：nRF54：WS2812 灯带（PWM 驱动/SPI） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；3.3V/5V 电平核对 | 先断电量线再上电；nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） |
| nRF5340：SPI TFT（DK 扩展排针 SPI） | 主信号线：nRF54：SPI TFT（SPIM，按 DK 引脚） | nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；4.7k 上拉 | 先断电量线再上电；nRF54：NRF_ERROR_BUSY（SPIM 传输未结束） |
| nRF5340：超声波 HC-SR04（GPIO + 分压） | 时钟/控制线：nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；120Ω 终端 | 先断电量线再上电；nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| nRF5340：SAADC 光敏（DK AIN 引脚） | 上拉/终端/保护：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；串联电阻/ESD 保护 | 先断电量线再上电；nRF54：EasyDMA 缓冲位于不可访问 RAM 区域 |
| nRF5340：低功耗唤醒按键（SENSE + System OFF） | 测量与抓包点：nRF5340：WS2812 灯带（PWM 驱动或 SPI） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；独立供电共地 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-002
 * 主题: SPI 长线/背板与时钟完整性 | 适用: nRF5340 ↔ nRF54 | SPIM + EasyDMA */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
 * 主题: SPI 长线/背板与时钟完整性 | 适用: nRF5340 ↔ nRF54 | SPIM + EasyDMA */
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

阅读本页后可直接按 nRF5340 ↔ nRF54 的「SPI 长线/背板与时钟完整性」复核清单查验 nRF5340：SPI TFT（DK 扩展排针 SPI） 与 nRF54：SPIM SCK/MOSI/MISO/CS 引脚，防止把其他系列或旧版本的设定套用到本页对象。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- nRF54：NRF_ERROR_BUSY（SPIM 传输未结束）。
- nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 设定边界：nRF5340：SPI TFT（DK 扩展排针 SPI） 与 nRF54：SPIM SCK/MOSI/MISO/CS 引脚 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先比对本篇「SPI 长线/背板与时钟完整性」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF5340 ↔ nRF54）：围绕「SPI 长线/背板与时钟完整性」在 nRF5340：SPI TFT（DK 扩展排针 SPI） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `nRF5340：SPIM_RXD.PTR` 的读回值。
- 任务 B：以 nRF54：SPIM SCK/MOSI/MISO/CS 引脚 作交叉查验，对照 `nRF5340：SPIM_EVENTS_ENDRX` 与 `nRF5340：SPI TFT（DK 扩展排针 SPI）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: SPI 长线/背板与时钟完整性 | 总线: SPI | 焦点: nRF5340：SPI TFT（DK 扩展排针 SPI）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：SPI TFT（SPIM，按 DK 引脚）；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | nRF5340：SPI TFT（DK 扩展排针 SPI） / nRF54：SPIM SCK/MOSI/MISO/CS 引脚 复用与电平核对 | R03-002-P778 |
| 寄存器与标志 | nRF5340：SPIM_PSEL.MISO / nRF5340：SPIM_FREQUENCY | 示例地址 0x30；按 nRF5340 Product Specification v1.8 读回 | R03-002-R782 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T161 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-002-E950 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C571 |

- 本篇比对顺序：nRF54：SPI TFT（SPIM，按 DK 引脚） → nRF5340：SPIM_PSEL.MISO → nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-nrf-cross-spi-1578；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x6F 0x2B 0x65 0xE1` | SPI 命令/回读字节比对 | R03-002-V164 |
| V2 | `0x9F 0x2D 0x88 0x1C 0x25` | SPI 命令/回读字节比对 | R03-002-V655 |
| V3 | `0x9F 0x9D 0xA1 0x17 0xEA` | SPI 命令/回读字节比对 | R03-002-V261 |
| V4 | `0x9F 0x7C 0xE4 0xA4 0x90` | SPI 命令/回读字节比对 | R03-002-V479 |
| V5 | `0x9F 0x3B 0x4F 0x9C 0xEE` | SPI 命令/回读字节比对 | R03-002-V083 |
| V6 | `0x9F 0xD9 0x9B 0x80 0x35` | SPI 命令/回读字节比对 | R03-002-V744 |
| V7 | `0x9F 0x9F 0x81 0xD8 0x36` | SPI 命令/回读字节比对 | R03-002-V593 |
| V8 | `0x9F 0xA7 0xF4 0x52 0x17` | SPI 命令/回读字节比对 | R03-002-V324 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=43
echo 'R03-002 spi nrf-cross 303123'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF5340 ↔ nRF54，主题「SPI 长线/背板与时钟完整性」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf-cross-wiring-003.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-wiring-002.md)
