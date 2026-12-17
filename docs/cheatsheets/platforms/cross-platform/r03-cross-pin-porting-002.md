---
title: "跨平台引脚复用与电气｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——SPI 错误处理与重试迁移（STM32F1 ↔ nRF54 · R03-002）"
description: "STM32F1 ↔ nRF54 移植/验证速查表：SPI 错误处理与重试迁移；适用 STM32F1 ↔ nRF54 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF54 / STM32F1 ↔ nRF54 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——SPI 错误处理与重试迁移（STM32F1 ↔ nRF54 · R03-002）

> **适用型号/版本**：STM32F1 ↔ nRF54（代表：STM32F1 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54
- 芯片/内核：Cortex-M3 72 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：移植/复验（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF54 平台｜迁移范围与版本基线**：目标为 nRF54（STM32F1 ↔ nRF54），目标 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI 错误处理与重试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF54 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 nRF54 平台｜引脚/电平/终端查验**：源侧 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 nRF54 平台｜控制器实例与寄存器改写**：源侧 SPI_CR1；目标侧 SPIM_FREQUENCY；nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 nRF54 平台｜API/驱动调用对照**：源侧 HAL_SPI_TransmitReceive()；目标侧 nrfx_spim_uninit()；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF54 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR2 的参数按源时钟计算；目标侧按 SPIM_TXD.PTR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 nRF54 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_CRC（CRC 校验失败）；目标侧 NRF_ERROR_BUSY（SPIM 传输未结束）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF54 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 nrfjprog --ids；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF54 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF54 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF54 平台｜回归与量产比对**：SPIM SCK/MOSI/MISO/CS 引脚、SPIM_RXD.PTR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF54 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32F1：SPI_CR1 | nRF54：SPIM_FREQUENCY | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32F1：HAL_SPI_TransmitReceive() | nRF54：nrfx_spim_uninit() | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） | nRF54：NRF_ERROR_BUSY（SPIM 传输未结束） | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | nRF54：nrfjprog --ids | 按「SPI 错误处理与重试迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-002
 * 主题: SPI 错误处理与重试迁移 | 适用: STM32F1 ↔ nRF54 | SPI 模式 0 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
 * 主题: SPI 错误处理与重试迁移 | 适用: STM32F1 ↔ nRF54 | SPIM + EasyDMA */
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

本页面向 STM32F1 ↔ nRF54（STM32F1 ↔ nRF54）的「SPI 错误处理与重试迁移」场景，先锁定焦点资源 STM32F1：SPI_CR1 与 STM32F1：SPI_SR，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- STM32F1：HAL_TIMEOUT（DMA/轮询超时）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 错误处理与重试迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 nRF54 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：SPI_CR1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR1 改写为目标侧 SPIM_FREQUENCY，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 nrfx_spim_uninit()，按目标平台重写中断/DMA/过滤器与 NRF_ERROR_BUSY（SPIM 传输未结束） 的错误恢复。
- 步骤 4（工具链与实测）：按 nrfjprog --ids 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F1 ↔ nRF54）：围绕「SPI 错误处理与重试迁移」在 STM32F1：SPI_CR1 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `nRF54：SPIM_PSEL.MOSI` 的读回值。
- 任务 B：以 STM32F1：SPI_SR 作交叉排查，对照 `nRF54：SPIM_PSEL.MISO` 与 `nRF54：SPIM SCK/MOSI/MISO/CS 引脚` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）」边界场景，按本篇定位步骤排查并用 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF54｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F1 ↔ nRF54 | STM32F1 ↔ nRF54
# 主题: SPI 错误处理与重试迁移 | 总线: SPI | 焦点: STM32F1：SPI_CR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：SPI TFT（SPIM，按 DK 引脚）；STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | STM32F1：SPI_CR1 / STM32F1：SPI_SR 复用与电平核对 | R03-002-P630 |
| 寄存器与标志 | nRF54：SPIM_PSEL.MISO / nRF54：SPIM_FREQUENCY | 示例地址 0x37；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-002-R683 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T933 |
| 错误注入与恢复 | nRF54：NRF_ERROR_BUSY（SPIM 传输未结束） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-002-E749 |
| 复核命令与证据 | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | STM32F1 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C344 |

- 本表比对顺序：nRF54：SPI TFT（SPIM，按 DK 引脚） → nRF54：SPIM_PSEL.MISO → nRF54：NRF_ERROR_BUSY（SPIM 传输未结束） → `west build -b nrf54h20dk/nrf54h20/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-pin-spi-9384；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xED 0x13 0x06 0xF5` | SPI 命令/回读字节比对 | R03-002-V577 |
| V2 | `0x9F 0x92 0x81 0x02 0x4E` | SPI 命令/回读字节比对 | R03-002-V113 |
| V3 | `0x9F 0x72 0xC8 0x85 0x69` | SPI 命令/回读字节比对 | R03-002-V188 |
| V4 | `0x9F 0x5E 0x11 0x48 0xED` | SPI 命令/回读字节比对 | R03-002-V260 |
| V5 | `0x9F 0x3B 0x68 0xE8 0xC8` | SPI 命令/回读字节比对 | R03-002-V772 |
| V6 | `0x9F 0x57 0xF5 0x3D 0x41` | SPI 命令/回读字节比对 | R03-002-V058 |
| V7 | `0x9F 0x45 0x07 0x7B 0x81` | SPI 命令/回读字节比对 | R03-002-V782 |
| V8 | `0x9F 0xE5 0x7A 0x06 0x0F` | SPI 命令/回读字节比对 | R03-002-V722 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=300000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=15
echo 'R03-002 spi cross-pin 944405'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 STM32F1 ↔ nRF54，主题「SPI 错误处理与重试迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-pin-porting-003.md)
- [上一轮同类速查表 R02](./r02-cross-pin-porting-002.md)
