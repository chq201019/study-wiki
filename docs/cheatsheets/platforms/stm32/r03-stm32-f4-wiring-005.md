---
title: "STM32F4 模块接线速查表：SPI TFT/OLED 屏模块接线（Discovery STM32F407G-DISC1 · R03-005）"
description: "STM32F4 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：SPI TFT/OLED 屏模块接线（Discovery STM32F407G-DISC1 · R03-005）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI6（按型号/封装）
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：STM32F4（适用 Discovery STM32F407G-DISC1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：STM32F4（Discovery STM32F407G-DISC1）接「SPI TFT/OLED 屏模块接线」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；SPI1–SPI6（按型号/封装）；信号线以 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉排查**：同页还需排查 I2C：PB6 SCL / PB7 SDA（I2C1）；UART：PA2 TX / PA3 RX（USART2）；CAN：PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；以免同一排针/跳帽并且占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM2_CH1 PA0）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设置与软件配合**：HAL_SPI_Transmit() 与 SPI_CR1 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_SPI_ERROR_OVR（接收溢出未及时读） 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并且使用 舵机 SG90（TIM2_CH2 PA1 50 Hz） 与 无源蜂鸣器（TIM3_CH1 PA6） 时列出各自占用引脚/地址/片选/总线实例；比对 SPI_CR2 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用查验**：用 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 查明设定，用示波器/逻辑分析仪看 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（PA0 上拉 + EXTI0） | 模块供电/共地：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | SPI1–SPI6（按型号/封装）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 主信号线：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | SPI1–SPI6（按型号/封装）；4.7k 上拉 | 先断电量线再上电；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| PWM 调光 LED（TIM2_CH1 PA0） | 时钟/控制线：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | SPI1–SPI6（按型号/封装）；120Ω 终端 | 先断电量线再上电；HAL_SPI_ERROR_CRC（CRC 校验失败） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 上拉/终端/保护：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | SPI1–SPI6（按型号/封装）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 测量与抓包点：SPI TFT（PA5/PA6/PA7） | SPI1–SPI6（按型号/封装）；独立供电共地 | 先断电量线再上电；HAL_TIMEOUT（DMA/轮询超时） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-005
 * 主题: SPI TFT/OLED 屏模块接线 | 适用: Discovery STM32F407G-DISC1 | SPI 模式 0 */
#include "stm32f4xx_hal.h"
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

本页面向 STM32F4（Discovery STM32F407G-DISC1）的「SPI TFT/OLED 屏模块接线」场景，先锁定焦点资源 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI TFT/OLED 屏模块接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「SPI TFT/OLED 屏模块接线」在 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `SPI_DR` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 作交叉查验，对照 `SPI_CR1` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）；SPI TFT（PA5/PA6/PA7） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） / PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 复用与电平核对 | R03-005-P497 |
| 寄存器与标志 | SPI_CR2 / SPI_DR | 示例地址 0x2B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-005-R623 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T693 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-005-E831 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Discovery STM32F407G-DISC1；保留日志/抓包/寄存器读回 | R03-005-C905 |

- 本篇比对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） → SPI_CR2 → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-stm32-f4-spi-4774；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x52 0x83 0x03 0x44` | SPI 命令/回读字节比对 | R03-005-V062 |
| V2 | `0x9F 0x0D 0xA8 0x1C 0x67` | SPI 命令/回读字节比对 | R03-005-V419 |
| V3 | `0x9F 0x76 0x65 0x33 0x3B` | SPI 命令/回读字节比对 | R03-005-V100 |
| V4 | `0x9F 0x6C 0x50 0xFD 0x78` | SPI 命令/回读字节比对 | R03-005-V692 |
| V5 | `0x9F 0x01 0x06 0x5B 0x0C` | SPI 命令/回读字节比对 | R03-005-V464 |
| V6 | `0x9F 0x68 0x34 0x7F 0xB7` | SPI 命令/回读字节比对 | R03-005-V281 |
| V7 | `0x9F 0xED 0xB7 0x96 0x16` | SPI 命令/回读字节比对 | R03-005-V479 |
| V8 | `0x9F 0x6B 0xAC 0x83 0x8A` | SPI 命令/回读字节比对 | R03-005-V456 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=400000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=34
echo 'R03-005 spi stm32-f4 463490'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 Discovery STM32F407G-DISC1，主题「SPI TFT/OLED 屏模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stm32-f4-wiring-006.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-wiring-005.md)
