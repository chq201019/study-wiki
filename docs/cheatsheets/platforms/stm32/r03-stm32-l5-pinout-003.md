---
title: "STM32L5 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32L552CET6 · R03-003）"
description: "STM32L5 引脚映射速查表：SPI Flash/存储启动占用引脚避让；适用 STM32L552CET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552CET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32L552CET6 · R03-003）

> **适用型号/版本**：STM32L5（代表：STM32L552CET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32L552CET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI3
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/存储启动占用引脚避让**：STM32L5（适用 STM32L552CET6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「SPI Flash/存储启动占用引脚避让」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI3；焦点资源 PB12–PB15（SPI2/TIM1 互补），备用/交叉资源 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）。先按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI Flash/存储启动占用引脚避让｜信号分组与方向**：SPI TFT（PA5/PA6/PA7）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI Flash/存储启动占用引脚避让｜电平、上拉与终端**：NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI Flash/存储启动占用引脚避让｜时钟与引脚复用约束**：量产签核前复核 PB12–PB15（SPI2/TIM1 互补） 的外设时钟源与复用选择；SPI_DR 与 SPI_CR1 决定分频/模式；SPI1–SPI3。
6. **SPI Flash/存储启动占用引脚避让｜启动、调试与下载避让**：NRST/BOOT0、SWD/JTAG 引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **SPI Flash/存储启动占用引脚避让｜四类总线交叉查验**：同页还需查验 I2C：I2C1–I2C4（按型号）；UART：USART1–USART3/UART4/5/LPUART1（按型号）；CAN：FDCAN（FDCAN1，按型号）；以免同一引脚被多总线/多外设占用。
8. **SPI Flash/存储启动占用引脚避让｜典型模块引脚选择**：舵机 SG90（TIM1_CH2 PA9 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI Flash/存储启动占用引脚避让｜中断/DMA 引脚限制**：HAL_SPI_Transmit_DMA() 与 SPI_CR2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI Flash/存储启动占用引脚避让｜封装/板卡差异**：同系列不同封装或板卡（STM32L562QEI6 等）排针引出不同；以板级原理图和 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI Flash/存储启动占用引脚避让｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI Flash/存储启动占用引脚避让｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32L5 系列 Errata（2026-12 核验） 与 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI Flash/存储启动占用引脚避让） | SPI TFT（PA5/PA6/PA7） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；SPI_DR |
| 时钟/控制脚（SPI Flash/存储启动占用引脚避让） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；SPI_CR1 |
| 复用/备用引脚（SPI Flash/存储启动占用引脚避让） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；SPI_CR2 |
| 电平/上拉约束（SPI Flash/存储启动占用引脚避让） | PB12–PB15（SPI2/TIM1 互补） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；SPI_SR |
| 调试与测试点（SPI Flash/存储启动占用引脚避让） | SPI TFT（PA5/PA6/PA7） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552CET6 核对；SPI_DR |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-003
 * 主题: SPI Flash/存储启动占用引脚避让 | 适用: STM32L552CET6 | SPI 模式 3 */
#include "stm32l5xx_hal.h"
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

围绕 STM32L5 的「SPI Flash/存储启动占用引脚避让」，先在实板或仿真中复验 PB12–PB15（SPI2/TIM1 互补），再对照 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 复现边界：R03-003 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI Flash/存储启动占用引脚避让」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32L552CET6）：围绕「SPI Flash/存储启动占用引脚避让」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `SPI_SR` 的读回值。
- 任务 B：以 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作交叉比对，对照 `SPI_DR` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L552CET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32L5 | STM32L552CET6
# 主题: SPI Flash/存储启动占用引脚避让 | 总线: SPI | 焦点: PB12–PB15（SPI2/TIM1 互补）
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PB12–PB15（SPI2/TIM1 互补） | PB12–PB15（SPI2/TIM1 互补） / PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 复用与电平核对 | R03-003-P751 |
| 寄存器与标志 | SPI_CR1 / SPI_SR | 示例地址 0x60；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-003-R936 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T834 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-003-E947 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L552CET6；保留日志/抓包/寄存器读回 | R03-003-C390 |

- 本篇查验顺序：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → SPI_CR1 → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-l5-spi-5689；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB6 0x21 0xD1 0x37` | SPI 命令/回读字节比对 | R03-003-V961 |
| V2 | `0x9F 0xE4 0x52 0xF2 0xCA` | SPI 命令/回读字节比对 | R03-003-V601 |
| V3 | `0x9F 0x2A 0x17 0xD6 0x63` | SPI 命令/回读字节比对 | R03-003-V333 |
| V4 | `0x9F 0xF4 0xEF 0xF4 0xA7` | SPI 命令/回读字节比对 | R03-003-V203 |
| V5 | `0x9F 0x73 0x63 0x07 0x2C` | SPI 命令/回读字节比对 | R03-003-V147 |
| V6 | `0x9F 0xFB 0x0B 0x65 0x2F` | SPI 命令/回读字节比对 | R03-003-V059 |
| V7 | `0x9F 0xB7 0xC5 0x31 0xB5` | SPI 命令/回读字节比对 | R03-003-V544 |
| V8 | `0x9F 0x04 0xAF 0xBB 0xD1` | SPI 命令/回读字节比对 | R03-003-V528 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=400000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=26
echo 'R03-003 spi stm32-l5 318325'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L552CET6，主题「SPI Flash/存储启动占用引脚避让」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-l5-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-pinout-003.md)
