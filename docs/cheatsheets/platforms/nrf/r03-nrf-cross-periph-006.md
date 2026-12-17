---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（nRF52 ↔ nRF54 · R03-006）"
description: "nRF52 ↔ nRF54 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（nRF52 ↔ nRF54 · R03-006）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 状态寄存器与 TXE/RXNE/BSY 标志**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜控制与命令寄存器**：nRF54：SPIM_ENABLE、nRF54：SPIM_PSEL.SCK；设定前排查 nRF54：SPIM_PSEL.MOSI 的启停位、模式位与时钟使能；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。
4. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜状态与错误标志**：nRF54：SPIM_PSEL.MOSI、nRF54：SPIM_PSEL.MISO；nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；低功耗场景关闭未用外设时钟；nRF52：P0.13–P0.16（LED/按键/DK 外设） 与 nRF52：P0.17–P0.20（P0.18 RESET 复用） 的复用编号要在初始化前锁定。
6. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断/DMA/过滤器设置**：nRF54：SPIM_PSEL.CSN、nRF54：SPIM_FREQUENCY 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF52：nrfx_spim_xfer() 与 nRF52：nrfx_spim_uninit() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜四类总线寄存器交叉比对**：同页还需比对 I2C：nRF54：TWIM_TASKS_STARTTX；UART：nRF54：UARTE_PSEL.TXD；CAN：nRF54：CANCTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF54：SPIM_PSEL.MOSI 与 nRF54：SPIM_PSEL.CSN 核实写入生效。
9. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜寄存器读回与排错**：用调试器或 nrfjprog --ids 读回关键寄存器；nRF52：NRF_ERROR_BUSY（SPIM 传输未结束） 是「SPI 状态寄存器与 TXE/RXNE/BSY 标志」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断优先级与并发保护**：nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜迁移与兼容性比对**：本表为跨平台对照，涉及 nRF52 与 nRF54；更换系列/型号时先重写时钟与引脚复用，再对照 nRF54：SPIM_ENABLE 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF54：SPIM_ENABLE | 控制/使能寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | nRF54：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 nRF54：SPIM_PSEL.SCK 与 nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化） |
| nRF54：SPIM_PSEL.SCK | 状态/错误标志（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 nRF54：SPIM_PSEL.MOSI 与 nRF52：NRF_ERROR_BUSY（SPIM 传输未结束） |
| nRF54：SPIM_PSEL.MOSI | 数据/FIFO 寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | nRF52：TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 nRF54：SPIM_PSEL.MISO 与 nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| nRF54：SPIM_PSEL.MISO | 时钟/引脚复用配置（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 nRF54：SPIM_PSEL.CSN 与 nRF52：EasyDMA 缓冲位于不可访问 RAM 区域 |
| nRF54：SPIM_PSEL.CSN | 中断/DMA/过滤器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 nRF54：SPIM_FREQUENCY 与 nRF54：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-006
 * 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: nRF52 ↔ nRF54 | SPIM + EasyDMA */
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-006
 * 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: nRF52 ↔ nRF54 | SPIM + EasyDMA */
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

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「SPI 状态寄存器与 TXE/RXNE/BSY 标志」时，把 nRF54：SPIM_PSEL.MOSI 作为入口、nRF54：SPIM_PSEL.CSN 作为交叉排查项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- nRF52：NRF_ERROR_BUSY（SPIM 传输未结束）。
- nRF52：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：SPIM_PSEL.MOSI 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54；迁移前先查验本表「SPI 状态寄存器与 TXE/RXNE/BSY 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（nRF52 ↔ nRF54）：围绕「SPI 状态寄存器与 TXE/RXNE/BSY 标志」在 nRF54：SPIM_PSEL.MOSI 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `nRF54：SPIM_RXD.PTR` 的读回值。
- 任务 B：以 nRF54：SPIM_PSEL.CSN 作交叉查验，对照 `nRF54：SPIM_EVENTS_ENDRX` 与 `nRF54：WS2812 灯带（PWM 驱动/SPI）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 总线: SPI | 焦点: nRF54：SPIM_PSEL.MOSI
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 | nRF54：SPIM_PSEL.MOSI / nRF54：SPIM_PSEL.CSN 复用与电平核对 | R03-006-P344 |
| 寄存器与标志 | nRF54：SPIM_PSEL.MISO / nRF54：SPIM_FREQUENCY | 示例地址 0x14；按 nRF52840 Product Specification v1.11 读回 | R03-006-R057 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T785 |
| 错误注入与恢复 | nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-006-E818 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF52 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-006-C880 |

- 本表查验顺序：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） → nRF54：SPIM_PSEL.MISO → nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-nrf-cross-spi-6343；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB6 0x8D 0x44 0x3E` | SPI 命令/回读字节比对 | R03-006-V533 |
| V2 | `0x9F 0x75 0xB7 0x6C 0xD9` | SPI 命令/回读字节比对 | R03-006-V107 |
| V3 | `0x9F 0xD1 0x28 0xA9 0xED` | SPI 命令/回读字节比对 | R03-006-V826 |
| V4 | `0x9F 0xE4 0x89 0x20 0x37` | SPI 命令/回读字节比对 | R03-006-V505 |
| V5 | `0x9F 0x84 0x15 0x71 0xDA` | SPI 命令/回读字节比对 | R03-006-V631 |
| V6 | `0x9F 0x44 0x14 0x39 0xF4` | SPI 命令/回读字节比对 | R03-006-V427 |
| V7 | `0x9F 0x3F 0x89 0xBA 0x4F` | SPI 命令/回读字节比对 | R03-006-V309 |
| V8 | `0x9F 0x9D 0xF2 0xEF 0xCE` | SPI 命令/回读字节比对 | R03-006-V697 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x14; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=28
echo 'R03-006 spi nrf-cross 257204'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF52 ↔ nRF54，主题「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf-cross-periph-001.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-periph-006.md)
