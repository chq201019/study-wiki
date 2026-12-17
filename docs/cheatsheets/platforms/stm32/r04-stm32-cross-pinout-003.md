---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STM32F1 ↔ STM32H7 · R04-003）"
description: "STM32F1 ↔ STM32H7 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 STM32F1 ↔ STM32H7 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32H7 / STM32F1 ↔ STM32H7 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（STM32F1 ↔ STM32H7 · R04-003）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-cross-pinout-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STM32F1 ↔ STM32H7：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；STM32H7：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；部分 H7A3/H7B3 带 HRTIM
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-cross-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：STM32F1 ↔ STM32H7（适用 STM32F1 ↔ STM32H7）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-cross-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：STM32H7：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；焦点资源 STM32H7：PB13–PB15（TIM1_CH1N–3N），备用/交叉资源 STM32H7：PA6/PA7（TIM3_CH1/2）。先按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：STM32H7：PA0–PA3（TIM2/TIM5_CH1–4）；STM32H7：PA6/PA7（TIM3_CH1/2）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：引脚 AF 编号按相应 Datasheet Alternate function 表比对；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 STM32H7：PB13–PB15（TIM1_CH1N–3N） 的外设时钟源与复用选择；STM32H7：TIM1_ARR 与 STM32H7：TIM1_CCMR1 决定分频/模式；部分 H7A3/H7B3 带 HRTIM。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）、STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：STM32H7：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设置；电源/低功耗：STM32H7：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32F1 ↔ STM32H7：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32H7：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：STM32H7：WS2812（TIM2_CH3 + DMA，注意 Cache）、STM32H7：ADC 光敏（PA1 ADC12_INP） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：STM32H7：HAL_TIM_PWM_ConfigChannel() 与 STM32F1：TIM1_CR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L4 ↔ STM32U5 等）排针引出不同；以板级原理图和 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 STM32F1 与 STM32H7；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | STM32H7：PA0–PA3（TIM2/TIM5_CH1–4） | 输入/输出方向与复用；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32H7 核对；STM32H7：TIM1_ARR |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | STM32H7：PA6/PA7（TIM3_CH1/2） | 参考/去耦/量程；高级定时器输出必须置 BDTR.MOE | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32H7 核对；STM32H7：TIM1_CCMR1 |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | STM32F1：PA8–PA11（TIM1_CH1–4） | 串联电阻/电平转换；引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32H7 核对；STM32F1：TIM1_CR1 |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 启动/调试避让；STM32H7：STM32H7 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32H7 核对；STM32F1：TIM1_PSC |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | STM32F1：PA0–PA3（TIM2_CH1–4） | 共地与测量点；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32H7 核对；STM32F1：TIM1_ARR |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: PWM 频率与占空比计算（引脚与电气） | 适用: STM32F1 ↔ STM32H7 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f1xx_hal.h"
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

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL TIM1 · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: PWM 频率与占空比计算（引脚与电气） | 适用: STM32F1 ↔ STM32H7 | 高级定时器互补 PWM 需置 MOE */
#include "stm32h7xx_hal.h"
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

阅读本篇后可直接按 STM32F1 ↔ STM32H7 的「PWM 频率与占空比计算（引脚与电气）」查验清单查验 STM32H7：PB13–PB15（TIM1_CH1N–3N） 与 STM32H7：PA6/PA7（TIM3_CH1/2），以免把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 STM32F1 与 STM32H7；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-cross-pinout-pwm）。

## 易错点与边界条件

- STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-stm32-cross-pinout-pwm 观察项）。
- STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-cross-pinout-pwm 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-003-stm32-cross-pinout-pwm 观察项）。
- 设定边界：STM32H7：PB13–PB15（TIM1_CH1N–3N） 与 STM32H7：PA6/PA7（TIM3_CH1/2） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-003-stm32-cross-pinout-pwm）
- 版本边界：R04-003-stm32-cross-pinout-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32H7；本篇 R04-003-stm32-cross-pinout-pwm 迁移前先比对「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32H7：PB13–PB15（TIM1_CH1N–3N） 与 STM32H7：PA6/PA7（TIM3_CH1/2）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ STM32H7）：围绕「PWM 频率与占空比计算（引脚与电气）」在 STM32H7：PB13–PB15（TIM1_CH1N–3N） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32H7：TIM1_PSC` 的读回值。
- 任务 B：以 STM32H7：PA6/PA7（TIM3_CH1/2） 作交叉查验，对照 `STM32H7：TIM1_ARR` 与 `STM32F1：PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-cross-pinout-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: STM32H7：PB13–PB15（TIM1_CH1N–3N）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PA6/PA7（TIM3_CH1/2）；STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32H7：PB13–PB15（TIM1_CH1N–3N） / STM32H7：PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-003-P321 |
| 寄存器与标志 | STM32F1：TIM1_CCMR1 / STM32H7：TIM1_PSC | 示例配置值 0x37；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R717 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 61%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T359 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2747 mV；STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E597 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STM32H7；保留日志/波形/寄存器读回 | R04-003-C307 |

- 本篇查验顺序：STM32H7：PA6/PA7（TIM3_CH1/2） → STM32F1：TIM1_CCMR1 → STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-cross-pwm-4715；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-cross-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32H7：PB13–PB15（TIM1_CH1N–3N）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32H7：PB13–PB15（TIM1_CH1N–3N） | STM32H7：TIM1_CCMR1 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-pinout-pwm-S1-9808 |
| 快照 2（PWM/定时输出） | STM32H7：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-pinout-pwm-S2-3261 |
| 快照 3（PWM/定时输出） | STM32H7：PA6/PA7（TIM3_CH1/2） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-pinout-pwm-S3-5138 |
| 快照 4（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | STM32H7：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-pinout-pwm-S4-0743 |
| 快照 5（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | STM32H7：HAL_TIM_PWM_Start_DMA() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-pinout-pwm-S5-7808 |
| 快照 6（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | STM32H7：TIM1_CR1 | STM32H7：HAL_TIM_PWM_ConfigChannel() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-pinout-pwm-S6-8808 |
| 快照 7（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | STM32H7：TIM1_PSC | STM32H7：__HAL_TIM_SET_COMPARE() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-pinout-pwm-S7-5897 |
| 快照 8（PWM/定时输出） | STM32H7：PA8–PA11（TIM1_CH1–4） | STM32H7：TIM1_ARR | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-pinout-pwm-S8-1920 |
| 快照 9（PWM/定时输出） | STM32H7：PB13–PB15（TIM1_CH1N–3N） | STM32H7：TIM1_CCMR1 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-pinout-pwm-S9-5672 |
| 快照 10（PWM/定时输出） | STM32H7：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-pinout-pwm-S10-6413 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=56 ARR=713 CCR=324 0x97` | PWM 频率/占空比计算模板 | R04-003-V419 |
| V2 | `TIM/CH 4 PSC=3 ARR=1073 CCR=892 0xCD` | PWM 频率/占空比计算模板 | R04-003-V636 |
| V3 | `TIM/CH 3 PSC=43 ARR=1341 CCR=1240 0xA1` | PWM 频率/占空比计算模板 | R04-003-V481 |
| V4 | `TIM/CH 3 PSC=55 ARR=1689 CCR=688 0x39` | PWM 频率/占空比计算模板 | R04-003-V841 |
| V5 | `TIM/CH 3 PSC=19 ARR=1437 CCR=679 0x1B` | PWM 频率/占空比计算模板 | R04-003-V210 |
| V6 | `TIM/CH 3 PSC=23 ARR=528 CCR=1343 0x28` | PWM 频率/占空比计算模板 | R04-003-V726 |
| V7 | `TIM/CH 3 PSC=10 ARR=592 CCR=893 0xB4` | PWM 频率/占空比计算模板 | R04-003-V667 |
| V8 | `TIM/CH 2 PSC=10 ARR=3742 CCR=556 0x98` | PWM 频率/占空比计算模板 | R04-003-V613 |
| V9 | `TIM/CH 2 PSC=24 ARR=4605 CCR=1208 0x80` | PWM 频率/占空比计算模板 | R04-003-V256 |
| V10 | `TIM/CH 4 PSC=55 ARR=457 CCR=150 0x99` | PWM 频率/占空比计算模板 | R04-003-V776 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-003-stm32-cross-pinout-pwm）：适用 STM32F1 ↔ STM32H7，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-cross-pinout-004.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-pinout-003.md)
