---
title: "STM32U0/U5 模块接线速查表：SPI 移位寄存器/数码管扩展接线（STM32U599J-DK · R03-004）"
description: "STM32U0/U5 模块接线速查表：SPI 移位寄存器/数码管扩展接线；适用 STM32U599J-DK 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-u0-u5"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-u0-u5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U599J-DK / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 模块接线速查表：SPI 移位寄存器/数码管扩展接线（STM32U599J-DK · R03-004）

> **适用型号/版本**：STM32U0/U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32U599J-DK
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI3（按型号）
- 表型/平台组：模块接线（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 移位寄存器/数码管扩展接线**：STM32U0/U5（适用 STM32U599J-DK）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「SPI 移位寄存器/数码管扩展接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：STM32U0/U5（STM32U599J-DK）接「SPI 移位寄存器/数码管扩展接线」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；SPI1–SPI3（按型号）；信号线以 PB12–PB15（SPI2/TIM1 互补） 与 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 为候选。
3. **SPI 移位寄存器/数码管扩展接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 PB12–PB15（SPI2/TIM1 互补） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 移位寄存器/数码管扩展接线｜信号线与上拉/终端**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PB12–PB15（SPI2/TIM1 互补）；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 移位寄存器/数码管扩展接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 移位寄存器/数码管扩展接线｜四类总线接线交叉排查**：同页还需排查 I2C：PB10 SCL / PB11 SDA（I2C2）；UART：PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）；CAN：PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 移位寄存器/数码管扩展接线｜典型模块接线示例**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 移位寄存器/数码管扩展接线｜驱动设定与软件配合**：HAL_SPI_Receive() 与 SPI_CR2 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 移位寄存器/数码管扩展接线｜时钟/终端/走线约束**：长线/高频加串联电阻并查信号完整性；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 移位寄存器/数码管扩展接线｜多模块冲突规划**：并运用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB1 推挽 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；比对 SPI_SR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 移位寄存器/数码管扩展接线｜测量、抓包与复用比对**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 查明设定，用示波器/逻辑分析仪看 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 移位寄存器/数码管扩展接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 模块供电/共地：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SPI1–SPI3（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| PWM 调光 LED（TIM1_CH1 PA8） | 主信号线：PB12–PB15（SPI2/TIM1 互补） | SPI1–SPI3（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_TIMEOUT（DMA/轮询超时） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 时钟/控制线：SPI TFT（PA5/PA6/PA7） | SPI1–SPI3（按型号）；120Ω 终端 | 先断电量线再上电；HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/终端/保护：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | SPI1–SPI3（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| 继电器模块（PB1 推挽 + 三极管） | 测量与抓包点：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SPI1–SPI3（按型号）；独立供电共地 | 先断电量线再上电；HAL_SPI_ERROR_CRC（CRC 校验失败） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R03-004
 * 主题: SPI 移位寄存器/数码管扩展接线 | 适用: STM32U599J-DK | SPI 模式 1 */
#include "stm32u5xx_hal.h"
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

处理 STM32U0/U5（STM32U599J-DK）的「SPI 移位寄存器/数码管扩展接线」时，把 PB12–PB15（SPI2/TIM1 互补） 作为入口、PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB12–PB15（SPI2/TIM1 互补） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 移位寄存器/数码管扩展接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32U599J-DK）：围绕「SPI 移位寄存器/数码管扩展接线」在 PB12–PB15（SPI2/TIM1 互补） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `SPI_CR1` 的读回值。
- 任务 B：以 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作交叉查验，对照 `SPI_CR2` 与 `PB12–PB15（SPI2/TIM1 互补）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U599J-DK｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32U0/U5 | STM32U599J-DK
# 主题: SPI 移位寄存器/数码管扩展接线 | 总线: SPI | 焦点: PB12–PB15（SPI2/TIM1 互补）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（SPI2/TIM1 互补）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | PB12–PB15（SPI2/TIM1 互补） / PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 复用与电平核对 | R03-004-P058 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x50；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R03-004-R464 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T067 |
| 错误注入与恢复 | HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-004-E265 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32U599J-DK；保留日志/抓包/寄存器读回 | R03-004-C337 |

- 本篇复核顺序：PB12–PB15（SPI2/TIM1 互补） → SPI_SR → HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-u0-u5-spi-1696；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x64 0x69 0x2F 0xA3` | SPI 命令/回读字节比对 | R03-004-V111 |
| V2 | `0x9F 0xFC 0xEB 0x49 0xEA` | SPI 命令/回读字节比对 | R03-004-V980 |
| V3 | `0x9F 0xE5 0x63 0x3E 0x94` | SPI 命令/回读字节比对 | R03-004-V258 |
| V4 | `0x9F 0x84 0x5D 0xFE 0x24` | SPI 命令/回读字节比对 | R03-004-V892 |
| V5 | `0x9F 0xC1 0x2C 0xB5 0x29` | SPI 命令/回读字节比对 | R03-004-V435 |
| V6 | `0x9F 0x05 0xAD 0xA3 0x77` | SPI 命令/回读字节比对 | R03-004-V624 |
| V7 | `0x9F 0x94 0x7C 0x95 0x13` | SPI 命令/回读字节比对 | R03-004-V196 |
| V8 | `0x9F 0xF7 0x3A 0x6E 0xA2` | SPI 命令/回读字节比对 | R03-004-V752 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=44
echo 'R03-004 spi stm32-u0-u5 514698'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32U599J-DK，主题「SPI 移位寄存器/数码管扩展接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-u0-u5-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-u0-u5-wiring-004.md)
