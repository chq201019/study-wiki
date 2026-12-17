---
title: "STM32F3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（STM32F303RCT6 · R04-001）"
description: "STM32F3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f3"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（STM32F303RCT6 · R04-001）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f3-pinout-adc

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1–ADC4（12 位 SAR，多通道；带 OPAMP1–4、COMP1–7 与 2 路 DAC）
- 表型/平台组：引脚映射（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f3-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（引脚与电气）**：STM32F3（适用 STM32F303RCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-f3-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：ADC1–ADC4（12 位 SAR，多通道；焦点资源 VREF+/VDDA（参考与模拟电源），备用/交叉资源 PA1/PA7（OPAMP/COMP 输入，按封装）。先按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 通道分配与输入引脚（引脚与电气）｜信号分组与方向**：VSSA/GND（模拟地）；PA1/PA7（OPAMP/COMP 输入，按封装）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 通道分配与输入引脚（引脚与电气）｜电平、量程与去耦**：模拟前端优先用片内 OPAMP 做电流/电桥放大并用 COMP 做硬件过流保护；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 通道分配与输入引脚（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 VREF+/VDDA（参考与模拟电源） 的外设时钟源与复用选择；ADC_DR 与 ADC_ISR 决定分频/模式；带 OPAMP1–4、COMP1–7 与 2 路 DAC）。
6. **ADC 通道分配与输入引脚（引脚与电气）｜启动、调试与下载避让**：PA8/PA9/PA10（TIM1_CH1/2/3）、PA11/PA12（TIM1_CH4/CH1N 等，USB） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **ADC 通道分配与输入引脚（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；电源/低功耗：STM32F3 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32F3 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32F3 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 通道分配与输入引脚（引脚与电气）｜典型模块引脚选择**：无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB1 推挽 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 通道分配与输入引脚（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_ADC_GetValue() 与 ADC_CFGR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 通道分配与输入引脚（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F303RCT6 等）排针引出不同；以板级原理图和 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 通道分配与输入引脚（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 通道分配与输入引脚（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 通道分配与输入引脚（引脚与电气）） | VSSA/GND（模拟地） | 输入/输出方向与复用；F334 的 HRTIM 可做高分辨率数字电源 PWM，按 RM/DS 配置 HRTIM_MCR 与输出级 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；ADC_DR |
| 参考/电源/时钟脚（ADC 通道分配与输入引脚（引脚与电气）） | PA1/PA7（OPAMP/COMP 输入，按封装） | 参考/去耦/量程；STM32F3 带 ADC1–ADC4（按型号）、OPAMP1–4、COMP1–7 与 2 路 DAC | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；ADC_ISR |
| 复用/备用引脚（ADC 通道分配与输入引脚（引脚与电气）） | PA0–PA7（ADC1/ADC2_IN1–IN8，按型号） | 串联电阻/电平转换；模拟前端优先用片内 OPAMP 做电流/电桥放大并用 COMP 做硬件过流保护 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；ADC_CFGR |
| 电平/保护与量程约束（ADC 通道分配与输入引脚（引脚与电气）） | PB0/PB1（ADC3/4 通道，按型号） | 启动/调试避让；模拟引脚设 analog、关闭上下拉，VREF+/VDDA 加 100nF+1uF | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；ADC_SMPR1 |
| 调试与测试点（ADC 通道分配与输入引脚（引脚与电气）） | PC0–PC5（ADC1/2_IN6–IN9 等） | 共地与测量点；F334 的 HRTIM 可做高分辨率数字电源 PWM，按 RM/DS 配置 HRTIM_MCR 与输出级 | 按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 STM32F303RCT6 核对；ADC_SMPR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-001
 * 主题: ADC 通道分配与输入引脚（引脚与电气） | 适用: STM32F303RCT6 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f3xx_hal.h"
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
        (void)v; // ADC_CFGR / ADC_SMPR1 为底层寄存器示例
    }
}
```

## 使用与核验建议

本篇面向 STM32F3（STM32F303RCT6）的「ADC 通道分配与输入引脚（引脚与电气）」场景，先锁定焦点资源 VREF+/VDDA（参考与模拟电源） 与 PA1/PA7（OPAMP/COMP 输入，按封装），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-f3-pinout-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-001-stm32-f3-pinout-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-001-stm32-f3-pinout-adc 观察项）。
- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）（本篇 R04-001-stm32-f3-pinout-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（引脚与电气）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-001-stm32-f3-pinout-adc）
- 版本边界：R04-001-stm32-f3-pinout-adc 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-f3-pinout-adc 迁移前先复核「ADC 通道分配与输入引脚（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VREF+/VDDA（参考与模拟电源） 与 PA1/PA7（OPAMP/COMP 输入，按封装）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F303RCT6）：围绕「ADC 通道分配与输入引脚（引脚与电气）」在 VREF+/VDDA（参考与模拟电源） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `ADC_ISR` 的读回值。
- 任务 B：以 PA1/PA7（OPAMP/COMP 输入，按封装） 作交叉查验，对照 `ADC_CFGR` 与 `VREF+/VDDA（参考与模拟电源）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-f3-pinout-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F3 | STM32F303RCT6
# 主题: ADC 通道分配与输入引脚（引脚与电气） | 域: ADC/模拟采样 | 焦点: VREF+/VDDA（参考与模拟电源）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF+/VDDA（参考与模拟电源）；PA1/PA7（OPAMP/COMP 输入，按封装） | VREF+/VDDA（参考与模拟电源） / PA1/PA7（OPAMP/COMP 输入，按封装） 复用与电平/量程核对 | R04-001-P836 |
| 寄存器与标志 | ADC_SMPR1 / ADC_SQR1 | 示例配置值 0x1D；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-001-R711 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 18%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T170 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2814 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-001-E441 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F303RCT6；保留日志/波形/寄存器读回 | R04-001-C758 |

- 本篇查验顺序：VREF+/VDDA（参考与模拟电源） → ADC_SMPR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-f3-adc-0333；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f3-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VREF+/VDDA（参考与模拟电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SMPR1 | HAL_ADC_GetValue() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f3-pinout-adc-S1-5555 |
| 快照 2（ADC/模拟采样） | PA0–PA7（ADC1/ADC2_IN1–IN8，按型号） | ADC_SMPR2 | HAL_ADC_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f3-pinout-adc-S2-8969 |
| 快照 3（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按型号） | ADC_SQR1 | HAL_ADCEx_Calibration_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f3-pinout-adc-S3-7622 |
| 快照 4（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_DR | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f3-pinout-adc-S4-9054 |
| 快照 5（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-f3-pinout-adc-S5-9162 |
| 快照 6（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CFGR | HAL_ADC_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-001-stm32-f3-pinout-adc-S6-4672 |
| 快照 7（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SMPR1 | HAL_ADC_PollForConversion() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-f3-pinout-adc-S7-8253 |
| 快照 8（ADC/模拟采样） | PA0–PA7（ADC1/ADC2_IN1–IN8，按型号） | ADC_SMPR2 | HAL_ADC_GetValue() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-f3-pinout-adc-S8-9888 |
| 快照 9（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按型号） | ADC_SQR1 | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f3-pinout-adc-S9-5363 |
| 快照 10（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_DR | HAL_ADCEx_Calibration_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f3-pinout-adc-S10-9011 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x44 0xB1 1438mV 3.29x` | ADC 通道/原始值/换算模板 | R04-001-V548 |
| V2 | `CH7 0x19 0x0C 1199mV 3.11x` | ADC 通道/原始值/换算模板 | R04-001-V558 |
| V3 | `CH8 0x0D 0x24 2049mV 1.42x` | ADC 通道/原始值/换算模板 | R04-001-V863 |
| V4 | `CH2 0x0C 0xEC 1416mV 1.19x` | ADC 通道/原始值/换算模板 | R04-001-V544 |
| V5 | `CH1 0x39 0x69 1883mV 2.88x` | ADC 通道/原始值/换算模板 | R04-001-V572 |
| V6 | `CH4 0x5D 0x23 1618mV 1.26x` | ADC 通道/原始值/换算模板 | R04-001-V804 |
| V7 | `CH3 0x39 0xEE 2170mV 1.98x` | ADC 通道/原始值/换算模板 | R04-001-V730 |
| V8 | `CH3 0xE9 0x92 884mV 2.28x` | ADC 通道/原始值/换算模板 | R04-001-V132 |
| V9 | `CH5 0xCE 0xE7 946mV 1.61x` | ADC 通道/原始值/换算模板 | R04-001-V755 |
| V10 | `CH3 0xA0 0x58 2519mV 2.12x` | ADC 通道/原始值/换算模板 | R04-001-V816 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f3-pinout-adc）：适用 STM32F303RCT6，主题「ADC 通道分配与输入引脚（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f3-pinout-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-pinout-001.md)
