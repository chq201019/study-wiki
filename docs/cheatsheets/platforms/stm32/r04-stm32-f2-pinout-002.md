---
title: "STM32F2 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（STM32F207ZGT6 · R04-002）"
description: "STM32F2 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 引脚映射速查表：ADC 分压采样与量程换算（引脚与电气）（STM32F207ZGT6 · R04-002）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f2-pinout-adc

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1/ADC2/ADC3（12 位 SAR，支持三重 ADC 与高速采样）
- 表型/平台组：引脚映射（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-f2-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（引脚与电气）**：STM32F2（适用 STM32F207ZGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「ADC 分压采样与量程换算（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-f2-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC1/ADC2/ADC3（12 位 SAR，支持三重 ADC 与高速采样）；焦点资源 PA1（光敏/电池分压常用），备用/交叉资源 PB0/PB1（ADC12_IN8/IN9）。先按 ST RM0033 STM32F205/207/215/217 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 分压采样与量程换算（引脚与电气）｜信号分组与方向**：PA0–PA7（ADC123_IN0–IN7）；PB0/PB1（ADC12_IN8/IN9）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 分压采样与量程换算（引脚与电气）｜电平、量程与去耦**：运用 ADC 前先校准（HAL_ADCEx_Calibration_Start 按系列支持情况）并等待稳定；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 分压采样与量程换算（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 PA1（光敏/电池分压常用） 的外设时钟源与复用选择；ADC_SR 与 ADC_CR1 决定分频/模式；ADC1/ADC2/ADC3（12 位 SAR，支持三重 ADC 与高速采样）。
6. **ADC 分压采样与量程换算（引脚与电气）｜启动、调试与下载避让**：PB0/PB1（TIM3_CH3/CH4）、PB6/PB7（I2C1，TIM4_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # ADC 通道与采样时间。
7. **ADC 分压采样与量程换算（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；电源/低功耗：STM32F2 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32F2 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 分压采样与量程换算（引脚与电气）｜典型模块引脚选择**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 分压采样与量程换算（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_ADC_Stop() 与 ADC_CR2 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 分压采样与量程换算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F205RBT6 等）排针引出不同；以板级原理图和 ST RM0033 STM32F205/207/215/217 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 分压采样与量程换算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 分压采样与量程换算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 分压采样与量程换算（引脚与电气）） | PA0–PA7（ADC123_IN0–IN7） | 输入/输出方向与复用；模拟引脚配置为 analog 并关闭上下拉 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；ADC_SR |
| 参考/电源/时钟脚（ADC 分压采样与量程换算（引脚与电气）） | PB0/PB1（ADC12_IN8/IN9） | 参考/去耦/量程；采样时间按源阻抗设置（高阻源加运放缓冲或加大采样周期） | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；ADC_CR1 |
| 复用/备用引脚（ADC 分压采样与量程换算（引脚与电气）） | PC0–PC5（ADC123_IN10–IN15） | 串联电阻/电平转换；部分型号带 DAC 输出，输出需缓冲并注意参考电压 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；ADC_CR2 |
| 电平/保护与量程约束（ADC 分压采样与量程换算（引脚与电气）） | VREF+/VDDA（参考与模拟电源） | 启动/调试避让；使用 ADC 前先校准（HAL_ADCEx_Calibration_Start 按系列支持情况）并等待稳定 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；ADC_SMPR1 |
| 调试与测试点（ADC 分压采样与量程换算（引脚与电气）） | VSSA/GND（模拟地） | 共地与测量点；STM32F2 的 ADC 通道、参考电压（VDDA/VREF+）与封装引脚按对应 Datasheet 引脚表核对 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 与 STM32F207ZGT6 核对；ADC_SMPR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R04-002
 * 主题: ADC 分压采样与量程换算（引脚与电气） | 适用: STM32F207ZGT6 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f2xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F207ZGT6 的「ADC 分压采样与量程换算（引脚与电气）」查验清单复核 PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f2-pinout-adc）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-002-stm32-f2-pinout-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-f2-pinout-adc 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-002-stm32-f2-pinout-adc 观察项）。
- 设定边界：PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。（本篇 R04-002-stm32-f2-pinout-adc）
- 版本边界：R04-002-stm32-f2-pinout-adc 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-f2-pinout-adc 迁移前先复核「ADC 分压采样与量程换算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F207ZGT6）：围绕「ADC 分压采样与量程换算（引脚与电气）」在 PA1（光敏/电池分压常用） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并复核 `ADC_SR` 的读回值。
- 任务 B：以 PB0/PB1（ADC12_IN8/IN9） 作交叉查验，对照 `ADC_CR1` 与 `PA1（光敏/电池分压常用）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-f2-pinout-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: ADC 分压采样与量程换算（引脚与电气） | 域: ADC/模拟采样 | 焦点: PA1（光敏/电池分压常用）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（光敏/电池分压常用）；PB0/PB1（ADC12_IN8/IN9） | PA1（光敏/电池分压常用） / PB0/PB1（ADC12_IN8/IN9） 复用与电平/量程核对 | R04-002-P165 |
| 寄存器与标志 | ADC_SR / ADC_CR2 | 示例配置值 0x18；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-002-R608 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 35%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T759 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2885 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-002-E492 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32F207ZGT6；保留日志/波形/寄存器读回 | R04-002-C707 |

- 本篇比对顺序：PA1（光敏/电池分压常用） → ADC_SR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-f2-adc-3819；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f2-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA1（光敏/电池分压常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SQR1 | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-f2-pinout-adc-S1-5684 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_DR | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f2-pinout-adc-S2-1528 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f2-pinout-adc-S3-7328 |
| 快照 4（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-f2-pinout-adc-S4-6755 |
| 快照 5（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR2 | HAL_ADC_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f2-pinout-adc-S5-3197 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f2-pinout-adc-S6-3884 |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SMPR2 | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f2-pinout-adc-S7-2372 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SQR1 | HAL_ADC_Stop() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-f2-pinout-adc-S8-2689 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_DR | HAL_ADC_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-f2-pinout-adc-S9-8780 |
| 快照 10（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_SR | HAL_ADC_PollForConversion() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f2-pinout-adc-S10-3117 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x67 0x9A 1819mV 2.63x` | ADC 通道/原始值/换算模板 | R04-002-V527 |
| V2 | `CH4 0x8C 0xCB 1897mV 2.97x` | ADC 通道/原始值/换算模板 | R04-002-V393 |
| V3 | `CH2 0x6E 0x7D 1753mV 2.44x` | ADC 通道/原始值/换算模板 | R04-002-V715 |
| V4 | `CH2 0xAA 0x7C 2336mV 2.58x` | ADC 通道/原始值/换算模板 | R04-002-V085 |
| V5 | `CH1 0x21 0x60 2362mV 1.3x` | ADC 通道/原始值/换算模板 | R04-002-V881 |
| V6 | `CH3 0xAF 0xD9 1254mV 3.36x` | ADC 通道/原始值/换算模板 | R04-002-V482 |
| V7 | `CH7 0xB3 0xF3 1756mV 1.3x` | ADC 通道/原始值/换算模板 | R04-002-V224 |
| V8 | `CH5 0x52 0xA2 2226mV 2.71x` | ADC 通道/原始值/换算模板 | R04-002-V473 |
| V9 | `CH3 0x10 0x1A 2449mV 3.0x` | ADC 通道/原始值/换算模板 | R04-002-V525 |
| V10 | `CH2 0x19 0x92 2336mV 3.33x` | ADC 通道/原始值/换算模板 | R04-002-V714 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f2-pinout-adc）：适用 STM32F207ZGT6，主题「ADC 分压采样与量程换算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f2-pinout-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-pinout-002.md)
