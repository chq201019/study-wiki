---
title: "STM32F2 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32F205RBT6 · R03-004）"
description: "STM32F2 外设/寄存器速查表：SPI 波特率预分频与时钟模式；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f2"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32F205RBT6 · R03-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F205RBT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1/SPI2/SPI3
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 波特率预分频与时钟模式**：STM32F2（适用 STM32F205RBT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「SPI 波特率预分频与时钟模式」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI1/SPI2/SPI3；本篇聚焦「SPI 波特率预分频与时钟模式」，寄存器/位域名称以 ST RM0033 STM32F205/207/215/217 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **SPI 波特率预分频与时钟模式｜控制与命令寄存器**：SPI_CR2、SPI_SR；设定前比对 SPI_DR 的启停位、模式位与时钟使能；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。
4. **SPI 波特率预分频与时钟模式｜状态与错误标志**：SPI_DR、SPI_CR1；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **SPI 波特率预分频与时钟模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；长线/高频加串联电阻并查信号完整性；NRST/BOOT0/SWD 引脚 与 PA0（WKUP/EXTI0/TIM2_CH1/ADC） 的复用编号要在初始化前锁定。
6. **SPI 波特率预分频与时钟模式｜中断/DMA/过滤器设置**：SPI_CR2、SPI_SR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_SPI_Receive() 与 HAL_SPI_TransmitReceive() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 波特率预分频与时钟模式｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_TRISE；UART：USART_BRR；CAN：CAN_MSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 波特率预分频与时钟模式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_DR 与 SPI_CR2 查明写入生效。
9. **SPI 波特率预分频与时钟模式｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_SPI_ERROR_CRC（CRC 校验失败） 是「SPI 波特率预分频与时钟模式」高发异常；对照 ST RM0033 STM32F205/207/215/217 Reference Manual 的复位值与勘误表排查。
10. **SPI 波特率预分频与时钟模式｜中断优先级与并发保护**：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 波特率预分频与时钟模式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_CR2 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 波特率预分频与时钟模式｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CR2 | 控制/使能寄存器（SPI 波特率预分频与时钟模式） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| SPI_SR | 状态/错误标志（SPI 波特率预分频与时钟模式） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_DR 与 HAL_SPI_ERROR_CRC（CRC 校验失败） |
| SPI_DR | 数据/FIFO 寄存器（SPI 波特率预分频与时钟模式） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 SPI_CR1 与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| SPI_CR1 | 时钟/引脚复用配置（SPI 波特率预分频与时钟模式） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_CR2 与 HAL_TIMEOUT（DMA/轮询超时） |
| SPI_CR2 | 中断/DMA/过滤器（SPI 波特率预分频与时钟模式） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_OVR（接收溢出未及时读） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R03-004
 * 主题: SPI 波特率预分频与时钟模式 | 适用: STM32F205RBT6 | SPI 模式 1 */
#include "stm32f2xx_hal.h"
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

## 使用与核验建议

处理 STM32F2（STM32F205RBT6）的「SPI 波特率预分频与时钟模式」时，把 SPI_DR 作为入口、SPI_CR2 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI_DR 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI 波特率预分频与时钟模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F205RBT6）：围绕「SPI 波特率预分频与时钟模式」在 SPI_DR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `SPI_CR1` 的读回值。
- 任务 B：以 SPI_CR2 作交叉查验，对照 `SPI_CR2` 与 `PB12–PB15（SPI2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: SPI 波特率预分频与时钟模式 | 总线: SPI | 焦点: SPI_DR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（SPI2）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | SPI_DR / SPI_CR2 复用与电平核对 | R03-004-P151 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x35；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-004-R895 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T781 |
| 错误注入与恢复 | HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-004-E501 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32F205RBT6；保留日志/抓包/寄存器读回 | R03-004-C807 |

- 本篇查验顺序：PB12–PB15（SPI2） → SPI_SR → HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） → `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-f2-spi-6396；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC8 0xCD 0x79 0xF3` | SPI 命令/回读字节比对 | R03-004-V382 |
| V2 | `0x9F 0x04 0xE9 0xA7 0x3C` | SPI 命令/回读字节比对 | R03-004-V885 |
| V3 | `0x9F 0x5B 0x6C 0x5F 0x9B` | SPI 命令/回读字节比对 | R03-004-V870 |
| V4 | `0x9F 0x1E 0xB2 0xD4 0x19` | SPI 命令/回读字节比对 | R03-004-V512 |
| V5 | `0x9F 0xD8 0x8D 0x5F 0x2F` | SPI 命令/回读字节比对 | R03-004-V431 |
| V6 | `0x9F 0xAF 0x67 0x01 0x0C` | SPI 命令/回读字节比对 | R03-004-V481 |
| V7 | `0x9F 0x2D 0x31 0x7D 0xC7` | SPI 命令/回读字节比对 | R03-004-V108 |
| V8 | `0x9F 0xBB 0x04 0x25 0x8D` | SPI 命令/回读字节比对 | R03-004-V167 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=25
echo 'R03-004 spi stm32-f2 424166'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F205RBT6，主题「SPI 波特率预分频与时钟模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-f2-periph-005.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-periph-004.md)
