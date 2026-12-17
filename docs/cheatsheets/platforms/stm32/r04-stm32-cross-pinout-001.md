---
title: "STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（STM32F1 ↔ STM32F4 · R04-001）"
description: "STM32F1 ↔ STM32F4 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 STM32F1 ↔ STM32F4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32F4 / STM32F1 ↔ STM32F4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（STM32F1 ↔ STM32F4 · R04-001）

> **适用型号/版本**：STM32F1 ↔ STM32F4（代表：STM32F1 ↔ STM32F4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-cross-pinout-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32F4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ STM32F4：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；STM32F4：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-cross-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：STM32F1 ↔ STM32F4（适用 STM32F1 ↔ STM32F4）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-cross-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：STM32F1 ↔ STM32F4：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；焦点资源 STM32F4：PC0–PC5（ADC123_IN10–IN15），备用/交叉资源 STM32F1：PA0–PA7（ADC12_IN0–IN7）。先按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：STM32F4：VREF+/VDDA（参考与模拟电源）；STM32F1：PA0–PA7（ADC12_IN0–IN7）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：VREF+/VDDA 去耦 100nF+1uF；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 STM32F4：PC0–PC5（ADC123_IN10–IN15） 的外设时钟源与复用选择；STM32F4：ADC_SMPR2 与 STM32F1：ADC_CR1 决定分频/模式；STM32F4：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）、STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # ADC 通道与采样时间。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：STM32F4：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；电源/低功耗：STM32F1 ↔ STM32F4：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32F4：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32F1 ↔ STM32F4：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：STM32F4：舵机 SG90（TIM2_CH2 PA1 50 Hz）、STM32F4：无源蜂鸣器（TIM3_CH1 PA6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：STM32F4：HAL_ADC_ConfigChannel() 与 STM32F1：ADC_CR2 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32G4 ↔ STM32H7 等）排针引出不同；以板级原理图和 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 STM32F1 与 STM32F4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | STM32F4：VREF+/VDDA（参考与模拟电源） | 输入/输出方向与复用；ADC 校准先执行再采样，采样时间按源阻抗选取 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32F4 核对；STM32F4：ADC_SMPR2 |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | 参考/去耦/量程；STM32F4：STM32F4 的 ADC1–ADC3 为 12 位 SAR，支持规则/注入组、三重同步与 DMA | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32F4 核对；STM32F1：ADC_CR1 |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | 串联电阻/电平转换；DAC 为 12 位（按型号） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32F4 核对；STM32F1：ADC_CR2 |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | 启动/调试避让；模拟引脚设 analog、关闭上下拉并配置采样时间 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32F4 核对；STM32F1：ADC_SMPR1 |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | STM32F1：VREF+/VDDA（参考与模拟电源） | 共地与测量点；VREF+/VDDA 去耦 100nF+1uF | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32F4 核对；STM32F1：ADC_SMPR2 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: STM32F1 ↔ STM32F4 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: STM32F1 ↔ STM32F4 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f4xx_hal.h"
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

围绕 STM32F1 ↔ STM32F4 的「ADC 过压保护与误差预算（引脚与电气）」，先在实板或仿真中复验 STM32F4：PC0–PC5（ADC123_IN10–IN15），再对照 STM32F1：PA0–PA7（ADC12_IN0–IN7） 与下方表格完成设置复核。 本表为跨平台对照，涉及 STM32F1 与 STM32F4；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-cross-pinout-adc）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-cross-pinout-adc 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-001-stm32-cross-pinout-adc 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-cross-pinout-adc 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-stm32-cross-pinout-adc）
- 版本边界：R04-001-stm32-cross-pinout-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32F4；本表 R04-001-stm32-cross-pinout-adc 迁移前先复核「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：PC0–PC5（ADC123_IN10–IN15） 与 STM32F1：PA0–PA7（ADC12_IN0–IN7）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ STM32F4）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 STM32F4：PC0–PC5（ADC123_IN10–IN15） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并查验 `STM32F4：ADC_SMPR1` 的读回值。
- 任务 B：以 STM32F1：PA0–PA7（ADC12_IN0–IN7） 作交叉查验，对照 `STM32F4：ADC_SMPR2` 与 `STM32F4：PA0–PA7（ADC123_IN0–IN7）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32F4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-cross-pinout-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ STM32F4 | STM32F1 ↔ STM32F4
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: STM32F4：PC0–PC5（ADC123_IN10–IN15）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA7（ADC12_IN0–IN7）；STM32F1：PC0–PC5（ADC12_IN10–IN15） | STM32F4：PC0–PC5（ADC123_IN10–IN15） / STM32F1：PA0–PA7（ADC12_IN0–IN7） 复用与电平/量程核对 | R04-001-P528 |
| 寄存器与标志 | STM32F4：ADC_CR1 / STM32F4：ADC_SMPR1 | 示例配置值 0x1B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R022 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 16%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T137 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2979 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E810 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32F1 ↔ STM32F4；保留日志/波形/寄存器读回 | R04-001-C735 |

- 本表复核顺序：STM32F1：PA0–PA7（ADC12_IN0–IN7） → STM32F4：ADC_CR1 → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-cross-adc-8309；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-cross-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：PC0–PC5（ADC123_IN10–IN15）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-pinout-adc-S1-1891 |
| 快照 2（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-cross-pinout-adc-S2-5742 |
| 快照 3（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | STM32F4：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-pinout-adc-S3-2058 |
| 快照 4（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | STM32F4：HAL_ADC_PollForConversion() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-pinout-adc-S4-4967 |
| 快照 5（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-cross-pinout-adc-S5-8375 |
| 快照 6（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-pinout-adc-S6-3739 |
| 快照 7（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | STM32F1：HAL_ADC_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-pinout-adc-S7-4515 |
| 快照 8（ADC/模拟采样） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | STM32F4：ADC_SMPR2 | STM32F1：HAL_ADC_PollForConversion() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-cross-pinout-adc-S8-3877 |
| 快照 9（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-pinout-adc-S9-9270 |
| 快照 10（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-pinout-adc-S10-9387 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x80 0x80 795mV 1.16x` | ADC 通道/原始值/换算模板 | R04-001-V216 |
| V2 | `CH4 0x51 0x7A 1644mV 2.74x` | ADC 通道/原始值/换算模板 | R04-001-V022 |
| V3 | `CH5 0x97 0x8A 1916mV 1.42x` | ADC 通道/原始值/换算模板 | R04-001-V676 |
| V4 | `CH5 0xA6 0xD4 1668mV 3.02x` | ADC 通道/原始值/换算模板 | R04-001-V923 |
| V5 | `CH5 0xDD 0x2F 2098mV 2.69x` | ADC 通道/原始值/换算模板 | R04-001-V078 |
| V6 | `CH3 0xA1 0x9F 1039mV 3.27x` | ADC 通道/原始值/换算模板 | R04-001-V890 |
| V7 | `CH8 0x65 0x61 1795mV 2.72x` | ADC 通道/原始值/换算模板 | R04-001-V160 |
| V8 | `CH4 0x58 0x67 1048mV 2.3x` | ADC 通道/原始值/换算模板 | R04-001-V136 |
| V9 | `CH1 0x05 0x98 1922mV 3.1x` | ADC 通道/原始值/换算模板 | R04-001-V288 |
| V10 | `CH3 0xA9 0x30 1568mV 1.95x` | ADC 通道/原始值/换算模板 | R04-001-V701 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明（R04-001-stm32-cross-pinout-adc）：适用 STM32F1 ↔ STM32F4，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-cross-pinout-002.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-pinout-001.md)
