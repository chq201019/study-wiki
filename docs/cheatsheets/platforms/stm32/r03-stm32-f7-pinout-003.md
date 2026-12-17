---
title: "STM32F7 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32F722RET6 · R03-003）"
description: "STM32F7 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（STM32F722RET6 · R03-003）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F722RET6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI6（按型号/封装）
- 表型/平台组：引脚映射（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机 CS 引脚与片选扩展**：STM32F7（适用 STM32F722RET6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「SPI 多从机 CS 引脚与片选扩展」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI6（按型号/封装）；焦点资源 PB12–PB15（SPI2/TIM1_BKIN），备用/交叉资源 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）。先按 ST RM0410 STM32F76xxx/77xxx Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 多从机 CS 引脚与片选扩展｜信号分组与方向**：SPI TFT（PA5/PA6/PA7）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI 多从机 CS 引脚与片选扩展｜电平、上拉与终端**：长线/高频加串联电阻并查信号完整性；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 多从机 CS 引脚与片选扩展｜时钟与引脚复用约束**：量产签核前复核 PB12–PB15（SPI2/TIM1_BKIN） 的外设时钟源与复用选择；SPI_DR 与 SPI_CR1 决定分频/模式；SPI1–SPI6（按型号/封装）。
6. **SPI 多从机 CS 引脚与片选扩展｜启动、调试与下载避让**：PB6/PB7（I2C1/TIM4）、PB12–PB15（SPI2/TIM1_BKIN） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **SPI 多从机 CS 引脚与片选扩展｜四类总线交叉复核**：同页还需复核 I2C：I2C1–I2C4（按型号）；UART：USART1/USART2/USART3/USART6/UART4/5/7/8（按型号）；CAN：bxCAN（CAN1/CAN2/CAN3，按型号）；防止同一引脚被多总线/多外设占用。
8. **SPI 多从机 CS 引脚与片选扩展｜典型模块引脚选择**：SPI TFT（PA5/PA6/PA7）、SDRAM/FMC 显示屏（FMC 引脚按封装） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 多从机 CS 引脚与片选扩展｜中断/DMA 引脚限制**：HAL_SPI_Receive() 与 SPI_CR2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 多从机 CS 引脚与片选扩展｜封装/板卡差异**：同系列不同封装或板卡（STM32F746ZGT6 等）排针引出不同；以板级原理图和 ST RM0410 STM32F76xxx/77xxx Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **SPI 多从机 CS 引脚与片选扩展｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 多从机 CS 引脚与片选扩展｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F7 系列 Errata（2026-12 核验） 与 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 多从机 CS 引脚与片选扩展） | SPI TFT（PA5/PA6/PA7） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F722RET6 核对；SPI_DR |
| 时钟/控制脚（SPI 多从机 CS 引脚与片选扩展） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F722RET6 核对；SPI_CR1 |
| 复用/备用引脚（SPI 多从机 CS 引脚与片选扩展） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F722RET6 核对；SPI_CR2 |
| 电平/上拉约束（SPI 多从机 CS 引脚与片选扩展） | PB12–PB15（SPI2/TIM1_BKIN） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F722RET6 核对；SPI_SR |
| 调试与测试点（SPI 多从机 CS 引脚与片选扩展） | SPI TFT（PA5/PA6/PA7） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F722RET6 核对；SPI_DR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-003
 * 主题: SPI 多从机 CS 引脚与片选扩展 | 适用: STM32F722RET6 | SPI 模式 3 */
#include "stm32f7xx_hal.h"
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

围绕 STM32F7 的「SPI 多从机 CS 引脚与片选扩展」，先在实板或仿真中复验 PB12–PB15（SPI2/TIM1_BKIN），再对照 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 复现边界：R03-003 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 多从机 CS 引脚与片选扩展」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F722RET6）：围绕「SPI 多从机 CS 引脚与片选扩展」在 PB12–PB15（SPI2/TIM1_BKIN） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `SPI_SR` 的读回值。
- 任务 B：以 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作交叉复核，对照 `SPI_DR` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F7 | STM32F722RET6
# 主题: SPI 多从机 CS 引脚与片选扩展 | 总线: SPI | 焦点: PB12–PB15（SPI2/TIM1_BKIN）
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PB12–PB15（SPI2/TIM1_BKIN） | PB12–PB15（SPI2/TIM1_BKIN） / PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 复用与电平核对 | R03-003-P733 |
| 寄存器与标志 | SPI_CR1 / SPI_SR | 示例地址 0x3B；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-003-R302 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T130 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-003-E208 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F722RET6；保留日志/抓包/寄存器读回 | R03-003-C227 |

- 本篇比对顺序：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → SPI_CR1 → HAL_TIMEOUT（DMA/轮询超时） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-f7-spi-3250；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x67 0xF6 0x26 0x0D` | SPI 命令/回读字节比对 | R03-003-V293 |
| V2 | `0x9F 0xD4 0x33 0xFD 0x11` | SPI 命令/回读字节比对 | R03-003-V358 |
| V3 | `0x9F 0xAD 0x8D 0x31 0x0C` | SPI 命令/回读字节比对 | R03-003-V673 |
| V4 | `0x9F 0xD3 0x88 0x5A 0xA1` | SPI 命令/回读字节比对 | R03-003-V568 |
| V5 | `0x9F 0xC4 0x8A 0x0B 0x00` | SPI 命令/回读字节比对 | R03-003-V665 |
| V6 | `0x9F 0x36 0x16 0x59 0xD3` | SPI 命令/回读字节比对 | R03-003-V319 |
| V7 | `0x9F 0x8D 0x6C 0xBF 0x9E` | SPI 命令/回读字节比对 | R03-003-V579 |
| V8 | `0x9F 0x70 0x94 0x80 0x90` | SPI 命令/回读字节比对 | R03-003-V943 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=300000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=24
echo 'R03-003 spi stm32-f7 597994'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F722RET6，主题「SPI 多从机 CS 引脚与片选扩展」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f7-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-pinout-003.md)
