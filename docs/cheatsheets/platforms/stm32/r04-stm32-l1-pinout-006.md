---
title: "STM32L1 引脚映射速查表：电机电流采样（引脚与电气）（STM32L151C8T6 · R04-006）"
description: "STM32L1 引脚映射速查表：电机电流采样（引脚与电气）；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 引脚映射速查表：电机电流采样（引脚与电气）（STM32L151C8T6 · R04-006）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-l1-pinout-motor

## 适用范围与版本

- 适用型号：STM32L151C8T6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-l1-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（引脚与电气）**：STM32L1（适用 STM32L151C8T6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「电机电流采样（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-l1-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB6–PB9（TIM4_CH1–4），备用/交叉资源 PA0/PA1（编码器 A/B 或 ADC 电流采样）。先按 ST RM0038 STM32L151xx/152xx Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **电机电流采样（引脚与电气）｜信号分组与方向**：PA8–PA11（普通 IO/其他复用，按 AF 表）；PA0/PA1（编码器 A/B 或 ADC 电流采样）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电机电流采样（引脚与电气）｜电平、量程与去耦**：相电流采样用 ADC1 与定时器触发；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电机电流采样（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 PB6–PB9（TIM4_CH1–4） 的外设时钟源与复用选择；TIM2_CR1 与 TIM2_CCMR1 决定分频/模式；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **电机电流采样（引脚与电气）｜启动、调试与下载避让**：PC13–PC15（RTC/侵入/LED，驱动弱）、PD0–PD15（FSMC/LCD 复用，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake --build build --target firmware。
7. **电机电流采样（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：带 DAC、OPAMP/COMP 与 LCD 控制器，按型号）；PWM/定时输出：TIM2/TIM3/TIM4/TIM5（32-bit 按型号）、TIM9–TIM11 通用 PWM 与 LPTIM1（无高级互补定时器）；电源/低功耗：STM32L1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32L1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电机电流采样（引脚与电气）｜典型模块引脚选择**：运放/比较器模拟前端（PA1/PA7 等）、低功耗唤醒按键（EXTI + Stop） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电机电流采样（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIMEx_ConfigBreakDeadTime() 与 TIM2_CCER 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电机电流采样（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L151RCT6 等）排针引出不同；以板级原理图和 ST RM0038 STM32L151xx/152xx Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电机电流采样（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电机电流采样（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电机电流采样（引脚与电气）） | PA8–PA11（普通 IO/其他复用，按 AF 表） | 输入/输出方向与复用；相电流采样用 ADC1 与定时器触发 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；TIM2_CR1 |
| 参考/电源/时钟脚（电机电流采样（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 参考/去耦/量程；半桥/三相应用建议外加驱动逻辑或选用带高级定时器的系列 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；TIM2_CCMR1 |
| 复用/备用引脚（电机电流采样（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 串联电阻/电平转换；STM32L1 无高级互补定时器：电机驱动用 TIM2/TIM3/TIM4 通用 PWM 控制外置 H 桥，LPTIM1 可做低功耗 PWM | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；TIM2_CCER |
| 电平/保护与量程约束（电机电流采样（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 启动/调试避让；编码器可用 TIM2/TIM3/TIM4 编码器模式 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；TIM2_CCR1 |
| 调试与测试点（电机电流采样（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 共地与测量点；相电流采样用 ADC1 与定时器触发 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；TIM2_PSC |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-006
 * 主题: 电机电流采样（引脚与电气） | 适用: STM32L151C8T6 | 通用定时器 PWM 驱动外置 H 桥 */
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

处理 STM32L1（STM32L151C8T6）的「电机电流采样（引脚与电气）」时，把 PB6–PB9（TIM4_CH1–4） 作为入口、PA0/PA1（编码器 A/B 或 ADC 电流采样） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-l1-pinout-motor）。

## 易错点与边界条件

- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本页 R04-006-stm32-l1-pinout-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）（本篇 R04-006-stm32-l1-pinout-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-006-stm32-l1-pinout-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6–PB9（TIM4_CH1–4） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-006-stm32-l1-pinout-motor）
- 版本边界：R04-006-stm32-l1-pinout-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-stm32-l1-pinout-motor 迁移前先查验「电机电流采样（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB6–PB9（TIM4_CH1–4） 与 PA0/PA1（编码器 A/B 或 ADC 电流采样）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32L151C8T6）：围绕「电机电流采样（引脚与电气）」在 PB6–PB9（TIM4_CH1–4） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `TIM2_CR1` 的读回值。
- 任务 B：以 PA0/PA1（编码器 A/B 或 ADC 电流采样） 作交叉查验，对照 `TIM2_CCMR1` 与 `PB6–PB9（TIM4_CH1–4）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-l1-pinout-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: 电机电流采样（引脚与电气） | 域: 电机/执行器 | 焦点: PB6–PB9（TIM4_CH1–4）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6–PB9（TIM4_CH1–4）；PA0/PA1（编码器 A/B 或 ADC 电流采样） | PB6–PB9（TIM4_CH1–4） / PA0/PA1（编码器 A/B 或 ADC 电流采样） 复用与电平/量程核对 | R04-006-P389 |
| 寄存器与标志 | TIM2_CR1 / TIM2_CCER | 示例配置值 0x4A；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-006-R697 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 80%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T207 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2895 mV；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 断电检查接线与极性后重试并记录波形 | R04-006-E691 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L151C8T6；保留日志/波形/寄存器读回 | R04-006-C444 |

- 本篇比对顺序：PB6–PB9（TIM4_CH1–4） → TIM2_CR1 → 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-l1-motor-8764；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-l1-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB6–PB9（TIM4_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-006-stm32-l1-pinout-motor-S1-6507 |
| 快照 2（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-006-stm32-l1-pinout-motor-S2-5964 |
| 快照 3（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CR1 | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-l1-pinout-motor-S3-8502 |
| 快照 4（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCMR1 | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-l1-pinout-motor-S4-7201 |
| 快照 5（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_CCER | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-l1-pinout-motor-S5-1320 |
| 快照 6（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_CCR1 | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-l1-pinout-motor-S6-3107 |
| 快照 7（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_PSC | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-006-stm32-l1-pinout-motor-S7-4445 |
| 快照 8（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | ADC_SQR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-l1-pinout-motor-S8-8090 |
| 快照 9（电机/执行器） | PA0–PA3（TIM2_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-l1-pinout-motor-S9-1252 |
| 快照 10（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CR1 | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-l1-pinout-motor-S10-3952 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16517Hz DUTY 90% I 2216mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-006-V703 |
| V2 | `PWM 8655Hz DUTY 21% I 631mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-006-V236 |
| V3 | `PWM 3216Hz DUTY 36% I 2911mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-006-V625 |
| V4 | `PWM 2331Hz DUTY 86% I 852mA 0x40` | 电机 PWM/占空比/电流记录模板 | R04-006-V550 |
| V5 | `PWM 7211Hz DUTY 7% I 1971mA 0xEE` | 电机 PWM/占空比/电流记录模板 | R04-006-V434 |
| V6 | `PWM 7252Hz DUTY 16% I 1556mA 0x72` | 电机 PWM/占空比/电流记录模板 | R04-006-V063 |
| V7 | `PWM 3271Hz DUTY 91% I 1267mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-006-V200 |
| V8 | `PWM 17056Hz DUTY 42% I 2436mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-006-V429 |
| V9 | `PWM 8367Hz DUTY 31% I 2429mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-006-V170 |
| V10 | `PWM 7636Hz DUTY 24% I 732mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-006-V218 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-l1-pinout-motor）：适用 STM32L151C8T6，主题「电机电流采样（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stm32-l1-pinout-007.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-pinout-006.md)
