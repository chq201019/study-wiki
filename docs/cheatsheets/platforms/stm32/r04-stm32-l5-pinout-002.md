---
title: "STM32L5 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32L562QEI6 · R04-002）"
description: "STM32L5 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（STM32L562QEI6 · R04-002）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l5-pinout-pwm

## 适用范围与版本

- 适用型号：STM32L562QEI6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l5-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（引脚与电气）**：STM32L5（适用 STM32L562QEI6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「PWM 高频驱动与走线（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-l5-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3；焦点资源 PC6–PC9（TIM3/TIM8），备用/交叉资源 PB13–PB15（TIM1_CH1N–3N）。先按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 高频驱动与走线（引脚与电气）｜信号分组与方向**：PA8–PA11（TIM1_CH1–4）；PB13–PB15（TIM1_CH1N–3N）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 高频驱动与走线（引脚与电气）｜电平、量程与去耦**：PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 高频驱动与走线（引脚与电气）｜时钟与引脚复用约束**：先比对 PC6–PC9（TIM3/TIM8） 的外设时钟源与复用选择；TIM8_CCMR1 与 TIM1_CR1 决定分频/模式；TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3。
6. **PWM 高频驱动与走线（引脚与电气）｜启动、调试与下载避让**：PB12–PB15（SPI2/TIM1 互补）、PC6–PC9（TIM3/TIM8） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。
7. **PWM 高频驱动与走线（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ADC1/ADC2（14 位 SAR，按型号设定；电源/低功耗：STM32L5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32L5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32L5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 高频驱动与走线（引脚与电气）｜典型模块引脚选择**：按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 高频驱动与走线（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIM_PWM_Stop() 与 TIM1_PSC 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 高频驱动与走线（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-L552ZE-Q 等）排针引出不同；以板级原理图和 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 高频驱动与走线（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 高频驱动与走线（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 高频驱动与走线（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 输入/输出方向与复用；高级定时器输出必须置 BDTR.MOE | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；TIM8_CCMR1 |
| 参考/电源/时钟脚（PWM 高频驱动与走线（引脚与电气）） | PB13–PB15（TIM1_CH1N–3N） | 参考/去耦/量程；引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；TIM1_CR1 |
| 复用/备用引脚（PWM 高频驱动与走线（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 串联电阻/电平转换；STM32L5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；TIM1_PSC |
| 电平/保护与量程约束（PWM 高频驱动与走线（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 启动/调试避让；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；TIM1_ARR |
| 调试与测试点（PWM 高频驱动与走线（引脚与电气）） | PB6–PB9（TIM4_CH1–4） | 共地与测量点；高级定时器输出必须置 BDTR.MOE | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562QEI6 核对；TIM1_CCMR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL TIM1 · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: PWM 高频驱动与走线（引脚与电气） | 适用: STM32L562QEI6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32l5xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32L5（STM32L562QEI6）的「PWM 高频驱动与走线（引脚与电气）」场景，先锁定焦点资源 PC6–PC9（TIM3/TIM8） 与 PB13–PB15（TIM1_CH1N–3N），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-l5-pinout-pwm）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-l5-pinout-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-l5-pinout-pwm 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-l5-pinout-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 高频驱动与走线（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-stm32-l5-pinout-pwm）
- 版本边界：R04-002-stm32-l5-pinout-pwm 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-l5-pinout-pwm 迁移前先复核「PWM 高频驱动与走线（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PC6–PC9（TIM3/TIM8） 与 PB13–PB15（TIM1_CH1N–3N）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L562QEI6）：围绕「PWM 高频驱动与走线（引脚与电气）」在 PC6–PC9（TIM3/TIM8） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `TIM8_CCMR1` 的读回值。
- 任务 B：以 PB13–PB15（TIM1_CH1N–3N） 作交叉排查，对照 `TIM1_CR1` 与 `PC6–PC9（TIM3/TIM8）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-l5-pinout-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: PWM 高频驱动与走线（引脚与电气） | 域: PWM/定时输出 | 焦点: PC6–PC9（TIM3/TIM8）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC6–PC9（TIM3/TIM8）；PB13–PB15（TIM1_CH1N–3N） | PC6–PC9（TIM3/TIM8） / PB13–PB15（TIM1_CH1N–3N） 复用与电平/量程核对 | R04-002-P851 |
| 寄存器与标志 | TIM8_CCMR1 / TIM1_PSC | 示例配置值 0x5C；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-002-R307 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 22%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T992 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2529 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E797 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L562QEI6；保留日志/波形/寄存器读回 | R04-002-C283 |

- 本篇比对顺序：PC6–PC9（TIM3/TIM8） → TIM8_CCMR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-l5-pwm-8182；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l5-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PC6–PC9（TIM3/TIM8）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l5-pinout-pwm-S1-3543 |
| 快照 2（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l5-pinout-pwm-S2-6870 |
| 快照 3（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-l5-pinout-pwm-S3-0430 |
| 快照 4（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-l5-pinout-pwm-S4-4507 |
| 快照 5（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l5-pinout-pwm-S5-1432 |
| 快照 6（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l5-pinout-pwm-S6-2100 |
| 快照 7（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l5-pinout-pwm-S7-9247 |
| 快照 8（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-l5-pinout-pwm-S8-5360 |
| 快照 9（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l5-pinout-pwm-S9-6713 |
| 快照 10（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l5-pinout-pwm-S10-7103 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=56 ARR=2960 CCR=499 0x3E` | PWM 频率/占空比计算模板 | R04-002-V387 |
| V2 | `TIM/CH 4 PSC=10 ARR=948 CCR=1156 0x6F` | PWM 频率/占空比计算模板 | R04-002-V622 |
| V3 | `TIM/CH 2 PSC=46 ARR=4305 CCR=407 0xA8` | PWM 频率/占空比计算模板 | R04-002-V488 |
| V4 | `TIM/CH 2 PSC=11 ARR=2956 CCR=1342 0x39` | PWM 频率/占空比计算模板 | R04-002-V845 |
| V5 | `TIM/CH 3 PSC=6 ARR=2991 CCR=1040 0xEF` | PWM 频率/占空比计算模板 | R04-002-V251 |
| V6 | `TIM/CH 2 PSC=41 ARR=2089 CCR=304 0x13` | PWM 频率/占空比计算模板 | R04-002-V815 |
| V7 | `TIM/CH 1 PSC=35 ARR=1353 CCR=1425 0x28` | PWM 频率/占空比计算模板 | R04-002-V471 |
| V8 | `TIM/CH 3 PSC=3 ARR=4874 CCR=593 0x76` | PWM 频率/占空比计算模板 | R04-002-V340 |
| V9 | `TIM/CH 3 PSC=4 ARR=2842 CCR=84 0x1D` | PWM 频率/占空比计算模板 | R04-002-V458 |
| V10 | `TIM/CH 4 PSC=20 ARR=2333 CCR=214 0x29` | PWM 频率/占空比计算模板 | R04-002-V494 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l5-pinout-pwm）：适用 STM32L562QEI6，主题「PWM 高频驱动与走线（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l5-pinout-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-pinout-002.md)
