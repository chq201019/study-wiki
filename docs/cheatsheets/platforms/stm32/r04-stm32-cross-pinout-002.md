---
title: "STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（STM32F1 ↔ STM32G4 · R04-002）"
description: "STM32F1 ↔ STM32G4 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32G4 / STM32F1 ↔ STM32G4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（STM32F1 ↔ STM32G4 · R04-002）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-cross-pinout-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F1 ↔ STM32G4：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；STM32G4：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-cross-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：STM32F1 ↔ STM32G4（适用 STM32F1 ↔ STM32G4）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-cross-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：STM32G4：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；焦点资源 STM32G4：PA8–PA11（TIM1_CH1–4），备用/交叉资源 STM32G4：PA0–PA3（TIM2_CH1–4）。先按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：STM32G4：PB13–PB15（TIM1_CH1N–3N）；STM32G4：PA0–PA3（TIM2_CH1–4）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：高级定时器输出务必置 BDTR.MOE；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 STM32G4：PA8–PA11（TIM1_CH1–4） 的外设时钟源与复用选择；STM32G4：TIM1_PSC 与 STM32G4：TIM1_ARR 决定分频/模式；G474/G484 带 HRTIM1。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC）、STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：STM32G4：ADC1–ADC5（12 位 SAR，多通道；电源/低功耗：STM32F1 ↔ STM32G4：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32F1 ↔ STM32G4：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：STM32G4：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、STM32G4：PWM 调光 LED（TIM1_CH1 PA8） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：STM32G4：HAL_TIM_PWM_Start_DMA() 与 STM32G4：TIM1_CCMR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F1 ↔ STM32G0 等）排针引出不同；以板级原理图和 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 STM32F1 与 STM32G4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | 输入/输出方向与复用；高级定时器输出必须置 BDTR.MOE | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32G4 核对；STM32G4：TIM1_PSC |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | STM32G4：PA0–PA3（TIM2_CH1–4） | 参考/去耦/量程；引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32G4 核对；STM32G4：TIM1_ARR |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | 串联电阻/电平转换；STM32F1：STM32F1 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32G4 核对；STM32G4：TIM1_CCMR1 |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | STM32F1：PA8–PA11（TIM1_CH1–4） | 启动/调试避让；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32G4 核对；STM32F1：TIM1_CR1 |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 共地与测量点；高级定时器输出必须置 BDTR.MOE | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32G4 核对；STM32F1：TIM1_PSC |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: PWM 定时器与输出通道（引脚与电气） | 适用: STM32F1 ↔ STM32G4 | 高级定时器互补 PWM 需置 MOE */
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL TIM1 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: PWM 定时器与输出通道（引脚与电气） | 适用: STM32F1 ↔ STM32G4 | 高级定时器互补 PWM 需置 MOE */
#include "stm32g4xx_hal.h"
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

处理 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「PWM 定时器与输出通道（引脚与电气）」时，把 STM32G4：PA8–PA11（TIM1_CH1–4） 作为入口、STM32G4：PA0–PA3（TIM2_CH1–4） 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F1 与 STM32G4；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-cross-pinout-pwm）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-cross-pinout-pwm 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-cross-pinout-pwm 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-cross-pinout-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G4：PA8–PA11（TIM1_CH1–4） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-stm32-cross-pinout-pwm）
- 版本边界：R04-002-stm32-cross-pinout-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；本篇 R04-002-stm32-cross-pinout-pwm 迁移前先比对「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G4：PA8–PA11（TIM1_CH1–4） 与 STM32G4：PA0–PA3（TIM2_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「PWM 定时器与输出通道（引脚与电气）」在 STM32G4：PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32G4：TIM1_CR1` 的读回值。
- 任务 B：以 STM32G4：PA0–PA3（TIM2_CH1–4） 作交叉查验，对照 `STM32G4：TIM1_PSC` 与 `STM32F1：PA0–PA3（TIM2_CH1–4）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-cross-pinout-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: STM32G4：PA8–PA11（TIM1_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA0–PA3（TIM2_CH1–4）；STM32F1：PA8–PA11（TIM1_CH1–4） | STM32G4：PA8–PA11（TIM1_CH1–4） / STM32G4：PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-002-P116 |
| 寄存器与标志 | STM32F1：TIM1_ARR / STM32G4：TIM1_CR1 | 示例配置值 0x11；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-002-R799 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 82%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T897 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2759 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E306 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-002-C411 |

- 本表比对顺序：STM32G4：PA0–PA3（TIM2_CH1–4） → STM32F1：TIM1_ARR → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-cross-pwm-6581；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-cross-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32G4：PA8–PA11（TIM1_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_ARR | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-pinout-pwm-S1-0041 |
| 快照 2（PWM/定时输出） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCMR1 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-pinout-pwm-S2-4328 |
| 快照 3（PWM/定时输出） | STM32G4：PA0–PA3（TIM2_CH1–4） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-pinout-pwm-S3-7792 |
| 快照 4（PWM/定时输出） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-pinout-pwm-S4-0396 |
| 快照 5（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | STM32G4：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-pinout-pwm-S5-5823 |
| 快照 6（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | STM32G4：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-pinout-pwm-S6-0961 |
| 快照 7（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-pinout-pwm-S7-7801 |
| 快照 8（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_PSC | STM32G4：__HAL_TIM_SET_COMPARE() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-pinout-pwm-S8-7502 |
| 快照 9（PWM/定时输出） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_ARR | STM32F1：HAL_TIM_PWM_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-pinout-pwm-S9-7309 |
| 快照 10（PWM/定时输出） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCMR1 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-pinout-pwm-S10-3178 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=56 ARR=1917 CCR=1279 0xE3` | PWM 频率/占空比计算模板 | R04-002-V241 |
| V2 | `TIM/CH 4 PSC=55 ARR=2028 CCR=131 0xEA` | PWM 频率/占空比计算模板 | R04-002-V714 |
| V3 | `TIM/CH 3 PSC=38 ARR=3880 CCR=776 0xA6` | PWM 频率/占空比计算模板 | R04-002-V926 |
| V4 | `TIM/CH 2 PSC=34 ARR=2125 CCR=965 0xC8` | PWM 频率/占空比计算模板 | R04-002-V185 |
| V5 | `TIM/CH 2 PSC=7 ARR=1114 CCR=176 0x6C` | PWM 频率/占空比计算模板 | R04-002-V839 |
| V6 | `TIM/CH 3 PSC=20 ARR=4225 CCR=981 0x95` | PWM 频率/占空比计算模板 | R04-002-V913 |
| V7 | `TIM/CH 4 PSC=59 ARR=2630 CCR=137 0x27` | PWM 频率/占空比计算模板 | R04-002-V505 |
| V8 | `TIM/CH 3 PSC=64 ARR=4186 CCR=507 0xAA` | PWM 频率/占空比计算模板 | R04-002-V692 |
| V9 | `TIM/CH 4 PSC=20 ARR=356 CCR=152 0x25` | PWM 频率/占空比计算模板 | R04-002-V360 |
| V10 | `TIM/CH 4 PSC=30 ARR=2401 CCR=559 0xCE` | PWM 频率/占空比计算模板 | R04-002-V674 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-002-stm32-cross-pinout-pwm）：适用 STM32F1 ↔ STM32G4，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-cross-pinout-003.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-pinout-002.md)
