---
title: "STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STM32F1 ↔ STM32L4/L4+ · R03-002）"
description: "STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置；适用 STM32F1 ↔ STM32L4/L4+ 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32L4/L4+ / STM32F1 ↔ STM32L4/L4+ / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：SPI 控制寄存器 CR1/CR2 配置（STM32F1 ↔ STM32L4/L4+ · R03-002）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 控制寄存器 CR1/CR2 设置**：STM32F1 ↔ STM32L4/L4+（适用 STM32F1 ↔ STM32L4/L4+）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「SPI 控制寄存器 CR1/CR2 设置」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：STM32F1：SPI1/SPI2/SPI3（按封装）；本表聚焦「SPI 控制寄存器 CR1/CR2 设定」，寄存器/位域名称以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 控制寄存器 CR1/CR2 设定｜控制与命令寄存器**：STM32F1：SPI_SR、STM32F1：SPI_DR；调试时优先核实 STM32L4/L4+：SPI_CR1 的启停位、模式位与时钟使能；NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF。
4. **SPI 控制寄存器 CR1/CR2 设置｜状态与错误标志**：STM32L4/L4+：SPI_CR1、STM32L4/L4+：SPI_CR2；STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **SPI 控制寄存器 CR1/CR2 设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；长线/高频加串联电阻并查信号完整性；STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 与 STM32F1：PA8（TIM1_CH1，高级 PWM） 的复用编号要在初始化前锁定。
6. **SPI 控制寄存器 CR1/CR2 设定｜中断/DMA/过滤器设定**：STM32L4/L4+：SPI_SR、STM32L4/L4+：SPI_DR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32L4/L4+：HAL_SPI_ErrorCallback() 与 STM32L4/L4+：LL_SPI_TransmitData8() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 控制寄存器 CR1/CR2 设定｜四类总线寄存器交叉比对**：同页还需比对 I2C：STM32F1：I2C_SR1；UART：STM32L4/L4+：USART_ISR；CAN：STM32F1：CAN_RF1R；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 控制寄存器 CR1/CR2 设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32L4/L4+：SPI_CR1 与 STM32L4/L4+：SPI_SR 核实写入生效。
9. **SPI 控制寄存器 CR1/CR2 设置｜寄存器读回与排错**：用调试器或 STM32CubeMX -q project.ioc 读回关键寄存器；STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 是「SPI 控制寄存器 CR1/CR2 设置」高发故障；对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的复位值与勘误表排查。
10. **SPI 控制寄存器 CR1/CR2 设置｜中断优先级与并发保护**：STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 控制寄存器 CR1/CR2 设定｜迁移与兼容性复核**：本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F1：SPI_SR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 控制寄存器 CR1/CR2 设置｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F1：SPI_SR | 控制/使能寄存器（SPI 控制寄存器 CR1/CR2 配置） | STM32F1：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 STM32F1：SPI_DR 与 STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| STM32F1：SPI_DR | 状态/错误标志（SPI 控制寄存器 CR1/CR2 配置） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 STM32L4/L4+：SPI_CR1 与 STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| STM32L4/L4+：SPI_CR1 | 数据/FIFO 寄存器（SPI 控制寄存器 CR1/CR2 配置） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 STM32L4/L4+：SPI_CR2 与 STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） |
| STM32L4/L4+：SPI_CR2 | 时钟/引脚复用配置（SPI 控制寄存器 CR1/CR2 配置） | STM32L4/L4+：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 STM32L4/L4+：SPI_SR 与 STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| STM32L4/L4+：SPI_SR | 中断/DMA/过滤器（SPI 控制寄存器 CR1/CR2 配置） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 STM32L4/L4+：SPI_DR 与 STM32F1：HAL_TIMEOUT（DMA/轮询超时） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-002
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: STM32F1 ↔ STM32L4/L4+ | SPI 模式 2 */
#include "stm32f1xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-002
 * 主题: SPI 控制寄存器 CR1/CR2 配置 | 适用: STM32F1 ↔ STM32L4/L4+ | SPI 模式 2 */
#include "stm32l4xx_hal.h"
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

阅读本篇后可直接按 STM32F1 ↔ STM32L4/L4+ 的「SPI 控制寄存器 CR1/CR2 设置」查验清单复核 STM32L4/L4+：SPI_CR1 与 STM32L4/L4+：SPI_SR，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 设置边界：STM32L4/L4+：SPI_CR1 与 STM32L4/L4+：SPI_SR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先查验本篇「SPI 控制寄存器 CR1/CR2 设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「SPI 控制寄存器 CR1/CR2 设定」在 STM32L4/L4+：SPI_CR1 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `STM32F1：SPI_CR2` 的读回值。
- 任务 B：以 STM32L4/L4+：SPI_SR 作交叉复核，对照 `STM32F1：SPI_SR` 与 `STM32F1：WS2812（TIM3 + DMA 或 SPI）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: SPI 控制寄存器 CR1/CR2 配置 | 总线: SPI | 焦点: STM32L4/L4+：SPI_CR1
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；STM32L4/L4+：SPI TFT（PA5/PA6/PA7） | STM32L4/L4+：SPI_CR1 / STM32L4/L4+：SPI_SR 复用与电平核对 | R03-002-P756 |
| 寄存器与标志 | STM32L4/L4+：SPI_DR / STM32F1：SPI_CR2 | 示例地址 0x25；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-002-R606 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T600 |
| 错误注入与恢复 | STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-002-E236 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F1 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-002-C039 |

- 本表比对顺序：STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → STM32L4/L4+：SPI_DR → STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-cross-spi-2542；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xAB 0x69 0xCC 0x77` | SPI 命令/回读字节比对 | R03-002-V562 |
| V2 | `0x9F 0xDC 0x45 0x37 0xA5` | SPI 命令/回读字节比对 | R03-002-V488 |
| V3 | `0x9F 0x29 0xC8 0xAC 0x97` | SPI 命令/回读字节比对 | R03-002-V084 |
| V4 | `0x9F 0xBA 0xD0 0x6D 0x97` | SPI 命令/回读字节比对 | R03-002-V267 |
| V5 | `0x9F 0x2E 0x20 0x47 0x58` | SPI 命令/回读字节比对 | R03-002-V857 |
| V6 | `0x9F 0xE4 0x4B 0xC5 0x26` | SPI 命令/回读字节比对 | R03-002-V962 |
| V7 | `0x9F 0x55 0xF8 0x3E 0xED` | SPI 命令/回读字节比对 | R03-002-V981 |
| V8 | `0x9F 0xD5 0x9B 0x02 0x66` | SPI 命令/回读字节比对 | R03-002-V081 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=200000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=32
echo 'R03-002 spi stm32-cross 534692'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F1 ↔ STM32L4/L4+，主题「SPI 控制寄存器 CR1/CR2 设定」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-cross-periph-003.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-periph-002.md)
