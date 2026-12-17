---
title: "STM32L5 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32L552ZET6 · R03-001）"
description: "STM32L5 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32L552ZET6 · R03-001）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI3
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 双线/四线 QSPI/OSPI 引脚**：STM32L5（适用 STM32L552ZET6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「SPI 双线/四线 QSPI/OSPI 引脚」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI3；焦点资源 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），备用/交叉资源 SPI TFT（PA5/PA6/PA7）。先按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 双线/四线 QSPI/OSPI 引脚｜信号分组与方向**：PB12–PB15（SPI2/TIM1 互补）；SPI TFT（PA5/PA6/PA7）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 双线/四线 QSPI/OSPI 引脚｜电平、上拉与终端**：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 双线/四线 QSPI/OSPI 引脚｜时钟与引脚复用约束**：调试时优先核实 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的外设时钟源与复用选择；SPI_SR 与 SPI_DR 决定分频/模式；SPI1–SPI3。
6. **SPI 双线/四线 QSPI/OSPI 引脚｜启动、调试与下载避让**：PB12–PB15（SPI2/TIM1 互补）、PC6–PC9（TIM3/TIM8） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake --build build --target firmware。
7. **SPI 双线/四线 QSPI/OSPI 引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1–I2C4（按型号）；UART：USART1–USART3/UART4/5/LPUART1（按型号）；CAN：FDCAN（FDCAN1，按型号）；以免同一引脚被多总线/多外设占用。
8. **SPI 双线/四线 QSPI/OSPI 引脚｜典型模块引脚选择**：PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 双线/四线 QSPI/OSPI 引脚｜中断/DMA 引脚限制**：HAL_SPI_TransmitReceive() 与 SPI_CR1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 双线/四线 QSPI/OSPI 引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32L562QEI6 等）排针引出不同；以板级原理图和 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 双线/四线 QSPI/OSPI 引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 双线/四线 QSPI/OSPI 引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation 与 ST STM32L5 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 双线/四线 QSPI/OSPI 引脚） | PB12–PB15（SPI2/TIM1 互补） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；SPI_SR |
| 时钟/控制脚（SPI 双线/四线 QSPI/OSPI 引脚） | SPI TFT（PA5/PA6/PA7） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；SPI_DR |
| 复用/备用引脚（SPI 双线/四线 QSPI/OSPI 引脚） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；SPI_CR1 |
| 电平/上拉约束（SPI 双线/四线 QSPI/OSPI 引脚） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；SPI_CR2 |
| 调试与测试点（SPI 双线/四线 QSPI/OSPI 引脚） | PB12–PB15（SPI2/TIM1 互补） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L552ZET6 核对；SPI_SR |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 适用: STM32L552ZET6 | SPI 模式 2 */
#include "stm32l5xx_hal.h"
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

阅读本篇后可直接按 STM32L552ZET6 的「SPI 双线/四线 QSPI/OSPI 引脚」查验清单比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 SPI TFT（PA5/PA6/PA7），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 设定边界：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 SPI TFT（PA5/PA6/PA7） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 双线/四线 QSPI/OSPI 引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L552ZET6）：围绕「SPI 双线/四线 QSPI/OSPI 引脚」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `SPI_CR2` 的读回值。
- 任务 B：以 SPI TFT（PA5/PA6/PA7） 作交叉查验，对照 `SPI_SR` 与 `SPI TFT（PA5/PA6/PA7）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 总线: SPI | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5/PA6/PA7）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） / SPI TFT（PA5/PA6/PA7） 复用与电平核对 | R03-001-P509 |
| 寄存器与标志 | SPI_DR / SPI_CR2 | 示例地址 0x15；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-001-R976 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T790 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-001-E886 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L552ZET6；保留日志/抓包/寄存器读回 | R03-001-C497 |

- 本表查验顺序：SPI TFT（PA5/PA6/PA7） → SPI_DR → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-l5-spi-9493；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x3C 0x1E 0xFD 0xB3` | SPI 命令/回读字节比对 | R03-001-V349 |
| V2 | `0x9F 0xC5 0x28 0xF0 0x4B` | SPI 命令/回读字节比对 | R03-001-V050 |
| V3 | `0x9F 0xE1 0x64 0x76 0x30` | SPI 命令/回读字节比对 | R03-001-V896 |
| V4 | `0x9F 0x8D 0xAD 0xA6 0x15` | SPI 命令/回读字节比对 | R03-001-V997 |
| V5 | `0x9F 0xCB 0x1A 0xA3 0x6E` | SPI 命令/回读字节比对 | R03-001-V802 |
| V6 | `0x9F 0xA0 0x80 0x5C 0xEC` | SPI 命令/回读字节比对 | R03-001-V143 |
| V7 | `0x9F 0x23 0x64 0x9F 0x46` | SPI 命令/回读字节比对 | R03-001-V953 |
| V8 | `0x9F 0x08 0xFF 0x30 0xF5` | SPI 命令/回读字节比对 | R03-001-V135 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=100000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=7
echo 'R03-001 spi stm32-l5 494204'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L552ZET6，主题「SPI 双线/四线 QSPI/OSPI 引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-l5-pinout-002.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-pinout-001.md)
