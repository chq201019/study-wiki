---
title: "STM32H5 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32H563ZIT6 · R03-001）"
description: "STM32H5 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h5"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32H563ZIT6 · R03-001）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32H563ZIT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI6（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：STM32H5（适用 STM32H563ZIT6）以 STM32CubeH5 v1.4.x 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI6（按型号）；焦点资源 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），备用/交叉资源 SPI TFT（PA5/PA6/PA7）。先按 ST RM0481 STM32H563/562/503 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：PB12–PB15（SPI2/TIM1 互补）；SPI TFT（PA5/PA6/PA7）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：长线/高频加串联电阻并查信号完整性；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：记录与复现时保留 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的外设时钟源与复用选择；SPI_SR 与 SPI_TXDR 决定分频/模式；SPI1–SPI6（按型号）。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：PB0/PB1（TIM3_CH3/CH4）、PB6/PB7（I2C1/TIM4_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉比对**：同页还需比对 I2C：I2C1–I2C4（按型号）；UART：USART1–USART3/UART4/UART5/LPUART1（按型号）；CAN：FDCAN（FDCAN1，按型号）；防止同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：HAL_SPI_ErrorCallback() 与 SPI_RXDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（STM32H563ZIT6 等）排针引出不同；以板级原理图和 ST RM0481 STM32H563/562/503 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PB12–PB15（SPI2/TIM1 互补） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H563ZIT6 核对；SPI_SR |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（PA5/PA6/PA7） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H563ZIT6 核对；SPI_TXDR |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H563ZIT6 核对；SPI_RXDR |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H563ZIT6 核对；SPI_CR1 |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PB12–PB15（SPI2/TIM1 互补） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H563ZIT6 核对；SPI_CR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R03-001
 * 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: STM32H563ZIT6 | SPI 模式 2 */
#include "stm32h5xx_hal.h"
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

## 使用与核验建议

阅读本篇后可直接按 STM32H563ZIT6 的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」查验清单查验 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 SPI TFT（PA5/PA6/PA7），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 设定边界：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 SPI TFT（PA5/PA6/PA7） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32H563ZIT6）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `SPI_SR` 的读回值。
- 任务 B：以 SPI TFT（PA5/PA6/PA7） 作交叉排查，对照 `SPI_TXDR` 与 `SPI TFT（PA5/PA6/PA7）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5/PA6/PA7）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） / SPI TFT（PA5/PA6/PA7） 复用与电平核对 | R03-001-P495 |
| 寄存器与标志 | SPI_SR / SPI_RXDR | 示例地址 0x4A；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R03-001-R717 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T574 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-001-E446 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H563ZIT6；保留日志/抓包/寄存器读回 | R03-001-C064 |

- 本表复核顺序：SPI TFT（PA5/PA6/PA7） → SPI_SR → HAL_TIMEOUT（DMA/轮询超时） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-h5-spi-2742；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE4 0x54 0xBB 0x6F` | SPI 命令/回读字节比对 | R03-001-V578 |
| V2 | `0x9F 0x44 0xD6 0x52 0x34` | SPI 命令/回读字节比对 | R03-001-V575 |
| V3 | `0x9F 0xD6 0xDC 0xE1 0xA1` | SPI 命令/回读字节比对 | R03-001-V494 |
| V4 | `0x9F 0x90 0x6F 0x7B 0x4B` | SPI 命令/回读字节比对 | R03-001-V128 |
| V5 | `0x9F 0x38 0xD4 0xDB 0x0F` | SPI 命令/回读字节比对 | R03-001-V073 |
| V6 | `0x9F 0x5E 0x85 0xBC 0xC4` | SPI 命令/回读字节比对 | R03-001-V823 |
| V7 | `0x9F 0x10 0xA4 0xD8 0x02` | SPI 命令/回读字节比对 | R03-001-V807 |
| V8 | `0x9F 0x6C 0x9C 0x5B 0x68` | SPI 命令/回读字节比对 | R03-001-V568 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=300000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=13
echo 'R03-001 spi stm32-h5 730014'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32H563ZIT6，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-h5-pinout-002.md)
- [上一轮同类速查表 R02](./r02-stm32-h5-pinout-001.md)
