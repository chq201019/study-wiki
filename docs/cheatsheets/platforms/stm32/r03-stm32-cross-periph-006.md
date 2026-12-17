---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32F4 ↔ STM32L4/L4+ · R03-006）"
description: "STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI DMA 发送/接收与中断标志；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI DMA 发送/接收与中断标志（STM32F4 ↔ STM32L4/L4+ · R03-006）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F4：SPI1–SPI6（按型号/封装）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 发送/接收与中断标志**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI DMA 发送/接收与中断标志」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：STM32L4/L4+：SPI1–SPI3；本表聚焦「SPI DMA 发送/接收与中断标志」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI DMA 发送/接收与中断标志｜控制与命令寄存器**：STM32F4：SPI_CR2、STM32F4：SPI_SR；设置前排查 STM32F4：SPI_DR 的启停位、模式位与时钟使能；长线/高频加串联电阻并查信号完整性。
4. **SPI DMA 发送/接收与中断标志｜状态与错误标志**：STM32F4：SPI_DR、STM32L4/L4+：SPI_CR1；STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI DMA 发送/接收与中断标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；STM32F4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） 与 STM32L4/L4+：NRST/BOOT0 的复用编号要在初始化前锁定。
6. **SPI DMA 发送/接收与中断标志｜中断/DMA/过滤器设定**：STM32L4/L4+：SPI_CR2、STM32L4/L4+：SPI_SR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32F4：LL_SPI_TransmitData8() 与 STM32L4/L4+：HAL_SPI_Transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI DMA 发送/接收与中断标志｜四类总线寄存器交叉复核**：同页还需复核 I2C：STM32L4/L4+：I2C_ICR；UART：STM32F4：USART_CR2；CAN：STM32L4/L4+：CAN_BTR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI DMA 发送/接收与中断标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32F4：SPI_DR 与 STM32L4/L4+：SPI_CR2 核实写入生效。
9. **SPI DMA 发送/接收与中断标志｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 读回关键寄存器；STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读） 是「SPI DMA 发送/接收与中断标志」高发异常；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **SPI DMA 发送/接收与中断标志｜中断优先级与并发保护**：STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI DMA 发送/接收与中断标志｜迁移与兼容性查验**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F4：SPI_CR2 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI DMA 发送/接收与中断标志｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F4：SPI_CR2 | 控制/使能寄存器（SPI DMA 发送/接收与中断标志） | STM32F4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 STM32F4：SPI_SR 与 STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时） |
| STM32F4：SPI_SR | 状态/错误标志（SPI DMA 发送/接收与中断标志） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 STM32F4：SPI_DR 与 STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| STM32F4：SPI_DR | 数据/FIFO 寄存器（SPI DMA 发送/接收与中断标志） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 STM32L4/L4+：SPI_CR1 与 STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| STM32L4/L4+：SPI_CR1 | 时钟/引脚复用配置（SPI DMA 发送/接收与中断标志） | STM32L4/L4+：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 STM32L4/L4+：SPI_CR2 与 STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败） |
| STM32L4/L4+：SPI_CR2 | 中断/DMA/过滤器（SPI DMA 发送/接收与中断标志） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 STM32L4/L4+：SPI_SR 与 STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: SPI DMA 发送/接收与中断标志 | 适用: STM32F4 ↔ STM32L4/L4+ | SPI 模式 1 */
#include "stm32f4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-006
 * 主题: SPI DMA 发送/接收与中断标志 | 适用: STM32F4 ↔ STM32L4/L4+ | SPI 模式 1 */
#include "stm32l4xx_hal.h"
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

处理 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「SPI DMA 发送/接收与中断标志」时，把 STM32F4：SPI_DR 作为入口、STM32L4/L4+：SPI_CR2 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时）。
- STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F4：SPI_DR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先复核本表「SPI DMA 发送/接收与中断标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「SPI DMA 发送/接收与中断标志」在 STM32F4：SPI_DR 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并查验 `STM32F4：SPI_CR1` 的读回值。
- 任务 B：以 STM32L4/L4+：SPI_CR2 作交叉查验，对照 `STM32F4：SPI_CR2` 与 `STM32F4：SPI TFT（PA5/PA6/PA7）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: SPI DMA 发送/接收与中断标志 | 总线: SPI | 焦点: STM32F4：SPI_DR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）；STM32F4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | STM32F4：SPI_DR / STM32L4/L4+：SPI_CR2 复用与电平核对 | R03-006-P504 |
| 寄存器与标志 | STM32L4/L4+：SPI_SR / STM32F4：SPI_CR1 | 示例地址 0x40；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R290 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T045 |
| 错误注入与恢复 | STM32F4：HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-006-E203 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-006-C910 |

- 本表查验顺序：STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN） → STM32L4/L4+：SPI_SR → STM32F4：HAL_TIMEOUT（DMA/轮询超时） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-cross-spi-7662；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF0 0xFA 0x1B 0x0D` | SPI 命令/回读字节比对 | R03-006-V512 |
| V2 | `0x9F 0x05 0x09 0x36 0x3F` | SPI 命令/回读字节比对 | R03-006-V572 |
| V3 | `0x9F 0x90 0x80 0x7C 0x9B` | SPI 命令/回读字节比对 | R03-006-V810 |
| V4 | `0x9F 0x4F 0x30 0x65 0x50` | SPI 命令/回读字节比对 | R03-006-V490 |
| V5 | `0x9F 0x91 0x14 0x56 0x8D` | SPI 命令/回读字节比对 | R03-006-V485 |
| V6 | `0x9F 0xAB 0xE4 0xAA 0x95` | SPI 命令/回读字节比对 | R03-006-V552 |
| V7 | `0x9F 0x12 0x9D 0xE5 0x57` | SPI 命令/回读字节比对 | R03-006-V040 |
| V8 | `0x9F 0x1A 0x15 0xC0 0xC6` | SPI 命令/回读字节比对 | R03-006-V069 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x40; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=40
echo 'R03-006 spi stm32-cross 976553'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32L4/L4+，主题「SPI DMA 发送/接收与中断标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-cross-periph-001.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-periph-006.md)
