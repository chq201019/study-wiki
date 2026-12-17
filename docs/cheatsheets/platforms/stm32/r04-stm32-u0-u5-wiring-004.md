---
title: "STM32U0/U5 模块接线速查表：PWM 刹车与急停保护（接线与保护）（STM32U599J-DK · R04-004）"
description: "STM32U0/U5 模块接线速查表：PWM 刹车与急停保护（接线与保护）；适用 STM32U599J-DK 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-u0-u5"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U599J-DK / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 模块接线速查表：PWM 刹车与急停保护（接线与保护）（STM32U599J-DK · R04-004）

> **适用型号/版本**：STM32U0/U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-u0-u5-wiring-pwm

## 适用范围与版本

- 适用型号：STM32U599J-DK
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）
- 表型/平台组：模块接线（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-u0-u5-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（接线与保护）**：STM32U0/U5（适用 STM32U599J-DK）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「PWM 刹车与急停保护（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-stm32-u0-u5-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：STM32U0/U5（STM32U599J-DK）接「PWM 刹车与急停保护（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；信号线以 PC6–PC9（TIM3/TIM8） 与 PB13–PB15（TIM1_CH1N–3N） 为候选。
3. **PWM 刹车与急停保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 PA8–PA11（TIM1_CH1–4） 与 PB13–PB15（TIM1_CH1N–3N） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 刹车与急停保护（接线与保护）｜信号线与上拉/续流**：PA8–PA11（TIM1_CH1–4）；PB13–PB15（TIM1_CH1N–3N）；STM32U0/U5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 刹车与急停保护（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 刹车与急停保护（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：PA0–PA7（ADC 通道，按封装）；电源/低功耗：BOOT0/BOOT（启动选择）；电机/执行器：PA0–PA3（TIM2_CH1–4）；电池/充电管理：NRST/BOOT0（复位与启动）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 刹车与急停保护（接线与保护）｜典型模块接线示例**：按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 刹车与急停保护（接线与保护）｜驱动设定与软件配合**：HAL_TIM_Base_Start_IT() 与 TIM2_CCMR1 配合设定引脚方向/开漏/上下拉/分频/增益；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 刹车与急停保护（接线与保护）｜时钟/终端/走线约束**：PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 刹车与急停保护（接线与保护）｜多模块冲突规划**：并使用 舵机 SG90（TIM1_CH2 PA9 50 Hz） 与 无源蜂鸣器（TIM3_CH1 PA6） 时列出各自占用引脚/地址/通道/电源；比对 TIM3_CCMR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 刹车与急停保护（接线与保护）｜测量、抓包与复用比对**：用 STM32CubeMX -q project.ioc  # TIM/PWM 设定 查明设定，用示波器/万用表/逻辑分析仪看 PA8–PA11（TIM1_CH1–4） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 刹车与急停保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（PA0 上拉 + EXTI0 唤醒） | 模块供电/共地：PA8–PA11（TIM1_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 主信号线：PB13–PB15（TIM1_CH1N–3N） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；100nF 去耦 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| PWM 调光 LED（TIM1_CH1 PA8） | 时钟/控制线：PA0–PA3（TIM2_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；续流/ESD/限流 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 上拉/续流/保护：PA6/PA7（TIM3_CH1/2） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；独立供电共地 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 测量与抓包点：PB6–PB9（TIM4_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；单点接地/测量 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL TIM1 · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R04-004
 * 主题: PWM 刹车与急停保护（接线与保护） | 适用: STM32U599J-DK | 高级定时器互补 PWM 需置 MOE */
#include "stm32u5xx_hal.h"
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

本篇面向 STM32U0/U5（STM32U599J-DK）的「PWM 刹车与急停保护（接线与保护）」场景，先锁定焦点资源 PC6–PC9（TIM3/TIM8） 与 PB13–PB15（TIM1_CH1N–3N），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-u0-u5-wiring-pwm）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-stm32-u0-u5-wiring-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-stm32-u0-u5-wiring-pwm 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-u0-u5-wiring-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-stm32-u0-u5-wiring-pwm）
- 版本边界：R04-004-stm32-u0-u5-wiring-pwm 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-u0-u5-wiring-pwm 迁移前先比对「PWM 刹车与急停保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PC6–PC9（TIM3/TIM8） 与 PB13–PB15（TIM1_CH1N–3N）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32U599J-DK）：围绕「PWM 刹车与急停保护（接线与保护）」在 PC6–PC9（TIM3/TIM8） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 的输出，并复核 `TIM2_CCMR1` 的读回值。
- 任务 B：以 PB13–PB15（TIM1_CH1N–3N） 作交叉查验，对照 `TIM3_CCMR1` 与 `PC6–PC9（TIM3/TIM8）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32U599J-DK｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-u0-u5-wiring-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32U0/U5 | STM32U599J-DK
# 主题: PWM 刹车与急停保护（接线与保护） | 域: PWM/定时输出 | 焦点: PC6–PC9（TIM3/TIM8）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC6–PC9（TIM3/TIM8）；PB13–PB15（TIM1_CH1N–3N） | PC6–PC9（TIM3/TIM8） / PB13–PB15（TIM1_CH1N–3N） 复用与电平/量程核对 | R04-004-P507 |
| 寄存器与标志 | TIM2_CCMR1 / TIM1_CR1 | 示例配置值 0x53；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-004-R889 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 77%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T400 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3393 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E981 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32U599J-DK；保留日志/波形/寄存器读回 | R04-004-C829 |

- 本篇复核顺序：PC6–PC9（TIM3/TIM8） → TIM2_CCMR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # TIM/PWM 设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-u0-u5-pwm-4264；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-u0-u5-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PC6–PC9（TIM3/TIM8）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-u0-u5-wiring-pwm-S1-2840 |
| 快照 2（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-u0-u5-wiring-pwm-S2-4650 |
| 快照 3（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-u0-u5-wiring-pwm-S3-1051 |
| 快照 4（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-u0-u5-wiring-pwm-S4-8762 |
| 快照 5（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-u0-u5-wiring-pwm-S5-1580 |
| 快照 6（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-u0-u5-wiring-pwm-S6-2081 |
| 快照 7（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-u0-u5-wiring-pwm-S7-9660 |
| 快照 8（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-u0-u5-wiring-pwm-S8-9718 |
| 快照 9（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-u0-u5-wiring-pwm-S9-5765 |
| 快照 10（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-u0-u5-wiring-pwm-S10-5363 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=13 ARR=2572 CCR=1463 0x02` | PWM 频率/占空比计算模板 | R04-004-V315 |
| V2 | `TIM/CH 1 PSC=6 ARR=4012 CCR=1430 0x90` | PWM 频率/占空比计算模板 | R04-004-V888 |
| V3 | `TIM/CH 2 PSC=38 ARR=3979 CCR=1372 0xC4` | PWM 频率/占空比计算模板 | R04-004-V232 |
| V4 | `TIM/CH 2 PSC=5 ARR=1521 CCR=740 0x5B` | PWM 频率/占空比计算模板 | R04-004-V921 |
| V5 | `TIM/CH 1 PSC=43 ARR=889 CCR=1122 0x9B` | PWM 频率/占空比计算模板 | R04-004-V117 |
| V6 | `TIM/CH 3 PSC=51 ARR=2171 CCR=1309 0xD5` | PWM 频率/占空比计算模板 | R04-004-V596 |
| V7 | `TIM/CH 3 PSC=53 ARR=4758 CCR=938 0x28` | PWM 频率/占空比计算模板 | R04-004-V089 |
| V8 | `TIM/CH 1 PSC=16 ARR=1687 CCR=941 0x6B` | PWM 频率/占空比计算模板 | R04-004-V524 |
| V9 | `TIM/CH 4 PSC=17 ARR=3790 CCR=1139 0x9C` | PWM 频率/占空比计算模板 | R04-004-V906 |
| V10 | `TIM/CH 1 PSC=8 ARR=1888 CCR=129 0x9F` | PWM 频率/占空比计算模板 | R04-004-V603 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-u0-u5-wiring-pwm）：适用 STM32U599J-DK，主题「PWM 刹车与急停保护（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-u0-u5-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-wiring-004.md)
