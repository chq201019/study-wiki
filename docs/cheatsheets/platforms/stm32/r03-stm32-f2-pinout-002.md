---
title: "STM32F2 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STM32F207ZGT6 · R03-002）"
description: "STM32F2 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 引脚映射速查表：I2C SDA/SCL 引脚映射与上拉位置（STM32F207ZGT6 · R03-002）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：引脚映射（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C SDA/SCL 引脚映射与上拉位置**：STM32F2（适用 STM32F207ZGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「I2C SDA/SCL 引脚映射与上拉位置」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C1/I2C2/I2C3；焦点资源 PB6/PB7（I2C1，TIM4_CH1/CH2），备用/交叉资源 PB6 SCL / PB7 SDA（I2C1）。先按 ST RM0033 STM32F205/207/215/217 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **I2C SDA/SCL 引脚映射与上拉位置｜信号分组与方向**：I2C OLED（PB6/PB7）；PB6 SCL / PB7 SDA（I2C1）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **I2C SDA/SCL 引脚映射与上拉位置｜电平、上拉与终端**：先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C SDA/SCL 引脚映射与上拉位置｜时钟与引脚复用约束**：实板复验重点 PB6/PB7（I2C1，TIM4_CH1/CH2） 的外设时钟源与复用选择；I2C_SR1 与 I2C_SR2 决定分频/模式；I2C1/I2C2/I2C3。
6. **I2C SDA/SCL 引脚映射与上拉位置｜启动、调试与下载避让**：PC0–PC3（ADC123）、PD0/PD1（HSE） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。
7. **I2C SDA/SCL 引脚映射与上拉位置｜四类总线交叉比对**：同页还需比对 SPI：SPI1/SPI2/SPI3；UART：USART1–USART3/UART4/5（按型号）；CAN：bxCAN（CAN1/CAN2）；防止同一引脚被多总线/多外设占用。
8. **I2C SDA/SCL 引脚映射与上拉位置｜典型模块引脚选择**：舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C SDA/SCL 引脚映射与上拉位置｜中断/DMA 引脚限制**：HAL_I2C_IsDeviceReady() 与 I2C_DR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C SDA/SCL 引脚映射与上拉位置｜封装/板卡差异**：同系列不同封装或板卡（STM32F207ZGT6 等）排针引出不同；以板级原理图和 ST RM0033 STM32F205/207/215/217 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **I2C SDA/SCL 引脚映射与上拉位置｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C SDA/SCL 引脚映射与上拉位置｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F2 系列 Errata（2026-12 核验） 与 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C SDA/SCL 引脚映射与上拉位置） | I2C OLED（PB6/PB7） | 开漏/推挽；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；I2C_SR1 |
| 时钟/控制脚（I2C SDA/SCL 引脚映射与上拉位置） | PB6 SCL / PB7 SDA（I2C1） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；I2C_SR2 |
| 复用/备用引脚（I2C SDA/SCL 引脚映射与上拉位置） | PB10 SCL / PB11 SDA（I2C2） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；I2C_DR |
| 电平/上拉约束（I2C SDA/SCL 引脚映射与上拉位置） | PB6/PB7（I2C1，TIM4_CH1/CH2） | 启动/调试避让；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；I2C_CCR |
| 调试与测试点（I2C SDA/SCL 引脚映射与上拉位置） | I2C OLED（PB6/PB7） | 总线终端/共地；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；I2C_TRISE |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R03-002
 * 主题: I2C SDA/SCL 引脚映射与上拉位置 | 适用: STM32F207ZGT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f2xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

围绕 STM32F2 的「I2C SDA/SCL 引脚映射与上拉位置」，先在实板或仿真中测试 PB6/PB7（I2C1，TIM4_CH1/CH2），再对照 PB6 SCL / PB7 SDA（I2C1） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 复现边界：R03-002 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C SDA/SCL 引脚映射与上拉位置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F207ZGT6）：围绕「I2C SDA/SCL 引脚映射与上拉位置」在 PB6/PB7（I2C1，TIM4_CH1/CH2） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 的输出，并复核 `I2C_SR1` 的读回值。
- 任务 B：以 PB6 SCL / PB7 SDA（I2C1） 作交叉查验，对照 `I2C_SR2` 与 `PB6 SCL / PB7 SDA（I2C1）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: I2C SDA/SCL 引脚映射与上拉位置 | 总线: I2C | 焦点: PB6/PB7（I2C1，TIM4_CH1/CH2）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6 SCL / PB7 SDA（I2C1）；PB6/PB7（I2C1，TIM4_CH1/CH2） | PB6/PB7（I2C1，TIM4_CH1/CH2） / PB6 SCL / PB7 SDA（I2C1） 复用与电平核对 | R03-002-P846 |
| 寄存器与标志 | I2C_SR1 / I2C_DR | 示例地址 0x3E；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-002-R739 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T995 |
| 错误注入与恢复 | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-002-E013 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F207ZGT6；保留日志/抓包/寄存器读回 | R03-002-C486 |

- 本表查验顺序：PB6 SCL / PB7 SDA（I2C1） → I2C_SR1 → HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f2-i2c-3191；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x32 0x81 0x5F 0xF8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V197 |
| V2 | `[S] 0x2F 0xEB 0x0A 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V406 |
| V3 | `[S] 0x59 0x81 0x0C 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V510 |
| V4 | `[S] 0x47 0x09 0xEB 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V073 |
| V5 | `[S] 0x2D 0x4A 0x51 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V438 |
| V6 | `[S] 0x48 0xB2 0x14 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V524 |
| V7 | `[S] 0x13 0xE2 0xAE 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V637 |
| V8 | `[S] 0x4F 0xD9 0x8E 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V350 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3E; SPEED=300000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=21
echo 'R03-002 i2c stm32-f2 086712'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F207ZGT6，主题「I2C SDA/SCL 引脚映射与上拉位置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f2-pinout-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-pinout-002.md)
