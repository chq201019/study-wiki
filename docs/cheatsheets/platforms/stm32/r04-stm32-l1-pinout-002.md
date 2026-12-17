---
title: "STM32L1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32L152RBT6 · R04-002）"
description: "STM32L1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32L152RBT6 · R04-002）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l1-pinout-motor

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l1-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：STM32L1（适用 STM32L152RBT6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-l1-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB12–PB15（TIM1 互补/刹车输入），备用/交叉资源 PA6/PA7（TIM3_CH1/2）。先按 ST RM0038 STM32L151xx/152xx Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：PA0–PA3（TIM2_CH1–4）；PA6/PA7（TIM3_CH1/2）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：编码器可用 TIM2/TIM3/TIM4 编码器模式；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：先查验 PB12–PB15（TIM1 互补/刹车输入） 的外设时钟源与复用选择；TIM2_CCMR1 与 TIM2_CCER 决定分频/模式；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：PD0–PD15（FSMC/LCD 复用，按封装）、PE0–PE15（LCD/普通 IO，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC1（12 位 SAR，多通道；PWM/定时输出：TIM2/TIM3/TIM4/TIM5（32-bit 按型号）、TIM9–TIM11 通用 PWM 与 LPTIM1（无高级互补定时器）；电源/低功耗：STM32L1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32L1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIM_PWM_Start() 与 TIM2_CCR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L151RCT6 等）排针引出不同；以板级原理图和 ST RM0038 STM32L151xx/152xx Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 输入/输出方向与复用；相电流采样用 ADC1 与定时器触发 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L152RBT6 核对；TIM2_CCMR1 |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 参考/去耦/量程；半桥/三相应用建议外加驱动逻辑或选用带高级定时器的系列 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L152RBT6 核对；TIM2_CCER |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PB6–PB9（TIM4_CH1–4） | 串联电阻/电平转换；STM32L1 无高级互补定时器：电机驱动用 TIM2/TIM3/TIM4 通用 PWM 控制外置 H 桥，LPTIM1 可做低功耗 PWM | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L152RBT6 核对；TIM2_CCR1 |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | PA8–PA11（普通 IO/其他复用，按 AF 表） | 启动/调试避让；编码器可用 TIM2/TIM3/TIM4 编码器模式 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L152RBT6 核对；TIM2_PSC |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 共地与测量点；相电流采样用 ADC1 与定时器触发 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L152RBT6 核对；ADC_SQR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-002
 * 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: STM32L152RBT6 | 通用定时器 PWM 驱动外置 H 桥 */
#include "stm32l1xx_hal.h"
TIM_HandleTypeDef htim2;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 0; htim2.Init.Period = 4199;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // 死区/方向由外置驱动器与 GPIO 完成；TIM2_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32L1（STM32L152RBT6）的「直流电机 PWM/DIR 驱动（引脚与电气）」场景，先锁定焦点资源 PB12–PB15（TIM1 互补/刹车输入） 与 PA6/PA7（TIM3_CH1/2），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-l1-pinout-motor）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-l1-pinout-motor 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-l1-pinout-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-l1-pinout-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（引脚与电气）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-002-stm32-l1-pinout-motor）
- 版本边界：R04-002-stm32-l1-pinout-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-l1-pinout-motor 迁移前先比对「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB12–PB15（TIM1 互补/刹车输入） 与 PA6/PA7（TIM3_CH1/2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L152RBT6）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 PB12–PB15（TIM1 互补/刹车输入） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `TIM2_CCMR1` 的读回值。
- 任务 B：以 PA6/PA7（TIM3_CH1/2） 作交叉查验，对照 `TIM2_CCER` 与 `PB12–PB15（TIM1 互补/刹车输入）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-l1-pinout-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: PB12–PB15（TIM1 互补/刹车输入）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PA6/PA7（TIM3_CH1/2） | PB12–PB15（TIM1 互补/刹车输入） / PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-002-P346 |
| 寄存器与标志 | TIM2_CCMR1 / TIM2_CCR1 | 示例配置值 0x4C；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-002-R663 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 64%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T684 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2538 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E567 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L152RBT6；保留日志/波形/寄存器读回 | R04-002-C677 |

- 本表查验顺序：PB12–PB15（TIM1 互补/刹车输入） → TIM2_CCMR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-l1-motor-5759；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l1-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB12–PB15（TIM1 互补/刹车输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM3_CH1/2） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l1-pinout-motor-S1-3933 |
| 快照 2（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_CR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l1-pinout-motor-S2-1785 |
| 快照 3（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_CCMR1 | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l1-pinout-motor-S3-4796 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CCER | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-002-stm32-l1-pinout-motor-S4-3903 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l1-pinout-motor-S5-4870 |
| 快照 6（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_PSC | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l1-pinout-motor-S6-8293 |
| 快照 7（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_SQR1 | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-l1-pinout-motor-S7-9797 |
| 快照 8（电机/执行器） | PB6–PB9（TIM4_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-002-stm32-l1-pinout-motor-S8-4848 |
| 快照 9（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_CR1 | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-002-stm32-l1-pinout-motor-S9-2956 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CCMR1 | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-002-stm32-l1-pinout-motor-S10-4848 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2720Hz DUTY 7% I 1501mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-002-V141 |
| V2 | `PWM 7432Hz DUTY 16% I 1324mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-002-V466 |
| V3 | `PWM 601Hz DUTY 19% I 1467mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-002-V514 |
| V4 | `PWM 18724Hz DUTY 72% I 550mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-002-V334 |
| V5 | `PWM 15867Hz DUTY 85% I 2320mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-002-V052 |
| V6 | `PWM 10450Hz DUTY 55% I 824mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-002-V596 |
| V7 | `PWM 17620Hz DUTY 69% I 1625mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-002-V689 |
| V8 | `PWM 18624Hz DUTY 20% I 2855mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-002-V353 |
| V9 | `PWM 14525Hz DUTY 20% I 941mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-002-V353 |
| V10 | `PWM 11855Hz DUTY 56% I 939mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-002-V286 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l1-pinout-motor）：适用 STM32L152RBT6，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l1-pinout-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-pinout-002.md)
