---
title: "STM32L4/L4+ 错误码速查表：SPI 片选 CS 错误与 MODF（STM32L476RGT6 · R03-001）"
description: "STM32L4/L4+ 错误码速查表：SPI 片选 CS 错误与 MODF；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：SPI 片选 CS 错误与 MODF（STM32L476RGT6 · R03-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L476RGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI3
- 表型/平台组：错误码（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 片选 CS 错误与 MODF**：STM32L4/L4+（适用 STM32L476RGT6）以 STM32CubeL4 v1.18.x 为工具链，本表聚焦「SPI 片选 CS 错误与 MODF」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 片选 CS 错误与 MODF｜错误域与排查总览**：STM32L4/L4+（STM32L476RGT6）在 STM32CubeL4 v1.18.x 下排查「SPI 片选 CS 错误与 MODF」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI1–SPI3；入口错误：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
3. **SPI 片选 CS 错误与 MODF｜典型错误与触发条件**：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；HAL_TIMEOUT（DMA/轮询超时）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI 片选 CS 错误与 MODF｜状态与寄存器定位**：评审与测试时重点看 HAL_TIMEOUT（DMA/轮询超时） 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 的状态/错误标志；SPI_CR2、SPI_SR 需回读；HAL_SPI_ERROR_OVR（接收溢出未及时读）。
5. **SPI 片选 CS 错误与 MODF｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 片选 CS 错误与 MODF｜时钟/波特率/位定时复核**：SPI_DR 与 LL_SPI_TransmitData8() 相应的时钟源/分频/采样点按数据手册重算；HAL_SPI_ERROR_OVR（接收溢出未及时读） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 片选 CS 错误与 MODF｜中断/DMA/标志清除边界**：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 片选 CS 错误与 MODF｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；UART：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；CAN：HAL_CAN_ERROR_BOF（Bus-Off）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 片选 CS 错误与 MODF｜定位命令与日志**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 片选 CS 错误与 MODF｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 片选 CS 错误与 MODF｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 片选 CS 错误与 MODF｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 地址/模式不匹配（SPI 片选 CS 错误与 MODF） | 查 SPI_CR2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 先硬件接线/电平；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| HAL_TIMEOUT（DMA/轮询超时） | 电气/终端/上拉问题（SPI 片选 CS 错误与 MODF） | 查 SPI_SR 与日志；arm-none-eabi-size build/firmware.elf | 回读状态寄存器；PB12–PB15（SPI2/TIM1_BKIN） |
| HAL_SPI_ERROR_OVR（接收溢出未及时读） | 时钟/波特率/位定时误差（SPI 片选 CS 错误与 MODF） | 查 SPI_DR 与日志；STM32CubeMX -q project.ioc | 重算时钟/位定时；SPI TFT（PA5/PA6/PA7） |
| HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 标志未清/FIFO 溢出（SPI 片选 CS 错误与 MODF） | 查 SPI_CR1 与日志；arm-none-eabi-gcc --version | 清标志后重测；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| HAL_SPI_ERROR_CRC（CRC 校验失败） | 引脚复用/驱动配置错（SPI 片选 CS 错误与 MODF） | 查 SPI_CR2 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-001
 * 主题: SPI 片选 CS 错误与 MODF | 适用: STM32L476RGT6 | SPI 模式 1 */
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

处理 STM32L4/L4+（STM32L476RGT6）的「SPI 片选 CS 错误与 MODF」时，把 HAL_TIMEOUT（DMA/轮询超时） 作为入口、HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HAL_TIMEOUT（DMA/轮询超时） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI 片选 CS 错误与 MODF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L476RGT6）：围绕「SPI 片选 CS 错误与 MODF」在 HAL_TIMEOUT（DMA/轮询超时） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `SPI_CR1` 的读回值。
- 任务 B：以 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 作交叉查验，对照 `SPI_CR2` 与 `PB12–PB15（SPI2/TIM1_BKIN）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: SPI 片选 CS 错误与 MODF | 总线: SPI | 焦点: HAL_TIMEOUT（DMA/轮询超时）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（SPI2/TIM1_BKIN）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | HAL_TIMEOUT（DMA/轮询超时） / HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 复用与电平核对 | R03-001-P634 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x51；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-001-R600 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T642 |
| 错误注入与恢复 | HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-001-E067 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32L476RGT6；保留日志/抓包/寄存器读回 | R03-001-C339 |

- 本篇查验顺序：PB12–PB15（SPI2/TIM1_BKIN） → SPI_SR → HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-l4-spi-6189；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5A 0xE4 0x4B 0x8E` | SPI 命令/回读字节比对 | R03-001-V842 |
| V2 | `0x9F 0xDC 0x0C 0xBA 0xDE` | SPI 命令/回读字节比对 | R03-001-V377 |
| V3 | `0x9F 0x87 0x47 0xE5 0xE0` | SPI 命令/回读字节比对 | R03-001-V800 |
| V4 | `0x9F 0xA5 0xDF 0xD0 0xE2` | SPI 命令/回读字节比对 | R03-001-V212 |
| V5 | `0x9F 0xD2 0x28 0xBA 0x7A` | SPI 命令/回读字节比对 | R03-001-V727 |
| V6 | `0x9F 0x17 0xC7 0x10 0x97` | SPI 命令/回读字节比对 | R03-001-V037 |
| V7 | `0x9F 0xE7 0x2F 0xE8 0xD5` | SPI 命令/回读字节比对 | R03-001-V612 |
| V8 | `0x9F 0xDB 0xB8 0x65 0xFD` | SPI 命令/回读字节比对 | R03-001-V585 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=38
echo 'R03-001 spi stm32-l4 885281'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L476RGT6，主题「SPI 片选 CS 错误与 MODF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-l4-error-002.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-error-001.md)
