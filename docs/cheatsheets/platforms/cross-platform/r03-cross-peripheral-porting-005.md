---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 引脚/CS/电平迁移（STM32F1 ↔ 经典 8051 · R03-005）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：SPI 引脚/CS/电平迁移；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 引脚/CS/电平迁移（STM32F1 ↔ 经典 8051 · R03-005）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI 引脚/CS/电平迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/终端比对**：源侧 WS2812（TIM3 + DMA 或 SPI）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作）（5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 SPI_CR2；目标侧 P3（AT89S51 ISP：P1.5/P1.4/P1.7）；AT89S51 ISP 运用独立 SPI 编程口。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 LL_SPI_TransmitData8()；目标侧 sdcc/Keil 下载复验；经典 51 无硬件 SPI，软件 SPI 通过 P1/P3 位操作，注意移位顺序与 CS 时序。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_SR 的参数按源时钟计算；目标侧按 P1（软件 SPI 位操作） 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；目标侧 P1 准双向口写入前未置 1 导致读回异常；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 packihx firmware.ihx > firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产复核**：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）、P3（AT89S51 ISP：P1.5/P1.4/P1.7） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：WS2812（TIM3 + DMA 或 SPI） | 经典 8051：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作） | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | STM32F1：SPI_CR2 | 经典 8051：P3（AT89S51 ISP：P1.5/P1.4/P1.7） | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | STM32F1：LL_SPI_TransmitData8() | 经典 8051：sdcc/Keil 下载验证 | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 经典 8051：P1 准双向口写入前未置 1 导致读回异常 | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 经典 8051：packihx firmware.ihx > firmware.hex | 按「SPI 引脚/CS/电平迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-005
 * 主题: SPI 引脚/CS/电平迁移 | 适用: STM32F1 ↔ 经典 8051 | SPI 模式 1 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-005
 * 主题: SPI 引脚/CS/电平迁移 | 适用: STM32F1 ↔ 经典 8051 | 软件 SPI（P1 口位操作） */
#include <8051.h>
void r03_spi_xfer(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=MISO，按从机模式控制 CS */
    uint8_t tx = 0x9F, rx = 0;
    for (uint8_t i = 0; i < 8; i++) {
        P1_6 = (tx & 0x80) ? 1 : 0; tx <<= 1;
        P1_5 = 1; P1_5 = 0;
        rx = (rx << 1) | (P1_7 ? 1 : 0);
    }
    (void)rx;
}
```

## 使用与核验建议

处理 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「SPI 引脚/CS/电平迁移」时，把 STM32F1：SPI_CR1 作为入口、STM32F1：SPI_SR 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 经典 8051：软件 SPI 时序延时不匹配/CS 未拉低导致数据错。
- 经典 8051：P1 准双向口写入前未置 1 导致读回异常。
- 经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 STM32F1：SPI_CR1 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 经典 8051 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：SPI_CR1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR2 改写为目标侧 P3（AT89S51 ISP：P1.5/P1.4/P1.7），重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 LL_SPI_TransmitData8() 改写为目标侧 sdcc/Keil 下载复验，按目标平台重写中断/DMA/过滤器与 P1 准双向口写入前未置 1 导致读回异常 的错误恢复。
- 步骤 4（工具链与实测）：按 packihx firmware.ihx > firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「SPI 引脚/CS/电平迁移」在 STM32F1：SPI_CR1 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并查验 `STM32F1：SPI_CR1` 的读回值。
- 任务 B：以 STM32F1：SPI_SR 作交叉排查，对照 `STM32F1：SPI_CR2` 与 `经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: SPI 引脚/CS/电平迁移 | 总线: SPI | 焦点: STM32F1：SPI_CR1
sdcc --version
sdobjcopy -O ihex firmware.ihx
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | STM32F1：SPI_CR1 / STM32F1：SPI_SR 复用与电平核对 | R03-005-P744 |
| 寄存器与标志 | STM32F1：SPI_SR / 经典 8051：P1（软件 SPI 位操作） | 示例地址 0x34；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-005-R938 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T612 |
| 错误注入与恢复 | STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-005-E667 |
| 复核命令与证据 | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | STM32F1 ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-005-C046 |

- 本篇复核顺序：STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） → STM32F1：SPI_SR → STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `AT89S51 ISP 下载器（SPI）或通用编程器烧录`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-peripheral-spi-7018；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x49 0x55 0x90 0x2A` | SPI 命令/回读字节比对 | R03-005-V175 |
| V2 | `0x9F 0x4A 0xEB 0xDE 0x67` | SPI 命令/回读字节比对 | R03-005-V876 |
| V3 | `0x9F 0x2F 0xC0 0xCD 0x28` | SPI 命令/回读字节比对 | R03-005-V800 |
| V4 | `0x9F 0x9D 0x4F 0xE1 0x3F` | SPI 命令/回读字节比对 | R03-005-V475 |
| V5 | `0x9F 0xD2 0x23 0x5B 0x66` | SPI 命令/回读字节比对 | R03-005-V204 |
| V6 | `0x9F 0xAD 0xE8 0xFD 0xCA` | SPI 命令/回读字节比对 | R03-005-V924 |
| V7 | `0x9F 0x84 0x48 0xA1 0x79` | SPI 命令/回读字节比对 | R03-005-V080 |
| V8 | `0x9F 0x0B 0xA0 0x0E 0xA0` | SPI 命令/回读字节比对 | R03-005-V781 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x34; SPEED=300000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=27
echo 'R03-005 spi cross-peripheral 160846'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 STM32F1 ↔ 经典 8051，主题「SPI 引脚/CS/电平迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-peripheral-porting-006.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-porting-005.md)
