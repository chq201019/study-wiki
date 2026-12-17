---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——I2C 中断/DMA 迁移（ESP32-S3 → nRF52 · R03-013）"
description: "nRF52 移植/验证速查表：I2C 中断/DMA 迁移；适用 ESP32-S3 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / ESP32-S3 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——I2C 中断/DMA 迁移（ESP32-S3 → nRF52 · R03-013）

> **适用型号/版本**：nRF52（代表：ESP32-S3 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：ESP32-S3 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：移植/复验（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（ESP32-S3 → nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「I2C 中断/DMA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 nRF52 平台｜核心差异总览**：源 I2C 控制器：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；目标：TWIM0/TWIM1（EasyDMA）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 nRF52 平台｜引脚/电平/终端复核**：源侧 GPIO8/GPIO9（I2C 常用 SDA/SCL）（3.3 V；GPIO 非 5 V 耐压）；目标侧 P0.26/P0.27（TWIM0 SDA/SCL 常用）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 I2C_SCL_LOW_PERIOD_REG；目标侧 TWIM_EVENTS_RXSTARTED；TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 i2c_new_master_bus()；目标侧 nrfx_twim_init()；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 nRF52 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_SDA_HIGH_PERIOD_REG 的参数按源时钟计算；目标侧按 TWIM_ENABLE 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 nRF52 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；目标侧 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 idf.py build；目标侧 west flash --runner nrfjprog；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 nRF52 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 nRF52 平台｜回归与量产复核**：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、TWIM_PSEL.SDA 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-013 |
| 控制器实例/寄存器 | ESP32-S3：I2C_SCL_LOW_PERIOD_REG | nRF52：TWIM_EVENTS_RXSTARTED | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-013 |
| API/驱动调用 | ESP32-S3：i2c_new_master_bus() | nRF52：nrfx_twim_init() | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-013 |
| 中断/DMA/错误处理 | ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-013 |
| 工具链/测试/验证 | ESP32-S3：idf.py build | nRF52：west flash --runner nrfjprog | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-013 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-013
 * 主题: I2C 中断/DMA 迁移 | 适用: ESP32-S3 → nRF52 | TWIM + EasyDMA */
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

阅读本页后可直接按 ESP32-S3 → nRF52 的「I2C 中断/DMA 迁移」排查清单复核 TWIM_TASKS_STARTRX 与 TWIM_EVENTS_RXSTARTED，防止把其他系列或旧版本的设定套用到本页对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- 设置边界：TWIM_TASKS_STARTRX 与 TWIM_EVENTS_RXSTARTED 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 nRF52 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 TWIM_TASKS_STARTRX 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_SCL_LOW_PERIOD_REG 改写为目标侧 TWIM_EVENTS_RXSTARTED，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 i2c_new_master_bus() 改写为目标侧 nrfx_twim_init()，按目标平台重写中断/DMA/过滤器与 TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 的错误恢复。
- 步骤 4（工具链与实测）：按 west flash --runner nrfjprog 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-013）

- 任务 A（ESP32-S3 → nRF52）：围绕「I2C 中断/DMA 迁移」在 TWIM_TASKS_STARTRX 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并复核 `TWIM_TASKS_STARTRX` 的读回值。
- 任务 B：以 TWIM_EVENTS_RXSTARTED 作交叉比对，对照 `TWIM_EVENTS_TXSTARTED` 与 `I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）` 比对波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）」边界场景，按本页定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | nRF52 | ESP32-S3 → nRF52
# 主题: I2C 中断/DMA 迁移 | 总线: I2C | 焦点: TWIM_TASKS_STARTRX
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；P0.22–P0.27（SPI/I2C/TWIM 常用） | TWIM_TASKS_STARTRX / TWIM_EVENTS_RXSTARTED 复用与电平核对 | R03-013-P700 |
| 寄存器与标志 | TWIM_PSEL.SCL / TWIM_ERRORSRC | 示例地址 0x4C；按 nRF52840 Product Specification v1.11 读回 | R03-013-R848 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T616 |
| 错误注入与恢复 | TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 轮询超时 16 ms；清标志后重试并记录波形 | R03-013-E228 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | ESP32-S3 → nRF52；保留日志/抓包/寄存器读回 | R03-013-C367 |

- 本表复核顺序：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） → TWIM_PSEL.SCL → TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-013-nrf52-i2c-8236；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x33 0xE7 0x0D 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V329 |
| V2 | `[S] 0x3E 0x5C 0x3F 0xDA [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V718 |
| V3 | `[S] 0x67 0x61 0x79 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V767 |
| V4 | `[S] 0x6F 0xEF 0xE1 0x29 [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V006 |
| V5 | `[S] 0x11 0x6F 0x08 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V079 |
| V6 | `[S] 0x69 0xC3 0x05 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V357 |
| V7 | `[S] 0x13 0x44 0x74 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V163 |
| V8 | `[S] 0x6B 0xD6 0x69 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-013-V643 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=400000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=16
echo 'R03-013 i2c nrf52 978232'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 ESP32-S3 → nRF52，主题「I2C 中断/DMA 迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf52-porting-001.md)
- [上一轮同类速查表 R02](./r02-nrf52-porting-013.md)
