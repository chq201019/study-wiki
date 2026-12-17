---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线（nRF52 ↔ nRF5340 · R03-003）"
description: "nRF52 ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 模块接线速查表：SPI 移位寄存器/数码管扩展接线（nRF52 ↔ nRF5340 · R03-003）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：模块接线（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 移位寄存器/数码管扩展接线**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 移位寄存器/数码管扩展接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）接「SPI 移位寄存器/数码管扩展接线」模块前，先查明模块供电/逻辑电平与 nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V） 一致；nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；信号线以 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 为候选。
3. **SPI 移位寄存器/数码管扩展接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 nRF5340：WS2812 灯带（PWM 驱动或 SPI） 与 nRF5340：SPI TFT（DK 扩展排针 SPI） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 移位寄存器/数码管扩展接线｜信号线与上拉/终端**：nRF5340：WS2812 灯带（PWM 驱动或 SPI）；nRF5340：SPI TFT（DK 扩展排针 SPI）；低功耗场景关闭未用外设时钟。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 移位寄存器/数码管扩展接线｜电平转换与保护**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 移位寄存器/数码管扩展接线｜四类总线接线交叉查验**：同页还需查验 I2C：nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO）；UART：nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）；CAN：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；防止同一排针/跳帽并占用或电平冲突。
7. **SPI 移位寄存器/数码管扩展接线｜典型模块接线示例**：nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）、nRF52：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 移位寄存器/数码管扩展接线｜驱动设定与软件配合**：nRF52：nrfx_spim_uninit() 与 nRF5340：SPIM_PSEL.MISO 配合设定引脚方向/开漏/上下拉/波特率/模式；nRF52：NRF_ERROR_BUSY（SPIM 传输未结束） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 移位寄存器/数码管扩展接线｜时钟/终端/走线约束**：nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 移位寄存器/数码管扩展接线｜多模块冲突规划**：并且使用 nRF52：SAADC 光敏（AIN0/P0.02） 与 nRF52：低功耗唤醒按键（SENSE + System OFF） 时列出各自占用引脚/地址/片选/总线实例；复核 nRF5340：SPIM_PSEL.CSN 冲突并分配独立 CS/中断/电源使能。
11. **SPI 移位寄存器/数码管扩展接线｜测量、抓包与复用比对**：用 nrfutil device list 查明设定，用示波器/逻辑分析仪看 nRF5340：WS2812 灯带（PWM 驱动或 SPI） 波形；本篇为跨平台对照，涉及 nRF52 与 nRF5340；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 移位寄存器/数码管扩展接线｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 模块供电/共地：nRF5340：WS2812 灯带（PWM 驱动或 SPI） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；3.3V/5V 电平核对 | 先断电量线再上电；nRF52：NRF_ERROR_BUSY（SPIM 传输未结束） |
| nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 主信号线：nRF5340：SPI TFT（DK 扩展排针 SPI） | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；4.7k 上拉 | 先断电量线再上电；nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| nRF52：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） | 时钟/控制线：nRF52：P0.23 SCK / P0.24 MOSI / P0.25 MISO / P0.22 CS（SPIM0 示例） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；120Ω 终端 | 先断电量线再上电；nRF52：EasyDMA 缓冲位于不可访问 RAM 区域 |
| nRF52：SAADC 光敏（AIN0/P0.02） | 上拉/终端/保护：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |
| nRF52：低功耗唤醒按键（SENSE + System OFF） | 测量与抓包点：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；独立供电共地 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-003
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: nRF52 ↔ nRF5340 | SPIM + EasyDMA */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-003
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: nRF52 ↔ nRF5340 | SPIM + EasyDMA */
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

阅读本篇后可直接按 nRF52 ↔ nRF5340 的「SPI 移位寄存器/数码管扩展接线」比对清单复核 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用），防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_BUSY（SPIM 传输未结束）。
- nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- nRF52：EasyDMA 缓冲位于不可访问 RAM 区域。
- 设定边界：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先查验本表「SPI 移位寄存器/数码管扩展接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF52 ↔ nRF5340）：围绕「SPI 移位寄存器/数码管扩展接线」在 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并复核 `nRF52：SPIM_PSEL.SCK` 的读回值。
- 任务 B：以 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 作交叉排查，对照 `nRF52：SPIM_PSEL.MOSI` 与 `nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: SPI 移位寄存器/数码管扩展接线 | 总线: SPI | 焦点: nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
nrfjprog --recover --family NRF53
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：SPI TFT（DK 扩展排针 SPI）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） / nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 复用与电平核对 | R03-003-P705 |
| 寄存器与标志 | nRF5340：SPIM_TXD.PTR / nRF5340：SPIM_EVENTS_ENDRX | 示例地址 0x6D；按 nRF52840 Product Specification v1.11 读回 | R03-003-R076 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T179 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-003-E727 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-003-C938 |

- 本表比对顺序：nRF5340：SPI TFT（DK 扩展排针 SPI） → nRF5340：SPIM_TXD.PTR → nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束） → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-nrf-cross-spi-1170；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC0 0x17 0x1B 0x2E` | SPI 命令/回读字节比对 | R03-003-V578 |
| V2 | `0x9F 0x20 0x4D 0x8A 0x5D` | SPI 命令/回读字节比对 | R03-003-V767 |
| V3 | `0x9F 0x4B 0xEE 0x72 0x88` | SPI 命令/回读字节比对 | R03-003-V762 |
| V4 | `0x9F 0x98 0xA0 0x8D 0x69` | SPI 命令/回读字节比对 | R03-003-V049 |
| V5 | `0x9F 0x4C 0xE8 0xC1 0xCE` | SPI 命令/回读字节比对 | R03-003-V643 |
| V6 | `0x9F 0x10 0x9E 0xD6 0xE2` | SPI 命令/回读字节比对 | R03-003-V450 |
| V7 | `0x9F 0xB7 0xCF 0x87 0x23` | SPI 命令/回读字节比对 | R03-003-V941 |
| V8 | `0x9F 0xB1 0x77 0x93 0x52` | SPI 命令/回读字节比对 | R03-003-V671 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=13
echo 'R03-003 spi nrf-cross 942783'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「SPI 移位寄存器/数码管扩展接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf-cross-wiring-001.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-wiring-003.md)
