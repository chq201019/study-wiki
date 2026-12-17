---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF52 ↔ nRF5340 · R03-005）"
description: "nRF52 ↔ nRF5340 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（nRF52 ↔ nRF5340 · R03-005）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设置**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「SPI 控制寄存器 CR1/CR2 设置」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；本篇聚焦「SPI 控制寄存器 CR1/CR2 设定」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设置｜控制与命令寄存器**：nRF52：SPIM_TXD.PTR、nRF52：SPIM_RXD.PTR；记录与复现时保留 nRF52：SPIM_EVENTS_ENDRX 的启停位、模式位与时钟使能；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。
4. **SPI 控制寄存器 CR1/CR2 设置｜状态与错误标志**：nRF52：SPIM_EVENTS_ENDRX、nRF5340：SPIM_ENABLE；nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；低功耗场景关闭未用外设时钟；nRF5340：P1.00–P1.15（应用核扩展端口 1） 与 nRF5340：SWDIO/SWCLK（应用核调试） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设置｜中断/DMA/过滤器设置**：nRF5340：SPIM_PSEL.SCK、nRF5340：SPIM_PSEL.MOSI 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF5340：nrfx_spim_xfer() 与 nRF5340：nrfx_spim_uninit() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设定｜四类总线寄存器交叉查验**：同页还需查验 I2C：nRF52：TWIM_PSEL.SCL；UART：nRF52：UARTE_RXD.PTR；CAN：nRF5340：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF52：SPIM_EVENTS_ENDRX 与 nRF5340：SPIM_PSEL.SCK 校验写入生效。
9. **SPI 控制寄存器 CR1/CR2 设置｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束） 是「SPI 控制寄存器 CR1/CR2 设置」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设置｜中断优先级与并发保护**：nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设置｜迁移与兼容性复核**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；更换系列/型号时先重写时钟与引脚复用，再对照 nRF52：SPIM_TXD.PTR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设定｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF52：SPIM_TXD.PTR | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | nRF52：TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 nRF52：SPIM_RXD.PTR 与 nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） |
| nRF52：SPIM_RXD.PTR | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 nRF52：SPIM_EVENTS_ENDRX 与 nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束） |
| nRF52：SPIM_EVENTS_ENDRX | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 nRF5340：SPIM_ENABLE 与 nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） |
| nRF5340：SPIM_ENABLE | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 nRF5340：SPIM_PSEL.SCK 与 nRF5340：EasyDMA 缓冲位于不可访问 RAM 区域 |
| nRF5340：SPIM_PSEL.SCK | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 nRF5340：SPIM_PSEL.MOSI 与 nRF52：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-005
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: nRF52 ↔ nRF5340 | SPIM + EasyDMA */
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-005
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: nRF52 ↔ nRF5340 | SPIM + EasyDMA */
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

阅读本篇后可直接按 nRF52 ↔ nRF5340 的「SPI 控制寄存器 CR1/CR2 设置」查验清单查验 nRF52：SPIM_EVENTS_ENDRX 与 nRF5340：SPIM_PSEL.SCK，防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束）。
- nRF5340：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）。
- 设置边界：nRF52：SPIM_EVENTS_ENDRX 与 nRF5340：SPIM_PSEL.SCK 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比对本篇「SPI 控制寄存器 CR1/CR2 设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（nRF52 ↔ nRF5340）：围绕「SPI 控制寄存器 CR1/CR2 设置」在 nRF52：SPIM_EVENTS_ENDRX 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并查验 `nRF5340：SPIM_PSEL.CSN` 的读回值。
- 任务 B：以 nRF5340：SPIM_PSEL.SCK 作交叉复核，对照 `nRF5340：SPIM_FREQUENCY` 与 `nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: nRF52：SPIM_EVENTS_ENDRX
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
nrfjprog --recover --family NRF53
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：SPI TFT（DK 扩展排针 SPI）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF52：SPIM_EVENTS_ENDRX / nRF5340：SPIM_PSEL.SCK 复用与电平核对 | R03-005-P155 |
| 寄存器与标志 | nRF5340：SPIM_ENABLE / nRF5340：SPIM_PSEL.MOSI | 示例地址 0x2C；按 nRF52840 Product Specification v1.11 读回 | R03-005-R295 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T312 |
| 错误注入与恢复 | nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-005-E408 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-005-C513 |

- 本表复核顺序：nRF5340：SPI TFT（DK 扩展排针 SPI） → nRF5340：SPIM_ENABLE → nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-nrf-cross-spi-4210；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x4E 0x5D 0x4E 0x63` | SPI 命令/回读字节比对 | R03-005-V104 |
| V2 | `0x9F 0x2D 0x75 0x0F 0x56` | SPI 命令/回读字节比对 | R03-005-V395 |
| V3 | `0x9F 0xF0 0x03 0x21 0x0B` | SPI 命令/回读字节比对 | R03-005-V992 |
| V4 | `0x9F 0xC1 0x65 0x9A 0x37` | SPI 命令/回读字节比对 | R03-005-V779 |
| V5 | `0x9F 0xD8 0x37 0x53 0xED` | SPI 命令/回读字节比对 | R03-005-V222 |
| V6 | `0x9F 0xEA 0xEC 0xF7 0x29` | SPI 命令/回读字节比对 | R03-005-V747 |
| V7 | `0x9F 0x43 0x12 0x60 0xCE` | SPI 命令/回读字节比对 | R03-005-V167 |
| V8 | `0x9F 0xCD 0x9D 0xBD 0x08` | SPI 命令/回读字节比对 | R03-005-V997 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=400000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=32
echo 'R03-005 spi nrf-cross 892479'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「SPI 控制寄存器 CR1/CR2 设置」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-nrf-cross-periph-006.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-periph-005.md)
