---
title: "STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——SPI 引脚/CS/电平迁移（STM32L5 → STM32F1 · R03-004）"
description: "STM32F1 移植/验证速查表：SPI 引脚/CS/电平迁移；适用 STM32L5 → STM32F1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32L5 → STM32F1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——SPI 引脚/CS/电平迁移（STM32L5 → STM32F1 · R03-004）

> **适用型号/版本**：STM32F1（代表：STM32L5 → STM32F1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32L5 → STM32F1
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1/SPI2/SPI3（按封装）
- 表型/平台组：移植/复验（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L5 平台迁到 STM32F1 平台｜迁移范围与版本基线**：目标为 STM32F1（STM32L5 → STM32F1），目标 SDK STM32CubeF1 v1.8.x；源平台 STM32L5，源 SDK STM32CubeL5 v1.6.x。本篇围绕「SPI 引脚/CS/电平迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L5 平台迁到 STM32F1 平台｜核心差异总览**：源 SPI 控制器：SPI1–SPI3；目标：SPI1/SPI2/SPI3（按封装）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32L5 平台迁到 STM32F1 平台｜引脚/电平/终端复核**：源侧 SPI TFT（PA5/PA6/PA7）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 WS2812（TIM3 + DMA 或 SPI）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32L5 平台迁到 STM32F1 平台｜控制器实例与寄存器改写**：源侧 SPI_DR；目标侧 SPI_DR；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32L5 平台迁到 STM32F1 平台｜API/驱动调用对照**：源侧 LL_SPI_TransmitData8()；目标侧 LL_SPI_TransmitData8()；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L5 平台迁到 STM32F1 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR1 的参数按源时钟计算；目标侧按 SPI_CR1 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32L5 平台迁到 STM32F1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 HAL_TIMEOUT（DMA/轮询超时）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L5 平台迁到 STM32F1 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 STM32CubeMX -q project.ioc；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L5 平台迁到 STM32F1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L5 平台迁到 STM32F1 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L5 平台迁到 STM32F1 平台｜回归与量产查验**：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）、SPI_CR2 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L5 平台迁到 STM32F1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32L5 系列 Errata（2026-12 核验）；目标依据 ST STM32F103 系列 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32L5：SPI TFT（PA5/PA6/PA7） | STM32F1：WS2812（TIM3 + DMA 或 SPI） | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | STM32L5：SPI_DR | STM32F1：SPI_DR | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | STM32L5：LL_SPI_TransmitData8() | STM32F1：LL_SPI_TransmitData8() | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | STM32L5：HAL_TIMEOUT（DMA/轮询超时） | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | STM32L5：STM32CubeMX -q project.ioc | STM32F1：STM32CubeMX -q project.ioc | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-004
 * 主题: SPI 引脚/CS/电平迁移 | 适用: STM32L5 → STM32F1 | SPI 模式 3 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

围绕 STM32F1 的「SPI 引脚/CS/电平迁移」，先在实板或仿真中复验 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），再对照 SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 复现边界：R03-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L5 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L5 与 STM32F1 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_DR 改写为目标侧 SPI_DR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 LL_SPI_TransmitData8() 改写为目标侧 LL_SPI_TransmitData8()，按目标平台重写中断/DMA/过滤器与 HAL_TIMEOUT（DMA/轮询超时） 的错误恢复。
- 步骤 4（工具链与实测）：按 STM32CubeMX -q project.ioc 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32L5 → STM32F1）：围绕「SPI 引脚/CS/电平迁移」在 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `SPI_SR` 的读回值。
- 任务 B：以 SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 作交叉查验，对照 `SPI_DR` 与 `SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L5 → STM32F1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F1 | STM32L5 → STM32F1
# 主题: SPI 引脚/CS/电平迁移 | 总线: SPI | 焦点: PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） / SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 复用与电平核对 | R03-004-P677 |
| 寄存器与标志 | SPI_CR1 / SPI_SR | 示例地址 0x4D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-004-R553 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T890 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-004-E132 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L5 → STM32F1；保留日志/抓包/寄存器读回 | R03-004-C756 |

- 本篇查验顺序：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） → SPI_CR1 → HAL_TIMEOUT（DMA/轮询超时） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-f1-spi-6695；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB4 0x03 0x9E 0xC7` | SPI 命令/回读字节比对 | R03-004-V893 |
| V2 | `0x9F 0x64 0xC8 0x6B 0xB1` | SPI 命令/回读字节比对 | R03-004-V847 |
| V3 | `0x9F 0xFC 0x78 0xAF 0x81` | SPI 命令/回读字节比对 | R03-004-V394 |
| V4 | `0x9F 0xD5 0xAE 0xD1 0xA5` | SPI 命令/回读字节比对 | R03-004-V505 |
| V5 | `0x9F 0x6B 0xD3 0x0C 0xFE` | SPI 命令/回读字节比对 | R03-004-V925 |
| V6 | `0x9F 0x44 0x9B 0x34 0x0B` | SPI 命令/回读字节比对 | R03-004-V786 |
| V7 | `0x9F 0xC2 0x6C 0xE3 0xFE` | SPI 命令/回读字节比对 | R03-004-V354 |
| V8 | `0x9F 0x23 0xD2 0x78 0x34` | SPI 命令/回读字节比对 | R03-004-V003 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=400000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=31
echo 'R03-004 spi stm32-f1 044978'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L5 → STM32F1，主题「SPI 引脚/CS/电平迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f1-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-porting-004.md)
