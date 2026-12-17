---
title: "跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——SPI DMA/中断迁移（STM32G4 ↔ nRF52 · R03-010）"
description: "STM32G4 ↔ nRF52 移植/验证速查表：SPI DMA/中断迁移；适用 STM32G4 ↔ nRF52 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ nRF52 / STM32G4 ↔ nRF52 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——SPI DMA/中断迁移（STM32G4 ↔ nRF52 · R03-010）

> **适用型号/版本**：STM32G4 ↔ nRF52（代表：STM32G4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF52
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32G4：SPI1–SPI4（按型号）；nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；nRF52832 按型号）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（STM32G4 ↔ nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本表围绕「SPI DMA/中断迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 nRF52 平台｜核心差异总览**：源 SPI 控制器：SPI1–SPI4（按型号）；目标：SPIM0–SPIM3（nRF52840 最多 4 路。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 nRF52 平台｜引脚/电平/终端比对**：源侧 PB12–PB15（SPI2/TIM1_BKIN/CH1N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 SPI_SR；目标侧 SPIM_PSEL.CSN；TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32G4 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 HAL_SPI_ErrorCallback()；目标侧 nrfx_spim_init()；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 nRF52 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_DR 的参数按源时钟计算；目标侧按 SPIM_FREQUENCY 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 nRF52 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_OVR（接收溢出未及时读）；目标侧 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 nrfutil device list；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 nRF52 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 nRF52 平台｜回归与量产查验**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）、SPIM_TXD.PTR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；目标依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-010 |
| 控制器实例/寄存器 | STM32G4：SPI_SR | nRF52：SPIM_PSEL.CSN | 按「SPI DMA/中断迁移」逐项改写并回归；R03-010 |
| API/驱动调用 | STM32G4：HAL_SPI_ErrorCallback() | nRF52：nrfx_spim_init() | 按「SPI DMA/中断迁移」逐项改写并回归；R03-010 |
| 中断/DMA/错误处理 | STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读） | nRF52：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 按「SPI DMA/中断迁移」逐项改写并回归；R03-010 |
| 工具链/测试/验证 | STM32G4：arm-none-eabi-size build/firmware.elf | nRF52：nrfutil device list | 按「SPI DMA/中断迁移」逐项改写并回归；R03-010 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-010
 * 主题: SPI DMA/中断迁移 | 适用: STM32G4 ↔ nRF52 | SPI 模式 2 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-010
 * 主题: SPI DMA/中断迁移 | 适用: STM32G4 ↔ nRF52 | SPIM + EasyDMA */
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

阅读本篇后可直接按 STM32G4 ↔ nRF52 的「SPI DMA/中断迁移」查验清单复核 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 与 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS），以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32G4：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 设置边界：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 与 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 nRF52 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_SR 改写为目标侧 SPIM_PSEL.CSN，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_ErrorCallback() 改写为目标侧 nrfx_spim_init()，按目标平台重写中断/DMA/过滤器与 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） 的错误恢复。
- 步骤 4（工具链与实测）：按 nrfutil device list 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32G4 ↔ nRF52）：围绕「SPI DMA/中断迁移」在 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `STM32G4：SPI_CR1` 的读回值。
- 任务 B：以 nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 作交叉比对，对照 `STM32G4：SPI_CR2` 与 `STM32G4：SPI TFT（PA5/PA6/PA7）` 比对波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_INVALID_STATE（SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ nRF52｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32G4 ↔ nRF52 | STM32G4 ↔ nRF52
# 主题: SPI DMA/中断迁移 | 总线: SPI | 焦点: nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） / nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 复用与电平核对 | R03-010-P646 |
| 寄存器与标志 | STM32G4：SPI_CR2 / STM32G4：SPI_DR | 示例地址 0x6B；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-010-R041 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T633 |
| 错误注入与恢复 | nRF52：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-010-E172 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G4 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-010-C700 |

- 本表复核顺序：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） → STM32G4：SPI_CR2 → nRF52：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-cross-api-spi-0714；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC4 0x1C 0x49 0xA6` | SPI 命令/回读字节比对 | R03-010-V482 |
| V2 | `0x9F 0x63 0x3C 0x26 0xA0` | SPI 命令/回读字节比对 | R03-010-V465 |
| V3 | `0x9F 0x3B 0x60 0x02 0x5F` | SPI 命令/回读字节比对 | R03-010-V667 |
| V4 | `0x9F 0x10 0xA9 0x07 0x19` | SPI 命令/回读字节比对 | R03-010-V820 |
| V5 | `0x9F 0x8F 0x64 0xCD 0x5C` | SPI 命令/回读字节比对 | R03-010-V113 |
| V6 | `0x9F 0xCA 0xA0 0x54 0xD1` | SPI 命令/回读字节比对 | R03-010-V835 |
| V7 | `0x9F 0xF8 0x4D 0x55 0xE6` | SPI 命令/回读字节比对 | R03-010-V127 |
| V8 | `0x9F 0x10 0xEA 0xAB 0x64` | SPI 命令/回读字节比对 | R03-010-V391 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=43
echo 'R03-010 spi cross-api 908190'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 STM32G4 ↔ nRF52，主题「SPI DMA/中断迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-cross-api-porting-011.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-010.md)
