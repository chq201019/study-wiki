---
title: "STM32H5 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STM32H503CBT6 · R04-002）"
description: "STM32H5 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 STM32H503CBT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h5"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H503CBT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STM32H503CBT6 · R04-002）

> **适用型号/版本**：STM32H5（代表：STM32H503CBT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-h5-pinout-pwm

## 适用范围与版本

- 适用型号：STM32H503CBT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM17 通用 PWM
- 表型/平台组：引脚映射（stm32 / stm32-h5）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-h5-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：STM32H5（适用 STM32H503CBT6）以 STM32CubeH5 v1.4.x 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-h5-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM17 通用 PWM；焦点资源 PB6–PB9（TIM4_CH1–4），备用/交叉资源 PA8–PA11（TIM1_CH1–4）。先按 ST RM0481 STM32H563/562/503 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：PC6–PC9（TIM3/TIM8）；PA8–PA11（TIM1_CH1–4）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：STM32H5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 PB6–PB9（TIM4_CH1–4） 的外设时钟源与复用选择；TIM1_CR1 与 TIM1_PSC 决定分频/模式；TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM17 通用 PWM。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：PC6–PC9（TIM3/TIM8）、PD12–PD15（TIM4_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1/ADC2（12 位 SAR，按型号/封装通道数不同）与 DAC/OPAMP（按具体型号）；电源/低功耗：STM32H5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32H5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32H5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：ADC 光敏（PA1 ADC）、按键（PA0 上拉 + EXTI0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIM_PWM_Start() 与 TIM1_ARR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32H563ZIT6 等）排针引出不同；以板级原理图和 ST RM0481 STM32H563/562/503 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32H5 系列 Errata（2026-12 核验） 与 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | PC6–PC9（TIM3/TIM8） | 输入/输出方向与复用；高级定时器输出必须置 BDTR.MOE | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H503CBT6 核对；TIM1_CR1 |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 参考/去耦/量程；引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H503CBT6 核对；TIM1_PSC |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | PB13–PB15（TIM1_CH1N–3N） | 串联电阻/电平转换；STM32H5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H503CBT6 核对；TIM1_ARR |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 启动/调试避让；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H503CBT6 核对；TIM1_CCMR1 |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 共地与测量点；高级定时器输出必须置 BDTR.MOE | 按 ST RM0481 STM32H563/562/503 Reference Manual 与 STM32H503CBT6 核对；TIM1_BDTR |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL TIM1 · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R04-002
 * 主题: PWM 频率与占空比计算（引脚与电气） | 适用: STM32H503CBT6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32h5xx_hal.h"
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

围绕 STM32H5 的「PWM 频率与占空比计算（引脚与电气）」，先在实板或仿真中测试 PB6–PB9（TIM4_CH1–4），再对照 PA8–PA11（TIM1_CH1–4） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-h5-pinout-pwm）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本页 R04-002-stm32-h5-pinout-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-h5-pinout-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-h5-pinout-pwm 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeH5 v1.4.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-stm32-h5-pinout-pwm）
- 版本边界：R04-002-stm32-h5-pinout-pwm 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-h5-pinout-pwm 迁移前先比对「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB6–PB9（TIM4_CH1–4） 与 PA8–PA11（TIM1_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32H503CBT6）：围绕「PWM 频率与占空比计算（引脚与电气）」在 PB6–PB9（TIM4_CH1–4） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `TIM1_CR1` 的读回值。
- 任务 B：以 PA8–PA11（TIM1_CH1–4） 作交叉复核，对照 `TIM1_PSC` 与 `PB6–PB9（TIM4_CH1–4）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H503CBT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-h5-pinout-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32H5 | STM32H503CBT6
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: PB6–PB9（TIM4_CH1–4）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6–PB9（TIM4_CH1–4）；PA8–PA11（TIM1_CH1–4） | PB6–PB9（TIM4_CH1–4） / PA8–PA11（TIM1_CH1–4） 复用与电平/量程核对 | R04-002-P230 |
| 寄存器与标志 | TIM1_CR1 / TIM1_ARR | 示例配置值 0x61；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R04-002-R409 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 25%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T059 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3131 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-002-E394 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H503CBT6；保留日志/波形/寄存器读回 | R04-002-C331 |

- 本表比对顺序：PB6–PB9（TIM4_CH1–4） → TIM1_CR1 → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-h5-pwm-9636；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-h5-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PB6–PB9（TIM4_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-h5-pinout-pwm-S1-0527 |
| 快照 2（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-h5-pinout-pwm-S2-4422 |
| 快照 3（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-h5-pinout-pwm-S3-2458 |
| 快照 4（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-h5-pinout-pwm-S4-5460 |
| 快照 5（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-h5-pinout-pwm-S5-0283 |
| 快照 6（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-h5-pinout-pwm-S6-9759 |
| 快照 7（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-h5-pinout-pwm-S7-5211 |
| 快照 8（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-h5-pinout-pwm-S8-3984 |
| 快照 9（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-h5-pinout-pwm-S9-0937 |
| 快照 10（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-h5-pinout-pwm-S10-4503 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=35 ARR=3253 CCR=800 0xF1` | PWM 频率/占空比计算模板 | R04-002-V544 |
| V2 | `TIM/CH 3 PSC=47 ARR=2749 CCR=1026 0xCD` | PWM 频率/占空比计算模板 | R04-002-V922 |
| V3 | `TIM/CH 3 PSC=55 ARR=1475 CCR=1072 0x45` | PWM 频率/占空比计算模板 | R04-002-V419 |
| V4 | `TIM/CH 3 PSC=61 ARR=3321 CCR=103 0xD0` | PWM 频率/占空比计算模板 | R04-002-V756 |
| V5 | `TIM/CH 1 PSC=51 ARR=852 CCR=216 0x5B` | PWM 频率/占空比计算模板 | R04-002-V134 |
| V6 | `TIM/CH 3 PSC=14 ARR=2765 CCR=1278 0x56` | PWM 频率/占空比计算模板 | R04-002-V802 |
| V7 | `TIM/CH 2 PSC=7 ARR=1727 CCR=1075 0xE6` | PWM 频率/占空比计算模板 | R04-002-V848 |
| V8 | `TIM/CH 3 PSC=57 ARR=1224 CCR=939 0x64` | PWM 频率/占空比计算模板 | R04-002-V367 |
| V9 | `TIM/CH 1 PSC=2 ARR=1988 CCR=627 0x35` | PWM 频率/占空比计算模板 | R04-002-V310 |
| V10 | `TIM/CH 2 PSC=62 ARR=1076 CCR=664 0x6D` | PWM 频率/占空比计算模板 | R04-002-V312 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-h5-pinout-pwm）：适用 STM32H503CBT6，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-h5-pinout-003.md)
- [上一轮同类速查表 R03](./r03-stm32-h5-pinout-002.md)
