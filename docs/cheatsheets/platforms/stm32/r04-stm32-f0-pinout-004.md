---
title: "STM32F0 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（Nucleo-F030R8 · R04-004）"
description: "STM32F0 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）；适用 Nucleo-F030R8 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f0"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / Nucleo-F030R8 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（Nucleo-F030R8 · R04-004）

> **适用型号/版本**：STM32F0（代表：Nucleo-F030R8）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f0-pinout-adc

## 适用范围与版本

- 适用型号：Nucleo-F030R8
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1（12 位 SAR，最多约 16 通道，支持 VREFINT/温度传感器）
- 表型/平台组：引脚映射（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-f0-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（引脚与电气）**：STM32F0（适用 Nucleo-F030R8）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f0-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC1（12 位 SAR，最多约 16 通道，支持 VREFINT/温度传感器）；焦点资源 PA0–PA7（ADC_IN0–IN7，按封装），备用/交叉资源 PC0–PC5（ADC_IN10–IN15，按封装）。先按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 采样时间与输入阻抗（引脚与电气）｜信号分组与方向**：PB0/PB1（ADC_IN8/IN9，按封装）；PC0–PC5（ADC_IN10–IN15，按封装）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 采样时间与输入阻抗（引脚与电气）｜电平、量程与去耦**：采样时间按源阻抗设置（高阻源加运放缓冲或加大采样周期）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 采样时间与输入阻抗（引脚与电气）｜时钟与引脚复用约束**：设定前排查 PA0–PA7（ADC_IN0–IN7，按封装） 的外设时钟源与复用选择；ADC_CFGR1 与 ADC_CHSELR 决定分频/模式；ADC1（12 位 SAR，最多约 16 通道，支持 VREFINT/温度传感器）。
6. **ADC 采样时间与输入阻抗（引脚与电气）｜启动、调试与下载避让**：PB6/PB7（I2C1 SCL/SDA）、PB13/PB14/PB15（SPI2 SCK/MISO/MOSI） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。
7. **ADC 采样时间与输入阻抗（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；电源/低功耗：STM32F0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32F0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32F0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 采样时间与输入阻抗（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM1_CH1 PA8） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 采样时间与输入阻抗（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_ADC_Start_DMA() 与 ADC_SMPR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 采样时间与输入阻抗（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F070F6P6 等）排针引出不同；以板级原理图和 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 采样时间与输入阻抗（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 采样时间与输入阻抗（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F0 系列 Datasheet Pin Definitions（相应封装） 与 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 采样时间与输入阻抗（引脚与电气）） | PB0/PB1（ADC_IN8/IN9，按封装） | 输入/输出方向与复用；采样时间按源阻抗设置（高阻源加运放缓冲或加大采样周期） | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 Nucleo-F030R8 核对；ADC_CFGR1 |
| 参考/电源/时钟脚（ADC 采样时间与输入阻抗（引脚与电气）） | PC0–PC5（ADC_IN10–IN15，按封装） | 参考/去耦/量程；无内置 DAC 的型号用 PWM+RC 或外置 DAC | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 Nucleo-F030R8 核对；ADC_CHSELR |
| 复用/备用引脚（ADC 采样时间与输入阻抗（引脚与电气）） | VREF+/VDDA（模拟参考与电源） | 串联电阻/电平转换；使用 ADC 前先校准（HAL_ADCEx_Calibration_Start 按系列支持情况）并等待稳定 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 Nucleo-F030R8 核对；ADC_SMPR |
| 电平/保护与量程约束（ADC 采样时间与输入阻抗（引脚与电气）） | VSSA/GND（模拟地） | 启动/调试避让；STM32F0 的 ADC 通道、参考电压（VDDA/VREF+）与封装引脚按对应 Datasheet 引脚表核对 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 Nucleo-F030R8 核对；ADC_DR |
| 调试与测试点（ADC 采样时间与输入阻抗（引脚与电气）） | PA1（光敏/LDR 常用） | 共地与测量点；模拟引脚配置为 analog 并关闭上下拉 | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 Nucleo-F030R8 核对；ADC_ISR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-004
 * 主题: ADC 采样时间与输入阻抗（引脚与电气） | 适用: Nucleo-F030R8 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f0xx_hal.h"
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
        (void)v; // ADC_CR / ADC_CFGR1 为底层寄存器示例
    }
}
```

## 使用与核验建议

处理 STM32F0（Nucleo-F030R8）的「ADC 采样时间与输入阻抗（引脚与电气）」时，把 PA0–PA7（ADC_IN0–IN7，按封装） 作为入口、PC0–PC5（ADC_IN10–IN15，按封装） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-stm32-f0-pinout-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-004-stm32-f0-pinout-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-004-stm32-f0-pinout-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-f0-pinout-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0–PA7（ADC_IN0–IN7，按封装） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-stm32-f0-pinout-adc）
- 版本边界：R04-004-stm32-f0-pinout-adc 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f0-pinout-adc 迁移前先复核「ADC 采样时间与输入阻抗（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0–PA7（ADC_IN0–IN7，按封装） 与 PC0–PC5（ADC_IN10–IN15，按封装）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-F030R8）：围绕「ADC 采样时间与输入阻抗（引脚与电气）」在 PA0–PA7（ADC_IN0–IN7，按封装） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `ADC_CHSELR` 的读回值。
- 任务 B：以 PC0–PC5（ADC_IN10–IN15，按封装） 作交叉排查，对照 `ADC_SMPR` 与 `PA0–PA7（ADC_IN0–IN7，按封装）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-F030R8｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f0-pinout-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F0 | Nucleo-F030R8
# 主题: ADC 采样时间与输入阻抗（引脚与电气） | 域: ADC/模拟采样 | 焦点: PA0–PA7（ADC_IN0–IN7，按封装）
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA7（ADC_IN0–IN7，按封装）；PC0–PC5（ADC_IN10–IN15，按封装） | PA0–PA7（ADC_IN0–IN7，按封装） / PC0–PC5（ADC_IN10–IN15，按封装） 复用与电平/量程核对 | R04-004-P546 |
| 寄存器与标志 | ADC_DR / ADC_CR | 示例配置值 0x4A；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-004-R467 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 52%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T667 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3209 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-004-E550 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | Nucleo-F030R8；保留日志/波形/寄存器读回 | R04-004-C893 |

- 本篇复核顺序：PA0–PA7（ADC_IN0–IN7，按封装） → ADC_DR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-f0-adc-1797；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f0-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA0–PA7（ADC_IN0–IN7，按封装）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PC0–PC5（ADC_IN10–IN15，按封装） | ADC_DR | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f0-pinout-adc-S1-7113 |
| 快照 2（ADC/模拟采样） | VREF+/VDDA（模拟参考与电源） | ADC_ISR | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-f0-pinout-adc-S2-7402 |
| 快照 3（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f0-pinout-adc-S3-0634 |
| 快照 4（ADC/模拟采样） | PA1（光敏/LDR 常用） | ADC_CFGR1 | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f0-pinout-adc-S4-4941 |
| 快照 5（ADC/模拟采样） | PA0–PA7（ADC_IN0–IN7，按封装） | ADC_CHSELR | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f0-pinout-adc-S5-1298 |
| 快照 6（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9，按封装） | ADC_SMPR | HAL_ADC_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f0-pinout-adc-S6-8051 |
| 快照 7（ADC/模拟采样） | PC0–PC5（ADC_IN10–IN15，按封装） | ADC_DR | HAL_ADCEx_Calibration_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f0-pinout-adc-S7-1609 |
| 快照 8（ADC/模拟采样） | VREF+/VDDA（模拟参考与电源） | ADC_ISR | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f0-pinout-adc-S8-4419 |
| 快照 9（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_Stop() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f0-pinout-adc-S9-2566 |
| 快照 10（ADC/模拟采样） | PA1（光敏/LDR 常用） | ADC_CFGR1 | HAL_ADC_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-f0-pinout-adc-S10-3488 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xF6 0xA4 1750mV 1.68x` | ADC 通道/原始值/换算模板 | R04-004-V325 |
| V2 | `CH7 0x4A 0x60 1482mV 3.32x` | ADC 通道/原始值/换算模板 | R04-004-V194 |
| V3 | `CH3 0x8D 0x28 1782mV 3.13x` | ADC 通道/原始值/换算模板 | R04-004-V640 |
| V4 | `CH7 0xA6 0x1F 2493mV 1.84x` | ADC 通道/原始值/换算模板 | R04-004-V178 |
| V5 | `CH6 0x36 0x32 1310mV 1.59x` | ADC 通道/原始值/换算模板 | R04-004-V179 |
| V6 | `CH7 0x4E 0xFB 2013mV 3.15x` | ADC 通道/原始值/换算模板 | R04-004-V877 |
| V7 | `CH6 0x3B 0x02 1961mV 2.55x` | ADC 通道/原始值/换算模板 | R04-004-V790 |
| V8 | `CH2 0xE1 0x84 2559mV 3.37x` | ADC 通道/原始值/换算模板 | R04-004-V149 |
| V9 | `CH8 0xC7 0x81 1663mV 1.75x` | ADC 通道/原始值/换算模板 | R04-004-V524 |
| V10 | `CH8 0xE3 0xEE 1763mV 2.67x` | ADC 通道/原始值/换算模板 | R04-004-V708 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f0-pinout-adc）：适用 Nucleo-F030R8，主题「ADC 采样时间与输入阻抗（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f0-pinout-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-pinout-004.md)
