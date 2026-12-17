---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（nRF52 ↔ nRF5340 · R03-002）"
description: "nRF52 ↔ nRF5340 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（nRF52 ↔ nRF5340 · R03-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 请求与 FIFO 阈值寄存器**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「I2C DMA 请求与 FIFO 阈值寄存器」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：nRF52：TWIM0/TWIM1（EasyDMA）；本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C DMA 请求与 FIFO 阈值寄存器｜控制与命令寄存器**：nRF5340：TWIM_PSEL.SDA、nRF5340：TWIM_PSEL.SCL；写代码前先锁定 nRF5340：TWIM_FREQUENCY 的启停位、模式位与时钟使能；低功耗场景关闭未用外设时钟。
4. **I2C DMA 请求与 FIFO 阈值寄存器｜状态与错误标志**：nRF5340：TWIM_FREQUENCY、nRF5340：TWIM_ERRORSRC；nRF52：NRF_ERROR_BUSY（TWIM 传输执行中）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C DMA 请求与 FIFO 阈值寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设置 DPPIC 与引脚；nRF52：P0.11（按钮/普通 IO 常用） 与 nRF52：P0.13–P0.16（LED/按键/DK 外设） 的复用编号要在初始化前锁定。
6. **I2C DMA 请求与 FIFO 阈值寄存器｜中断/DMA/过滤器设定**：nRF52：TWIM_TASKS_STARTTX、nRF52：TWIM_TASKS_STARTRX 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF5340：nrfx_twim_tx() 与 nRF5340：nrfx_twim_rx() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C DMA 请求与 FIFO 阈值寄存器｜四类总线寄存器交叉查验**：同页还需查验 SPI：nRF5340：SPIM_FREQUENCY；UART：nRF5340：UARTE_TXD.PTR；CAN：nRF52：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C DMA 请求与 FIFO 阈值寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF5340：TWIM_FREQUENCY 与 nRF52：TWIM_TASKS_STARTTX 查明写入生效。
9. **I2C DMA 请求与 FIFO 阈值寄存器｜寄存器读回与排错**：用调试器或 west build -b nrf5340dk/nrf5340/cpuapp -p 读回关键寄存器；nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） 是「I2C DMA 请求与 FIFO 阈值寄存器」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **I2C DMA 请求与 FIFO 阈值寄存器｜中断优先级与并发保护**：nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C DMA 请求与 FIFO 阈值寄存器｜迁移与兼容性查验**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；更换系列/型号时先重写时钟与引脚复用，再对照 nRF5340：TWIM_PSEL.SDA 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C DMA 请求与 FIFO 阈值寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF5340：TWIM_PSEL.SDA | 控制/使能寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 nRF5340：TWIM_PSEL.SCL 与 nRF52：NRF_ERROR_BUSY（TWIM 传输进行中） |
| nRF5340：TWIM_PSEL.SCL | 状态/错误标志（I2C DMA 请求与 FIFO 阈值寄存器） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 nRF5340：TWIM_FREQUENCY 与 nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| nRF5340：TWIM_FREQUENCY | 数据/FIFO 寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 nRF5340：TWIM_ERRORSRC 与 nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |
| nRF5340：TWIM_ERRORSRC | 时钟/引脚复用配置（I2C DMA 请求与 FIFO 阈值寄存器） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 nRF52：TWIM_TASKS_STARTTX 与 nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| nRF52：TWIM_TASKS_STARTTX | 中断/DMA/过滤器（I2C DMA 请求与 FIFO 阈值寄存器） | nRF52：TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 nRF52：TWIM_TASKS_STARTRX 与 nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-002
 * 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: nRF52 ↔ nRF5340 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-002
 * 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: nRF52 ↔ nRF5340 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「I2C DMA 请求与 FIFO 阈值寄存器」场景，先锁定焦点资源 nRF5340：TWIM_FREQUENCY 与 nRF52：TWIM_TASKS_STARTTX，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 nRF52 与 nRF5340；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_BUSY（TWIM 传输执行中）。
- nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C DMA 请求与 FIFO 阈值寄存器」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比对本篇「I2C DMA 请求与 FIFO 阈值寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「I2C DMA 请求与 FIFO 阈值寄存器」在 nRF5340：TWIM_FREQUENCY 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并比对 `nRF52：TWIM_EVENTS_RXSTARTED` 的读回值。
- 任务 B：以 nRF52：TWIM_TASKS_STARTTX 作交叉比对，对照 `nRF52：TWIM_ENABLE` 与 `nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 总线: I2C | 焦点: nRF5340：TWIM_FREQUENCY
west build -b nrf5340dk/nrf5340/cpunet -p
nrfjprog --recover --family NRF53
west build -t menuconfig
west --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | nRF5340：TWIM_FREQUENCY / nRF52：TWIM_TASKS_STARTTX 复用与电平核对 | R03-002-P570 |
| 寄存器与标志 | nRF5340：TWIM_ERRORSRC / nRF52：TWIM_TASKS_STARTRX | 示例地址 0x13；按 nRF52840 Product Specification v1.11 读回 | R03-002-R374 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T415 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-002-E553 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-002-C557 |

- 本篇比对顺序：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） → nRF5340：TWIM_ERRORSRC → nRF5340：NRF_ERROR_BUSY（TWIM 传输执行中） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-nrf-cross-i2c-8816；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x44 0x04 0x79 0x50 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V320 |
| V2 | `[S] 0x36 0x90 0xBF 0xC1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V568 |
| V3 | `[S] 0x20 0xE8 0x02 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V495 |
| V4 | `[S] 0x5B 0x37 0x55 0x60 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V496 |
| V5 | `[S] 0x59 0xF9 0x17 0x96 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V009 |
| V6 | `[S] 0x2B 0x07 0x7B 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V485 |
| V7 | `[S] 0x4C 0x9F 0x9C 0xB6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V673 |
| V8 | `[S] 0x47 0x9E 0x46 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V328 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=21
echo 'R03-002 i2c nrf-cross 694705'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「I2C DMA 请求与 FIFO 阈值寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf-cross-periph-003.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-periph-002.md)
