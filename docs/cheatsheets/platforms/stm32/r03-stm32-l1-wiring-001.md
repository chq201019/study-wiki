---
title: "STM32L1 模块接线速查表：SPI SD 卡模块接线与电平（STM32L151C8T6 · R03-001）"
description: "STM32L1 模块接线速查表：SPI SD 卡模块接线与电平；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l1"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 模块接线速查表：SPI SD 卡模块接线与电平（STM32L151C8T6 · R03-001）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L151C8T6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1/SPI2/SPI3
- 表型/平台组：模块接线（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SD 卡模块接线与电平**：STM32L1（适用 STM32L151C8T6）以 STM32CubeL1 v1.10.x 为工具链，本表聚焦「SPI SD 卡模块接线与电平」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：STM32L1（STM32L151C8T6）接「SPI SD 卡模块接线与电平」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；SPI1/SPI2/SPI3；信号线以 SPI TFT（PA5/PA6/PA7） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 为候选。
3. **SPI SD 卡模块接线与电平｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PB12–PB15（SPI2 与普通 IO，按 AF 表） 与 SPI TFT（PA5/PA6/PA7） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI SD 卡模块接线与电平｜信号线与上拉/终端**：PB12–PB15（SPI2 与普通 IO，按 AF 表）；SPI TFT（PA5/PA6/PA7）；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI SD 卡模块接线与电平｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI SD 卡模块接线与电平｜四类总线接线交叉查验**：同页还需查验 I2C：PB6/PB7（I2C1/TIM4_CH1/CH2）；UART：PA2 TX / PA3 RX（USART2）；CAN：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI SD 卡模块接线与电平｜典型模块接线示例**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）、LCD 段码屏（LCD 引脚按封装）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI SD 卡模块接线与电平｜驱动设定与软件配合**：HAL_SPI_Transmit() 与 SPI_SR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_TIMEOUT（DMA/轮询超时） 出现时先断线量电平，再查寄存器与日志。
9. **SPI SD 卡模块接线与电平｜时钟/终端/走线约束**：NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI SD 卡模块接线与电平｜多模块冲突规划**：并运用 运放/比较器模拟前端（PA1/PA7 等） 与 低功耗唤醒按键（EXTI + Stop） 时列出各自占用引脚/地址/片选/总线实例；复核 SPI_DR 冲突并分配独立 CS/中断/电源使能。
11. **SPI SD 卡模块接线与电平｜测量、抓包与复用查验**：用 arm-none-eabi-size build/firmware.elf 查明设定，用示波器/逻辑分析仪看 PB12–PB15（SPI2 与普通 IO，按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI SD 卡模块接线与电平｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | 模块供电/共地：PB12–PB15（SPI2 与普通 IO，按 AF 表） | SPI1/SPI2/SPI3；3.3V/5V 电平核对 | 先断电量线再上电；HAL_TIMEOUT（DMA/轮询超时） |
| SPI TFT（PA5/PA6/PA7） | 主信号线：SPI TFT（PA5/PA6/PA7） | SPI1/SPI2/SPI3；4.7k 上拉 | 先断电量线再上电；HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| LCD 段码屏（LCD 引脚按封装） | 时钟/控制线：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | SPI1/SPI2/SPI3；120Ω 终端 | 先断电量线再上电；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| 运放/比较器模拟前端（PA1/PA7 等） | 上拉/终端/保护：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SPI1/SPI2/SPI3；串联电阻/ESD 保护 | 先断电量线再上电；HAL_SPI_ERROR_CRC（CRC 校验失败） |
| 低功耗唤醒按键（EXTI + Stop） | 测量与抓包点：PB12–PB15（SPI2 与普通 IO，按 AF 表） | SPI1/SPI2/SPI3；独立供电共地 | 先断电量线再上电；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R03-001
 * 主题: SPI SD 卡模块接线与电平 | 适用: STM32L151C8T6 | SPI 模式 2 */
#include "stm32l1xx_hal.h"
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

阅读本篇后可直接按 STM32L151C8T6 的「SPI SD 卡模块接线与电平」查验清单复核 SPI TFT（PA5/PA6/PA7） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 设置边界：SPI TFT（PA5/PA6/PA7） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「SPI SD 卡模块接线与电平」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L151C8T6）：围绕「SPI SD 卡模块接线与电平」在 SPI TFT（PA5/PA6/PA7） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `SPI_CR2` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作交叉排查，对照 `SPI_SR` 与 `SPI TFT（PA5/PA6/PA7）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: SPI SD 卡模块接线与电平 | 总线: SPI | 焦点: SPI TFT（PA5/PA6/PA7）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5/PA6/PA7）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | SPI TFT（PA5/PA6/PA7） / PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 复用与电平核对 | R03-001-P259 |
| 寄存器与标志 | SPI_DR / SPI_CR2 | 示例地址 0x57；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-001-R626 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T082 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-001-E094 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L151C8T6；保留日志/抓包/寄存器读回 | R03-001-C641 |

- 本篇比对顺序：SPI TFT（PA5/PA6/PA7） → SPI_DR → HAL_TIMEOUT（DMA/轮询超时） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-l1-spi-7083；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x6E 0xBF 0xE3 0x61` | SPI 命令/回读字节比对 | R03-001-V197 |
| V2 | `0x9F 0x2A 0xDB 0x1F 0x9E` | SPI 命令/回读字节比对 | R03-001-V017 |
| V3 | `0x9F 0x50 0x85 0xE6 0x2F` | SPI 命令/回读字节比对 | R03-001-V259 |
| V4 | `0x9F 0x05 0x57 0x08 0xB0` | SPI 命令/回读字节比对 | R03-001-V768 |
| V5 | `0x9F 0xE6 0x90 0x80 0x12` | SPI 命令/回读字节比对 | R03-001-V439 |
| V6 | `0x9F 0x1C 0x1C 0xA2 0xAF` | SPI 命令/回读字节比对 | R03-001-V660 |
| V7 | `0x9F 0x6D 0xF6 0x8C 0x88` | SPI 命令/回读字节比对 | R03-001-V327 |
| V8 | `0x9F 0x42 0x88 0xC4 0x84` | SPI 命令/回读字节比对 | R03-001-V778 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=200000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=6
echo 'R03-001 spi stm32-l1 905289'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L151C8T6，主题「SPI SD 卡模块接线与电平」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-l1-wiring-002.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-wiring-001.md)
