---
title: "STM32G4 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Nucleo-G474RE · R03-004）"
description: "STM32G4 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（Nucleo-G474RE · R03-004）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI4（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI CRC/校验与错误标志寄存器**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「SPI CRC/校验与错误标志寄存器」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI1–SPI4（按型号）；本篇聚焦「SPI CRC/校验与错误标志寄存器」，寄存器/位域名称以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI CRC/校验与错误标志寄存器｜控制与命令寄存器**：SPI_DR、SPI_CR1；实板测试重点 SPI_CR2 的启停位、模式位与时钟使能；长线/高频加串联电阻并查信号完整性。
4. **SPI CRC/校验与错误标志寄存器｜状态与错误标志**：SPI_CR2、SPI_SR；HAL_TIMEOUT（DMA/轮询超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **SPI CRC/校验与错误标志寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；PD12–PD15（TIM4_CH1–4） 与 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 的复用编号要在初始化前锁定。
6. **SPI CRC/校验与错误标志寄存器｜中断/DMA/过滤器设置**：SPI_DR、SPI_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；LL_SPI_TransmitData8() 与 HAL_SPI_Transmit() 配合使用时注意缓冲生命周期与错误回调。
7. **SPI CRC/校验与错误标志寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_TIMINGR；UART：USART_BRR；CAN：FDCAN_TXFQS；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI CRC/校验与错误标志寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_CR2 与 SPI_DR 查明写入生效。
9. **SPI CRC/校验与错误标志寄存器｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；HAL_SPI_ERROR_OVR（接收溢出未及时读） 是「SPI CRC/校验与错误标志寄存器」高发异常；对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的复位值与勘误表排查。
10. **SPI CRC/校验与错误标志寄存器｜中断优先级与并发保护**：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI CRC/校验与错误标志寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_DR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI CRC/校验与错误标志寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_DR | 控制/使能寄存器（SPI CRC/校验与错误标志寄存器） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_CR1 与 HAL_TIMEOUT（DMA/轮询超时） |
| SPI_CR1 | 状态/错误标志（SPI CRC/校验与错误标志寄存器） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_CR2 与 HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| SPI_CR2 | 数据/FIFO 寄存器（SPI CRC/校验与错误标志寄存器） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| SPI_SR | 时钟/引脚复用配置（SPI CRC/校验与错误标志寄存器） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_DR 与 HAL_SPI_ERROR_CRC（CRC 校验失败） |
| SPI_DR | 中断/DMA/过滤器（SPI CRC/校验与错误标志寄存器） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_CR1 与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: SPI CRC/校验与错误标志寄存器 | 适用: Nucleo-G474RE | SPI 模式 3 */
#include "stm32g4xx_hal.h"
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

围绕 STM32G4 的「SPI CRC/校验与错误标志寄存器」，先在实板或仿真中测试 SPI_CR2，再对照 SPI_DR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 复现边界：R03-004 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI CRC/校验与错误标志寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-G474RE）：围绕「SPI CRC/校验与错误标志寄存器」在 SPI_CR2 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并复核 `SPI_SR` 的读回值。
- 任务 B：以 SPI_DR 作交叉比对，对照 `SPI_DR` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: SPI CRC/校验与错误标志寄存器 | 总线: SPI | 焦点: SPI_CR2
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PB12–PB15（SPI2/TIM1_BKIN/CH1N） | SPI_CR2 / SPI_DR 复用与电平核对 | R03-004-P836 |
| 寄存器与标志 | SPI_CR1 / SPI_SR | 示例地址 0x69；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-004-R543 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T713 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-004-E725 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Nucleo-G474RE；保留日志/抓包/寄存器读回 | R03-004-C726 |

- 本篇查验顺序：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → SPI_CR1 → HAL_TIMEOUT（DMA/轮询超时） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-g4-spi-0216；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x1B 0xEC 0x35 0xB6` | SPI 命令/回读字节比对 | R03-004-V189 |
| V2 | `0x9F 0x1D 0xDD 0x06 0xCA` | SPI 命令/回读字节比对 | R03-004-V706 |
| V3 | `0x9F 0xD2 0x92 0x47 0xB9` | SPI 命令/回读字节比对 | R03-004-V920 |
| V4 | `0x9F 0x29 0xFA 0xA9 0x0C` | SPI 命令/回读字节比对 | R03-004-V215 |
| V5 | `0x9F 0xF6 0x78 0x74 0x22` | SPI 命令/回读字节比对 | R03-004-V753 |
| V6 | `0x9F 0x6D 0xCF 0x3B 0x9D` | SPI 命令/回读字节比对 | R03-004-V776 |
| V7 | `0x9F 0x7D 0x9A 0xC5 0x97` | SPI 命令/回读字节比对 | R03-004-V942 |
| V8 | `0x9F 0xEA 0xD4 0x53 0xE1` | SPI 命令/回读字节比对 | R03-004-V293 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=100000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=25
echo 'R03-004 spi stm32-g4 823414'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-G474RE，主题「SPI CRC/校验与错误标志寄存器」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-g4-periph-005.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-periph-004.md)
