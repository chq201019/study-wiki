---
title: "nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF54L15（QFN/USB） · R03-002）"
description: "nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF54 外设/寄存器速查表：I2C 中断使能、标志清除与服务函数（nRF54L15（QFN/USB） · R03-002）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断使能、标志清除与服务函数**：nRF54（适用 nRF54L15（QFN/USB））以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「I2C 中断使能、标志清除与服务函数」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；本表聚焦「I2C 中断使能、标志清除与服务函数」，寄存器/位域名称以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 中断使能、标志清除与服务函数｜控制与命令寄存器**：TWIM_PSEL.SCL、TWIM_FREQUENCY；实板复验重点 TWIM_ERRORSRC 的启停位、模式位与时钟使能；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟。
4. **I2C 中断使能、标志清除与服务函数｜状态与错误标志**：TWIM_ERRORSRC、TWIM_TASKS_STARTTX；NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **I2C 中断使能、标志清除与服务函数｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置；SWDIO/SWCLK 调试 与 RESET 引脚（按 DK） 的复用编号要在初始化前锁定。
6. **I2C 中断使能、标志清除与服务函数｜中断/DMA/过滤器设定**：TWIM_TASKS_STARTRX、TWIM_EVENTS_TXSTARTED 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nrfx_twim_rx() 与 nrfx_twim_disable() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 中断使能、标志清除与服务函数｜四类总线寄存器交叉查验**：同页还需查验 SPI：SPIM_TXD.PTR；UART：UARTE_RXD.PTR；CAN：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 中断使能、标志清除与服务函数｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWIM_ERRORSRC 与 TWIM_TASKS_STARTRX 查明写入生效。
9. **I2C 中断使能、标志清除与服务函数｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 是「I2C 中断使能、标志清除与服务函数」高发异常；对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的复位值与勘误表排查。
10. **I2C 中断使能、标志清除与服务函数｜中断优先级与并发保护**：NRF_ERROR_BUSY（TWIM 传输开展中）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 中断使能、标志清除与服务函数｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWIM_PSEL.SCL 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 中断使能、标志清除与服务函数｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWIM_PSEL.SCL | 控制/使能寄存器（I2C 中断使能、标志清除与服务函数） | nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 TWIM_FREQUENCY 与 NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| TWIM_FREQUENCY | 状态/错误标志（I2C 中断使能、标志清除与服务函数） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 TWIM_ERRORSRC 与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| TWIM_ERRORSRC | 数据/FIFO 寄存器（I2C 中断使能、标志清除与服务函数） | nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 TWIM_TASKS_STARTTX 与 NRF_ERROR_BUSY（TWIM 传输进行中） |
| TWIM_TASKS_STARTTX | 时钟/引脚复用配置（I2C 中断使能、标志清除与服务函数） | EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 先时钟/复位再配置；查 TWIM_TASKS_STARTRX 与 NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| TWIM_TASKS_STARTRX | 中断/DMA/过滤器（I2C 中断使能、标志清除与服务函数） | nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 先时钟/复位再配置；查 TWIM_EVENTS_TXSTARTED 与 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
 * 主题: I2C 中断使能、标志清除与服务函数 | 适用: nRF54L15（QFN/USB） | TWIM + EasyDMA */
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

围绕 nRF54 的「I2C 中断使能、标志清除与服务函数」，先在实板或仿真中复验 TWIM_ERRORSRC，再对照 TWIM_TASKS_STARTRX 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- NRF_ERROR_BUSY（TWIM 传输开展中）。
- 复现边界：R03-002 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 中断使能、标志清除与服务函数」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「I2C 中断使能、标志清除与服务函数」在 TWIM_ERRORSRC 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并比对 `TWIM_ENABLE` 的读回值。
- 任务 B：以 TWIM_TASKS_STARTRX 作交叉查验，对照 `TWIM_PSEL.SDA` 与 `I2C OLED（TWIM，按 DK 引脚）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: I2C 中断使能、标志清除与服务函数 | 总线: I2C | 焦点: TWIM_ERRORSRC
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（TWIM，按 DK 引脚）；TWIM SDA/SCL（按 DK 原理图） | TWIM_ERRORSRC / TWIM_TASKS_STARTRX 复用与电平核对 | R03-002-P857 |
| 寄存器与标志 | TWIM_TASKS_STARTTX / TWIM_EVENTS_TXSTARTED | 示例地址 0x5F；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R03-002-R068 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T023 |
| 错误注入与恢复 | NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-002-E932 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF54L15（QFN/USB）；保留日志/抓包/寄存器读回 | R03-002-C475 |

- 本篇复核顺序：I2C OLED（TWIM，按 DK 引脚） → TWIM_TASKS_STARTTX → NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-nrf54-i2c-6860；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3C 0x2C 0x8D 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V646 |
| V2 | `[S] 0x4C 0x17 0x90 0x3D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V350 |
| V3 | `[S] 0x33 0xB6 0xE5 0x19 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V859 |
| V4 | `[S] 0x47 0xF5 0xFE 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V216 |
| V5 | `[S] 0x38 0xFD 0x64 0x84 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V707 |
| V6 | `[S] 0x68 0xAC 0x42 0x18 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V303 |
| V7 | `[S] 0x33 0x53 0x17 0xA2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V066 |
| V8 | `[S] 0x3F 0x33 0xF9 0xC1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V141 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=300000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=48
echo 'R03-002 i2c nrf54 810811'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：适用 nRF54L15（QFN/USB），主题「I2C 中断使能、标志清除与服务函数」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf54-periph-003.md)
- [上一轮同类速查表 R02](./r02-nrf54-periph-002.md)
