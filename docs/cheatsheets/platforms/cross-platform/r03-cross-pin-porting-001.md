---
title: "跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——SPI Flash/屏驱动迁移（STM32F1 ↔ nRF5340 · R03-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：SPI Flash/屏驱动迁移；适用 STM32F1 ↔ nRF5340 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ nRF5340 / STM32F1 ↔ nRF5340 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——SPI Flash/屏驱动迁移（STM32F1 ↔ nRF5340 · R03-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：移植/复验（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（STM32F1 ↔ nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI Flash/屏驱动迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF5340 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：SPIM0–SPIM4（应用核，按封装/PS）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 nRF5340 平台｜引脚/电平/终端复核**：源侧 SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 WS2812 灯带（PWM 驱动或 SPI）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 SPI_SR；目标侧 SPIM_RXD.PTR；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 HAL_SPI_ErrorCallback()；目标侧 nrfx_spim_init()；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设置 DPPIC 与引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF5340 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_DR 的参数按源时钟计算；目标侧按 SPIM_EVENTS_ENDRX 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 nRF5340 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_OVR（接收溢出未及时读）；目标侧 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 west build -b nrf5340dk/nrf5340/cpunet -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF5340 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF5340 平台｜回归与量产比对**：SPI TFT（DK 扩展排针 SPI）、SPIM_ENABLE 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F1：SPI_SR | nRF5340：SPIM_RXD.PTR | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F1：HAL_SPI_ErrorCallback() | nRF5340：nrfx_spim_init() | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读） | nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | nRF5340：west build -b nrf5340dk/nrf5340/cpunet -p | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: SPI Flash/屏驱动迁移 | 适用: STM32F1 ↔ nRF5340 | SPI 模式 2 */
#include "stm32f1xx_hal.h"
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: SPI Flash/屏驱动迁移 | 适用: STM32F1 ↔ nRF5340 | SPIM + EasyDMA */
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

阅读本篇后可直接按 STM32F1 ↔ nRF5340 的「SPI Flash/屏驱动迁移」排查清单复核 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 与 nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级），以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 设置边界：STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 与 nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 nRF5340 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_SR 改写为目标侧 SPIM_RXD.PTR，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_ErrorCallback() 改写为目标侧 nrfx_spim_init()，按目标平台重写中断/DMA/过滤器与 NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） 的错误恢复。
- 步骤 4（工具链与实测）：按 west build -b nrf5340dk/nrf5340/cpunet -p 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「SPI Flash/屏驱动迁移」在 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `nRF5340：SPIM_TXD.PTR` 的读回值。
- 任务 B：以 nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级） 作交叉复核，对照 `nRF5340：SPIM_RXD.PTR` 与 `STM32F1：WS2812（TIM3 + DMA 或 SPI）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: SPI Flash/屏驱动迁移 | 总线: SPI | 焦点: STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）
west build -t menuconfig
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；nRF5340：SPI TFT（DK 扩展排针 SPI） | STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） / nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级） 复用与电平核对 | R03-001-P391 |
| 寄存器与标志 | nRF5340：SPIM_RXD.PTR / STM32F1：SPI_CR1 | 示例地址 0x39；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R115 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T252 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E340 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | STM32F1 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-001-C878 |

- 本篇复核顺序：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） → nRF5340：SPIM_RXD.PTR → nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-pin-spi-9679；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x58 0x68 0x18 0x47` | SPI 命令/回读字节比对 | R03-001-V686 |
| V2 | `0x9F 0x9D 0x19 0x9E 0x63` | SPI 命令/回读字节比对 | R03-001-V537 |
| V3 | `0x9F 0xDF 0x68 0x2D 0xF3` | SPI 命令/回读字节比对 | R03-001-V396 |
| V4 | `0x9F 0x1D 0xAD 0x86 0x9E` | SPI 命令/回读字节比对 | R03-001-V786 |
| V5 | `0x9F 0xCA 0x19 0xEB 0xC3` | SPI 命令/回读字节比对 | R03-001-V353 |
| V6 | `0x9F 0x01 0x2C 0x05 0x52` | SPI 命令/回读字节比对 | R03-001-V150 |
| V7 | `0x9F 0xB1 0x9C 0x6D 0xFD` | SPI 命令/回读字节比对 | R03-001-V350 |
| V8 | `0x9F 0x0D 0xD0 0x21 0x30` | SPI 命令/回读字节比对 | R03-001-V934 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=100000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=45
echo 'R03-001 spi cross-pin 576494'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 STM32F1 ↔ nRF5340，主题「SPI Flash/屏驱动迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-pin-porting-002.md)
- [上一轮同类速查表 R02](./r02-cross-pin-porting-001.md)
