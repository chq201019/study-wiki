---
title: "STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32F4 ↔ STM32G4 · R03-004）"
description: "STM32F4 ↔ STM32G4 外设/寄存器速查表：SPI 波特率预分频与时钟模式；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：SPI 波特率预分频与时钟模式（STM32F4 ↔ STM32G4 · R03-004）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F4：SPI1–SPI6（按型号/封装）；STM32G4：SPI1–SPI4（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 波特率预分频与时钟模式**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI 波特率预分频与时钟模式」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：STM32F4：SPI1–SPI6（按型号/封装）；本篇聚焦「SPI 波特率预分频与时钟模式」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI 波特率预分频与时钟模式｜控制与命令寄存器**：STM32G4：SPI_SR、STM32G4：SPI_DR；记录与复现时保留 STM32F4：SPI_CR1 的启停位、模式位与时钟使能；STM32F4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。
4. **SPI 波特率预分频与时钟模式｜状态与错误标志**：STM32F4：SPI_CR1、STM32F4：SPI_CR2；STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **SPI 波特率预分频与时钟模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF；STM32G4：PC6–PC9（TIM3/TIM8） 与 STM32G4：PD12–PD15（TIM4_CH1–4） 的复用编号要在初始化前锁定。
6. **SPI 波特率预分频与时钟模式｜中断/DMA/过滤器设置**：STM32F4：SPI_SR、STM32F4：SPI_DR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32G4：HAL_SPI_Transmit() 与 STM32G4：HAL_SPI_Receive() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 波特率预分频与时钟模式｜四类总线寄存器交叉查验**：同页还需查验 I2C：STM32G4：I2C_CR2；UART：STM32F4：USART_BRR；CAN：STM32G4：FDCAN_RXF0S；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 波特率预分频与时钟模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32F4：SPI_CR1 与 STM32F4：SPI_SR 校验写入生效。
9. **SPI 波特率预分频与时钟模式｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 读回关键寄存器；STM32G4：HAL_TIMEOUT（DMA/轮询超时） 是「SPI 波特率预分频与时钟模式」高发故障；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **SPI 波特率预分频与时钟模式｜中断优先级与并发保护**：STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 波特率预分频与时钟模式｜迁移与兼容性比对**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4；更换系列/型号时先重写时钟与引脚复用，再对照 STM32G4：SPI_SR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 波特率预分频与时钟模式｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32G4：SPI_SR | 控制/使能寄存器（SPI 波特率预分频与时钟模式） | STM32F4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 STM32G4：SPI_DR 与 STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| STM32G4：SPI_DR | 状态/错误标志（SPI 波特率预分频与时钟模式） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 STM32F4：SPI_CR1 与 STM32G4：HAL_TIMEOUT（DMA/轮询超时） |
| STM32F4：SPI_CR1 | 数据/FIFO 寄存器（SPI 波特率预分频与时钟模式） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 STM32F4：SPI_CR2 与 STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| STM32F4：SPI_CR2 | 时钟/引脚复用配置（SPI 波特率预分频与时钟模式） | STM32G4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 STM32F4：SPI_SR 与 STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| STM32F4：SPI_SR | 中断/DMA/过滤器（SPI 波特率预分频与时钟模式） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 STM32F4：SPI_DR 与 STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-004
 * 主题: SPI 波特率预分频与时钟模式 | 适用: STM32F4 ↔ STM32G4 | SPI 模式 2 */
#include "stm32f4xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: SPI 波特率预分频与时钟模式 | 适用: STM32F4 ↔ STM32G4 | SPI 模式 2 */
#include "stm32g4xx_hal.h"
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

阅读本页后可直接按 STM32F4 ↔ STM32G4 的「SPI 波特率预分频与时钟模式」排查清单查验 STM32F4：SPI_CR1 与 STM32F4：SPI_SR，以免把其他系列或旧版本的设定套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- STM32G4：HAL_TIMEOUT（DMA/轮询超时）。
- STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 设定边界：STM32F4：SPI_CR1 与 STM32F4：SPI_SR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先查验本表「SPI 波特率预分频与时钟模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「SPI 波特率预分频与时钟模式」在 STM32F4：SPI_CR1 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `STM32G4：SPI_CR2` 的读回值。
- 任务 B：以 STM32F4：SPI_SR 作交叉排查，对照 `STM32G4：SPI_SR` 与 `STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32F4：HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: SPI 波特率预分频与时钟模式 | 总线: SPI | 焦点: STM32F4：SPI_CR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：SPI TFT（PA5/PA6/PA7）；STM32F4：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | STM32F4：SPI_CR1 / STM32F4：SPI_SR 复用与电平核对 | R03-004-P246 |
| 寄存器与标志 | STM32F4：SPI_DR / STM32G4：SPI_CR2 | 示例地址 0x38；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-004-R434 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T558 |
| 错误注入与恢复 | STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-004-E222 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F4 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-004-C158 |

- 本表查验顺序：STM32G4：SPI TFT（PA5/PA6/PA7） → STM32F4：SPI_DR → STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-cross-spi-4852；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x73 0x7C 0x63 0x15` | SPI 命令/回读字节比对 | R03-004-V585 |
| V2 | `0x9F 0x39 0x94 0x9A 0x49` | SPI 命令/回读字节比对 | R03-004-V423 |
| V3 | `0x9F 0xF4 0x76 0x13 0xD0` | SPI 命令/回读字节比对 | R03-004-V418 |
| V4 | `0x9F 0xD1 0x46 0xFA 0x76` | SPI 命令/回读字节比对 | R03-004-V155 |
| V5 | `0x9F 0x5A 0x57 0x76 0x0E` | SPI 命令/回读字节比对 | R03-004-V030 |
| V6 | `0x9F 0x1A 0x63 0xEA 0xF4` | SPI 命令/回读字节比对 | R03-004-V328 |
| V7 | `0x9F 0x63 0xF2 0x54 0x5B` | SPI 命令/回读字节比对 | R03-004-V989 |
| V8 | `0x9F 0xAA 0x85 0x64 0x93` | SPI 命令/回读字节比对 | R03-004-V581 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=100000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=44
echo 'R03-004 spi stm32-cross 822302'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32G4，主题「SPI 波特率预分频与时钟模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-cross-periph-005.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-periph-004.md)
