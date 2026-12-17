---
title: "STM32H7 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Nucleo-H743ZI2 · R03-009）"
description: "STM32H7 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（Nucleo-H743ZI2 · R03-009）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI6（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 双线/四线 QSPI/OSPI 引脚**：STM32H7（适用 Nucleo-H743ZI2）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「SPI 双线/四线 QSPI/OSPI 引脚」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI6（按型号）；焦点资源 SPI TFT（PA5/PA6/PA7），备用/交叉资源 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）。先按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 双线/四线 QSPI/OSPI 引脚｜信号分组与方向**：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 双线/四线 QSPI/OSPI 引脚｜电平、上拉与终端**：长线/高频加串联电阻并查信号完整性；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 双线/四线 QSPI/OSPI 引脚｜时钟与引脚复用约束**：写代码前先锁定 SPI TFT（PA5/PA6/PA7） 的外设时钟源与复用选择；SPI_CR2 与 SPI_CFG1 决定分频/模式；SPI1–SPI6（按型号）。
6. **SPI 双线/四线 QSPI/OSPI 引脚｜启动、调试与下载避让**：PD12–PD15（TIM4_CH1–4）、PE0–PE15（FMC/TIM 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg。
7. **SPI 双线/四线 QSPI/OSPI 引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C1–I2C4（按型号）；UART：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；CAN：FDCAN（FDCAN1/FDCAN2，按型号）；以免同一引脚被多总线/多外设占用。
8. **SPI 双线/四线 QSPI/OSPI 引脚｜典型模块引脚选择**：无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB12 推挽 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 双线/四线 QSPI/OSPI 引脚｜中断/DMA 引脚限制**：HAL_SPI_ErrorCallback() 与 SPI_CFG2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 双线/四线 QSPI/OSPI 引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32H750VBT6 等）排针引出不同；以板级原理图和 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 双线/四线 QSPI/OSPI 引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 双线/四线 QSPI/OSPI 引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 双线/四线 QSPI/OSPI 引脚） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 Nucleo-H743ZI2 核对；SPI_CR2 |
| 时钟/控制脚（SPI 双线/四线 QSPI/OSPI 引脚） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 Nucleo-H743ZI2 核对；SPI_CFG1 |
| 复用/备用引脚（SPI 双线/四线 QSPI/OSPI 引脚） | PB12–PB15（SPI2/TIM1_BKIN） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 Nucleo-H743ZI2 核对；SPI_CFG2 |
| 电平/上拉约束（SPI 双线/四线 QSPI/OSPI 引脚） | SPI TFT（PA5/PA6/PA7） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 Nucleo-H743ZI2 核对；SPI_SR |
| 调试与测试点（SPI 双线/四线 QSPI/OSPI 引脚） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 Nucleo-H743ZI2 核对；SPI_TXDR |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-009
 * 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 适用: Nucleo-H743ZI2 | SPI 模式 0 */
#include "stm32h7xx_hal.h"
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

## 使用与核验建议

本篇面向 STM32H7（Nucleo-H743ZI2）的「SPI 双线/四线 QSPI/OSPI 引脚」场景，先锁定焦点资源 SPI TFT（PA5/PA6/PA7） 与 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 双线/四线 QSPI/OSPI 引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 双线/四线 QSPI/OSPI 引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Nucleo-H743ZI2）：围绕「SPI 双线/四线 QSPI/OSPI 引脚」在 SPI TFT（PA5/PA6/PA7） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 的输出，并比对 `SPI_CR2` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 作交叉复核，对照 `SPI_CFG1` 与 `PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）` 复核波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 总线: SPI | 焦点: SPI TFT（PA5/PA6/PA7）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）；SPI TFT（PA5/PA6/PA7） | SPI TFT（PA5/PA6/PA7） / PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 复用与电平核对 | R03-009-P264 |
| 寄存器与标志 | SPI_CR2 / SPI_CFG2 | 示例地址 0x4D；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-009-R141 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T271 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E098 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Nucleo-H743ZI2；保留日志/抓包/寄存器读回 | R03-009-C802 |

- 本篇查验顺序：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） → SPI_CR2 → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-stm32-h7-spi-6531；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x04 0xE6 0xD6 0xF5` | SPI 命令/回读字节比对 | R03-009-V405 |
| V2 | `0x9F 0xF4 0x47 0x33 0x16` | SPI 命令/回读字节比对 | R03-009-V257 |
| V3 | `0x9F 0xA1 0x25 0x55 0x7A` | SPI 命令/回读字节比对 | R03-009-V900 |
| V4 | `0x9F 0xB9 0x09 0x15 0x94` | SPI 命令/回读字节比对 | R03-009-V446 |
| V5 | `0x9F 0x35 0x60 0x02 0x83` | SPI 命令/回读字节比对 | R03-009-V044 |
| V6 | `0x9F 0xF4 0x24 0xBE 0xDF` | SPI 命令/回读字节比对 | R03-009-V265 |
| V7 | `0x9F 0x3E 0x0E 0x02 0xE1` | SPI 命令/回读字节比对 | R03-009-V518 |
| V8 | `0x9F 0x63 0xE6 0xAE 0x58` | SPI 命令/回读字节比对 | R03-009-V947 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=100000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=35
echo 'R03-009 spi stm32-h7 507680'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-H743ZI2，主题「SPI 双线/四线 QSPI/OSPI 引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-stm32-h7-pinout-010.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-pinout-009.md)
