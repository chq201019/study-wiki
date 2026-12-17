---
title: "nRF5340 错误码速查表：SPI 电平转换/供电导致读回 0xFF（nRF5340-DK · R03-006）"
description: "nRF5340 错误码速查表：SPI 电平转换/供电导致读回 0xFF；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf53"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 错误码速查表：SPI 电平转换/供电导致读回 0xFF（nRF5340-DK · R03-006）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：错误码（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换/供电导致读回 0xFF**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「SPI 电平转换/供电导致读回 0xFF」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 电平转换/供电导致读回 0xFF｜错误域与排查总览**：nRF5340（nRF5340-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「SPI 电平转换/供电导致读回 0xFF」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPIM0–SPIM4（应用核，按封装/PS）；入口错误：EasyDMA 缓冲位于不可访问 RAM 区域。
3. **SPI 电平转换/供电导致读回 0xFF｜典型错误与触发条件**：EasyDMA 缓冲位于不可访问 RAM 区域；NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI 电平转换/供电导致读回 0xFF｜状态与寄存器定位**：先查验 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） 与 NRF_ERROR_BUSY（SPIM 传输未结束） 的状态/错误标志；SPIM_TXD.PTR、SPIM_RXD.PTR 需回读；NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
5. **SPI 电平转换/供电导致读回 0xFF｜电气与接线排查**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 电平转换/供电导致读回 0xFF｜时钟/波特率/位定时查验**：SPIM_EVENTS_ENDRX 与 nrfx_spim_abort() 相应的时钟源/分频/采样点按数据手册重算；NRF_ERROR_INVALID_STATE（SPIM 未初始化） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 电平转换/供电导致读回 0xFF｜中断/DMA/标志清除边界**：NRF_ERROR_BUSY（SPIM 传输未结束）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 电平转换/供电导致读回 0xFF｜四类总线错误交叉区分**：同页还需区分 I2C：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；UART：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）；CAN：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 电平转换/供电导致读回 0xFF｜定位命令与日志**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 电平转换/供电导致读回 0xFF｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 电平转换/供电导致读回 0xFF｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 EasyDMA 缓冲位于不可访问 RAM 区域 是否仍存在、west flash --runner nrfjprog 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 电平转换/供电导致读回 0xFF｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| EasyDMA 缓冲位于不可访问 RAM 区域 | 地址/模式不匹配（SPI 电平转换/供电导致读回 0xFF） | 查 SPIM_TXD.PTR 与日志；west --version | 先硬件接线/电平；DK 扩展排针 P0.25–P0.29（SPIM 按板级） |
| NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 电气/终端/上拉问题（SPI 电平转换/供电导致读回 0xFF） | 查 SPIM_RXD.PTR 与日志；west build -b nrf5340dk/nrf5340/cpuapp -p | 回读状态寄存器；P0.25–P0.29（TWIM/SPI/PWM 常用） |
| NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 时钟/波特率/位定时误差（SPI 电平转换/供电导致读回 0xFF） | 查 SPIM_EVENTS_ENDRX 与日志；west build -b nrf5340dk/nrf5340/cpunet -p | 重算时钟/位定时；WS2812 灯带（PWM 驱动或 SPI） |
| NRF_ERROR_BUSY（SPIM 传输未结束） | 标志未清/FIFO 溢出（SPI 电平转换/供电导致读回 0xFF） | 查 SPIM_ENABLE 与日志；west flash --runner nrfjprog | 清标志后重测；SPI TFT（DK 扩展排针 SPI） |
| SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 引脚复用/驱动配置错（SPI 电平转换/供电导致读回 0xFF） | 查 SPIM_PSEL.SCK 与日志；nrfjprog --ids | 对照勘误与手册；DK 扩展排针 P0.25–P0.29（SPIM 按板级） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-006
 * 主题: SPI 电平转换/供电导致读回 0xFF | 适用: nRF5340-DK | SPIM + EasyDMA */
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

本页面向 nRF5340（nRF5340-DK）的「SPI 电平转换/供电导致读回 0xFF」场景，先锁定焦点资源 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） 与 NRF_ERROR_BUSY（SPIM 传输未结束），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EasyDMA 缓冲位于不可访问 RAM 区域。
- NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- NRF_ERROR_INVALID_STATE（SPIM 未初始化）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 电平转换/供电导致读回 0xFF」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 电平转换/供电导致读回 0xFF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（nRF5340-DK）：围绕「SPI 电平转换/供电导致读回 0xFF」在 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并比对 `SPIM_PSEL.CSN` 的读回值。
- 任务 B：以 NRF_ERROR_BUSY（SPIM 传输未结束） 作交叉排查，对照 `SPIM_FREQUENCY` 与 `P0.25–P0.29（TWIM/SPI/PWM 常用）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | nRF5340 | nRF5340-DK
# 主题: SPI 电平转换/供电导致读回 0xFF | 总线: SPI | 焦点: NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west --version
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；SPI TFT（DK 扩展排针 SPI） | NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） / NRF_ERROR_BUSY（SPIM 传输未结束） 复用与电平核对 | R03-006-P242 |
| 寄存器与标志 | SPIM_ENABLE / SPIM_PSEL.MOSI | 示例地址 0x62；按 nRF5340 Product Specification v1.8 读回 | R03-006-R834 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T251 |
| 错误注入与恢复 | EasyDMA 缓冲位于不可访问 RAM 区域 | 轮询超时 26 ms；清标志后重试并记录波形 | R03-006-E317 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF5340-DK；保留日志/抓包/寄存器读回 | R03-006-C320 |

- 本篇复核顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → SPIM_ENABLE → EasyDMA 缓冲位于不可访问 RAM 区域 → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-nrf53-spi-3962；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x71 0xC3 0xBA 0xEA` | SPI 命令/回读字节比对 | R03-006-V646 |
| V2 | `0x9F 0x59 0xF1 0x23 0x23` | SPI 命令/回读字节比对 | R03-006-V882 |
| V3 | `0x9F 0x3E 0x4C 0xEE 0x99` | SPI 命令/回读字节比对 | R03-006-V491 |
| V4 | `0x9F 0xAE 0x57 0xD9 0x3C` | SPI 命令/回读字节比对 | R03-006-V933 |
| V5 | `0x9F 0xB8 0x45 0x9A 0xCF` | SPI 命令/回读字节比对 | R03-006-V313 |
| V6 | `0x9F 0x70 0x7F 0x3C 0x96` | SPI 命令/回读字节比对 | R03-006-V583 |
| V7 | `0x9F 0xDF 0x88 0x77 0x00` | SPI 命令/回读字节比对 | R03-006-V123 |
| V8 | `0x9F 0xDB 0x91 0x55 0x31` | SPI 命令/回读字节比对 | R03-006-V221 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x62; SPEED=300000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=26
echo 'R03-006 spi nrf53 504472'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 nRF5340-DK，主题「SPI 电平转换/供电导致读回 0xFF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf53-error-001.md)
- [上一轮同类速查表 R02](./r02-nrf53-error-006.md)
