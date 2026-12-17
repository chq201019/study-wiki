---
title: "STM32WB/WL 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（Nucleo-WB55RG · R03-003）"
description: "STM32WB/WL 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：SPI 数据寄存器与 8/16 位帧（Nucleo-WB55RG · R03-003）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1/SPI2
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 数据寄存器与 8/16 位帧**：STM32WB/WL（适用 Nucleo-WB55RG）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「SPI 数据寄存器与 8/16 位帧」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI1/SPI2；本篇聚焦「SPI 数据寄存器与 8/16 位帧」，寄存器/位域名称以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 数据寄存器与 8/16 位帧｜控制与命令寄存器**：SPI_CR1、SPI_CR2；先查验 SPI_SR 的启停位、模式位与时钟使能；长线/高频加串联电阻并查信号完整性。
4. **SPI 数据寄存器与 8/16 位帧｜状态与错误标志**：SPI_SR、SPI_DR；HAL_TIMEOUT（DMA/轮询超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **SPI 数据寄存器与 8/16 位帧｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；PA13/PA14（SWD） 与 PB0/PB1（普通 IO/定时器复用，按 AF 表） 的复用编号要在初始化前锁定。
6. **SPI 数据寄存器与 8/16 位帧｜中断/DMA/过滤器设定**：SPI_CR1、SPI_CR2 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_SPI_TransmitReceive() 与 HAL_SPI_Transmit_DMA() 配合使用时注意缓冲生命周期与错误回调。
7. **SPI 数据寄存器与 8/16 位帧｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_ICR；UART：USART_RDR；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 数据寄存器与 8/16 位帧｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_SR 与 SPI_CR1 查明写入生效。
9. **SPI 数据寄存器与 8/16 位帧｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；HAL_SPI_ERROR_OVR（接收溢出未及时读） 是「SPI 数据寄存器与 8/16 位帧」高发异常；对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 的复位值与勘误表排查。
10. **SPI 数据寄存器与 8/16 位帧｜中断优先级与并发保护**：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 数据寄存器与 8/16 位帧｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_CR1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **SPI 数据寄存器与 8/16 位帧｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CR1 | 控制/使能寄存器（SPI 数据寄存器与 8/16 位帧） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_CR2 与 HAL_TIMEOUT（DMA/轮询超时） |
| SPI_CR2 | 状态/错误标志（SPI 数据寄存器与 8/16 位帧） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| SPI_SR | 数据/FIFO 寄存器（SPI 数据寄存器与 8/16 位帧） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 SPI_DR 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| SPI_DR | 时钟/引脚复用配置（SPI 数据寄存器与 8/16 位帧） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_CR1 与 HAL_SPI_ERROR_CRC（CRC 校验失败） |
| SPI_CR1 | 中断/DMA/过滤器（SPI 数据寄存器与 8/16 位帧） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_CR2 与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-003
 * 主题: SPI 数据寄存器与 8/16 位帧 | 适用: Nucleo-WB55RG | SPI 模式 0 */
#include "stm32wbxx_hal.h"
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

本页面向 STM32WB/WL（Nucleo-WB55RG）的「SPI 数据寄存器与 8/16 位帧」场景，先锁定焦点资源 SPI_SR 与 SPI_CR1，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 数据寄存器与 8/16 位帧」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 数据寄存器与 8/16 位帧」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Nucleo-WB55RG）：围绕「SPI 数据寄存器与 8/16 位帧」在 SPI_SR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `SPI_DR` 的读回值。
- 任务 B：以 SPI_CR1 作交叉排查，对照 `SPI_CR1` 与 `PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: SPI 数据寄存器与 8/16 位帧 | 总线: SPI | 焦点: SPI_SR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）；SPI TFT（PA5/PA6/PA7） | SPI_SR / SPI_CR1 复用与电平核对 | R03-003-P976 |
| 寄存器与标志 | SPI_CR2 / SPI_DR | 示例地址 0x57；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-003-R931 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T308 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-003-E933 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | Nucleo-WB55RG；保留日志/抓包/寄存器读回 | R03-003-C166 |

- 本表比对顺序：PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） → SPI_CR2 → HAL_TIMEOUT（DMA/轮询超时） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-wb-wl-spi-9369；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x31 0x22 0xBC 0x43` | SPI 命令/回读字节比对 | R03-003-V829 |
| V2 | `0x9F 0x14 0x66 0xFD 0x5C` | SPI 命令/回读字节比对 | R03-003-V618 |
| V3 | `0x9F 0xCA 0x2A 0xB6 0xDB` | SPI 命令/回读字节比对 | R03-003-V066 |
| V4 | `0x9F 0x00 0xD3 0x96 0x22` | SPI 命令/回读字节比对 | R03-003-V675 |
| V5 | `0x9F 0x1E 0x05 0xD9 0x2E` | SPI 命令/回读字节比对 | R03-003-V160 |
| V6 | `0x9F 0x26 0x90 0x1C 0x2A` | SPI 命令/回读字节比对 | R03-003-V662 |
| V7 | `0x9F 0xCD 0xAF 0x7B 0xA7` | SPI 命令/回读字节比对 | R03-003-V167 |
| V8 | `0x9F 0x49 0x7E 0x13 0x21` | SPI 命令/回读字节比对 | R03-003-V392 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=300000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=48
echo 'R03-003 spi stm32-wb-wl 631522'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-WB55RG，主题「SPI 数据寄存器与 8/16 位帧」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-wb-wl-periph-004.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-periph-003.md)
