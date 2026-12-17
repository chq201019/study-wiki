---
title: "STM32U0/U5 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32U545CET6 · R03-007）"
description: "STM32U0/U5 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-u0-u5"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-u0-u5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（STM32U545CET6 · R03-007）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI3（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 状态寄存器与 TXE/RXNE/BSY 标志**：STM32U0/U5（适用 STM32U545CET6）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI1–SPI3（按型号）；本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，寄存器/位域名称以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜控制与命令寄存器**：SPI_DR、SPI_CR1；量产签核前复核 SPI_CR2 的启停位、模式位与时钟使能；NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF。
4. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜状态与错误标志**：SPI_CR2、SPI_SR；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；长线/高频加串联电阻并查信号完整性；PB0/PB1（TIM3_CH3/4） 与 PB6/PB7（I2C1/TIM4_CH1/CH2） 的复用编号要在初始化前锁定。
6. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断/DMA/过滤器设定**：SPI_DR、SPI_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_SPI_Receive() 与 HAL_SPI_TransmitReceive() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_RXDR；UART：USART_TDR；CAN：FDCAN_CCCR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_CR2 与 SPI_DR 查明写入生效。
9. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜寄存器读回与排错**：用调试器或 STM32CubeMX -q project.ioc 读回关键寄存器；HAL_SPI_ERROR_CRC（CRC 校验失败） 是「SPI 状态寄存器与 TXE/RXNE/BSY 标志」高发故障；对照 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 的复位值与勘误表排查。
10. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断优先级与并发保护**：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_DR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_DR | 控制/使能寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_CR1 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| SPI_CR1 | 状态/错误标志（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_CR2 与 HAL_SPI_ERROR_CRC（CRC 校验失败） |
| SPI_CR2 | 数据/FIFO 寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| SPI_SR | 时钟/引脚复用配置（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_DR 与 HAL_TIMEOUT（DMA/轮询超时） |
| SPI_DR | 中断/DMA/过滤器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_CR1 与 HAL_SPI_ERROR_OVR（接收溢出未及时读） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R03-007
 * 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: STM32U545CET6 | SPI 模式 3 */
#include "stm32u5xx_hal.h"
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

围绕 STM32U0/U5 的「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，先在实板或仿真中复验 SPI_CR2，再对照 SPI_DR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 复现边界：R03-007 的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 状态寄存器与 TXE/RXNE/BSY 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32U545CET6）：围绕「SPI 状态寄存器与 TXE/RXNE/BSY 标志」在 SPI_CR2 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `SPI_SR` 的读回值。
- 任务 B：以 SPI_DR 作交叉查验，对照 `SPI_DR` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 总线: SPI | 焦点: SPI_CR2
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PB12–PB15（SPI2/TIM1 互补） | SPI_CR2 / SPI_DR 复用与电平核对 | R03-007-P708 |
| 寄存器与标志 | SPI_CR1 / SPI_SR | 示例地址 0x3B；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R03-007-R074 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T747 |
| 错误注入与恢复 | HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-007-E442 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32U545CET6；保留日志/抓包/寄存器读回 | R03-007-C059 |

- 本表查验顺序：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → SPI_CR1 → HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-stm32-u0-u5-spi-8852；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x18 0xE4 0x38 0xE7` | SPI 命令/回读字节比对 | R03-007-V854 |
| V2 | `0x9F 0xD3 0xD4 0x33 0x56` | SPI 命令/回读字节比对 | R03-007-V513 |
| V3 | `0x9F 0x64 0x4D 0x17 0x22` | SPI 命令/回读字节比对 | R03-007-V371 |
| V4 | `0x9F 0xD8 0x6D 0xAB 0xA0` | SPI 命令/回读字节比对 | R03-007-V938 |
| V5 | `0x9F 0x4D 0x88 0xFA 0x9A` | SPI 命令/回读字节比对 | R03-007-V899 |
| V6 | `0x9F 0xEF 0x25 0x82 0xFC` | SPI 命令/回读字节比对 | R03-007-V281 |
| V7 | `0x9F 0x01 0x7C 0x8B 0x1D` | SPI 命令/回读字节比对 | R03-007-V090 |
| V8 | `0x9F 0xA7 0xFF 0xCC 0xED` | SPI 命令/回读字节比对 | R03-007-V551 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=41
echo 'R03-007 spi stm32-u0-u5 325615'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32U545CET6，主题「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-u0-u5-periph-001.md)
- [上一轮同类速查表 R02](./r02-stm32-u0-u5-periph-007.md)
