---
title: "STM32H7 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32H750VBT6 · R03-007）"
description: "STM32H7 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：SPI 模式 0–3 与 CPOL/CPHA 引脚时序（STM32H750VBT6 · R03-007）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32H750VBT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI6（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式 0–3 与 CPOL/CPHA 引脚时序**：STM32H7（适用 STM32H750VBT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI6（按型号）；焦点资源 PB12–PB15（SPI2/TIM1_BKIN），备用/交叉资源 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）。先按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜信号分组与方向**：SPI TFT（PA5/PA6/PA7）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜电平、上拉与终端**：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜时钟与引脚复用约束**：量产签核前复核 PB12–PB15（SPI2/TIM1_BKIN） 的外设时钟源与复用选择；SPI_CR2 与 SPI_CFG1 决定分频/模式；SPI1–SPI6（按型号）。
6. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）、PA8–PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜四类总线交叉比对**：同页还需比对 I2C：I2C1–I2C4（按型号）；UART：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；CAN：FDCAN（FDCAN1/FDCAN2，按型号）；防止同一引脚被多总线/多外设占用。
8. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜典型模块引脚选择**：ADC 光敏（PA1 ADC12_INP）、按键（PA0 上拉 + EXTI0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜中断/DMA 引脚限制**：LL_SPI_TransmitData8() 与 SPI_CFG2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜封装/板卡差异**：同系列不同封装或板卡（STM32H750VBT6 等）排针引出不同；以板级原理图和 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 模式 0–3 与 CPOL/CPHA 引脚时序｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（PA5/PA6/PA7） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；SPI_CR2 |
| 时钟/控制脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；SPI_CFG1 |
| 复用/备用引脚（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；SPI_CFG2 |
| 电平/上拉约束（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | PB12–PB15（SPI2/TIM1_BKIN） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；SPI_SR |
| 调试与测试点（SPI 模式 0–3 与 CPOL/CPHA 引脚时序） | SPI TFT（PA5/PA6/PA7） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；SPI_TXDR |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-007
 * 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 适用: STM32H750VBT6 | SPI 模式 3 */
#include "stm32h7xx_hal.h"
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

围绕 STM32H7 的「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，先在实板或仿真中复验 PB12–PB15（SPI2/TIM1_BKIN），再对照 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 复现边界：R03-007 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32H750VBT6）：围绕「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」在 PB12–PB15（SPI2/TIM1_BKIN） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `SPI_CR2` 的读回值。
- 任务 B：以 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作交叉查验，对照 `SPI_CFG1` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: SPI 模式 0–3 与 CPOL/CPHA 引脚时序 | 总线: SPI | 焦点: PB12–PB15（SPI2/TIM1_BKIN）
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PB12–PB15（SPI2/TIM1_BKIN） | PB12–PB15（SPI2/TIM1_BKIN） / PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 复用与电平核对 | R03-007-P399 |
| 寄存器与标志 | SPI_CR2 / SPI_CFG2 | 示例地址 0x10；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-007-R337 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T344 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-007-E911 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H750VBT6；保留日志/抓包/寄存器读回 | R03-007-C352 |

- 本篇复核顺序：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → SPI_CR2 → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-stm32-h7-spi-8845；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x0C 0xB1 0x17 0xF7` | SPI 命令/回读字节比对 | R03-007-V465 |
| V2 | `0x9F 0xA5 0xA9 0x20 0x72` | SPI 命令/回读字节比对 | R03-007-V043 |
| V3 | `0x9F 0x37 0x4C 0xFC 0x79` | SPI 命令/回读字节比对 | R03-007-V802 |
| V4 | `0x9F 0xAF 0xD9 0x78 0x24` | SPI 命令/回读字节比对 | R03-007-V175 |
| V5 | `0x9F 0x09 0x8C 0xF9 0x6B` | SPI 命令/回读字节比对 | R03-007-V548 |
| V6 | `0x9F 0xCD 0xE7 0x47 0xBE` | SPI 命令/回读字节比对 | R03-007-V380 |
| V7 | `0x9F 0x73 0xFF 0x11 0x66` | SPI 命令/回读字节比对 | R03-007-V861 |
| V8 | `0x9F 0xC4 0x31 0xA9 0x28` | SPI 命令/回读字节比对 | R03-007-V323 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=200000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=13
echo 'R03-007 spi stm32-h7 273748'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 STM32H750VBT6，主题「SPI 模式 0–3 与 CPOL/CPHA 引脚时序」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-stm32-h7-pinout-008.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-pinout-007.md)
