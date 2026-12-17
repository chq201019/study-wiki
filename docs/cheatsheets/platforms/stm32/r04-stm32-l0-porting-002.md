---
title: "STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——直流电机 PWM/DIR 驱动（迁移与回归）（STM32H7 → STM32L0 · R04-002）"
description: "STM32L0 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 STM32H7 → STM32L0 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l0"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32H7 → STM32L0 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 移植/验证速查表：从 STM32H7 迁到 STM32L0——直流电机 PWM/DIR 驱动（迁移与回归）（STM32H7 → STM32L0 · R04-002）

> **适用型号/版本**：STM32L0（代表：STM32H7 → STM32L0）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l0-porting-motor

## 适用范围与版本

- 适用型号：STM32H7 → STM32L0
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：移植/测试（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l0-porting-motor

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32L0 平台｜迁移范围与版本基线**：目标为 STM32L0（STM32H7 → STM32L0），目标 SDK STM32CubeL0 v1.12.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32L0 平台｜核心差异总览**：源 电机/执行器 控制器：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32H7 平台迁到 STM32L0 平台｜引脚/电平/量程/去耦比对**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA0/PA1/PA2/PA3（TIM2_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32H7 平台迁到 STM32L0 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 TIM2_CR1；相电流采样用 ADC 与定时器触发。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32H7 平台迁到 STM32L0 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 HAL_TIM_PWM_Start()；半桥/三相应用推荐选带高级定时器的系列或外加驱动逻辑。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32L0 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCMR1 的参数按源时钟计算；目标侧按 TIM2_CCMR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32H7 平台迁到 STM32L0 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；目标侧 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32L0 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 cmake --build build --target firmware；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32L0 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32L0 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32L0 平台｜回归与量产查验**：PA6/PA7（TIM3_CH1/2）、TIM2_CCER 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32L0 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32H7：PA8–PA11（TIM1_CH1–4） | STM32L0：PA0/PA1/PA2/PA3（TIM2_CH1–4） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32H7：TIM1_CR1 | STM32L0：TIM2_CR1 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32H7：HAL_TIM_PWM_Start() | STM32L0：HAL_TIM_PWM_Start() | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | STM32L0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32H7：cmake --build build --target firmware | STM32L0：cmake --build build --target firmware | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电机 PWM · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-002
 * 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: STM32H7 → STM32L0 | 通用定时器 PWM 驱动外置 H 桥 */
#include "stm32l0xx_hal.h"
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

本篇面向 STM32L0（STM32H7 → STM32L0）的「直流电机 PWM/DIR 驱动（迁移与回归）」场景，先锁定焦点资源 GPIO 复用/AF 选择寄存器（按系列） 与 PA6/PA7（TIM3_CH1/2），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-l0-porting-motor）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-l0-porting-motor 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-l0-porting-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-l0-porting-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-stm32-l0-porting-motor）
- 版本边界：R04-002-stm32-l0-porting-motor 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L0 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32H7 与 STM32L0 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO 复用/AF 选择寄存器（按系列） 的目标引脚（R04-002-stm32-l0-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 TIM2_CR1，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-stm32-l0-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 HAL_TIM_PWM_Start()，按目标平台重写中断/DMA/触发与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 的错误恢复（R04-002-stm32-l0-porting-motor）。
- 步骤 4（工具链与实测）：按 cmake --build build --target firmware 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-stm32-l0-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 版本、实测数据与遗留差异（R04-002-stm32-l0-porting-motor）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32H7 → STM32L0）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 GPIO 复用/AF 选择寄存器（按系列） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `TIM2_CR1` 的读回值。
- 任务 B：以 PA6/PA7（TIM3_CH1/2） 作交叉排查，对照 `TIM2_CCMR1` 与 `PB12–PB15（TIM1 互补/刹车输入）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H7 → STM32L0｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-l0-porting-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L0 | STM32H7 → STM32L0
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: GPIO 复用/AF 选择寄存器（按系列）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PA6/PA7（TIM3_CH1/2） | GPIO 复用/AF 选择寄存器（按系列） / PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-002-P447 |
| 寄存器与标志 | TIM2_CR1 / TIM2_CCER | 示例配置值 0x40；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-002-R023 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 73%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T742 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3202 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E002 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H7 → STM32L0；保留日志/波形/寄存器读回 | R04-002-C004 |

- 本表比对顺序：PB12–PB15（TIM1 互补/刹车输入） → TIM2_CR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-l0-motor-4156；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l0-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 复用/AF 选择寄存器（按系列）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_CFGR1 | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l0-porting-motor-S1-0940 |
| 快照 2（电机/执行器） | PA5（TIM2_CH1/ETR 复用） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l0-porting-motor-S2-8220 |
| 快照 3（电机/执行器） | PB0/PB1（TIM3_CH3/4） | TIM2_CR1 | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l0-porting-motor-S3-1175 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CCMR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-002-stm32-l0-porting-motor-S4-0865 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCER | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l0-porting-motor-S5-4751 |
| 快照 6（电机/执行器） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | TIM2_CCR1 | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l0-porting-motor-S6-1354 |
| 快照 7（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_PSC | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-l0-porting-motor-S7-0989 |
| 快照 8（电机/执行器） | PA5（TIM2_CH1/ETR 复用） | ADC_CFGR1 | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-002-stm32-l0-porting-motor-S8-9738 |
| 快照 9（电机/执行器） | PB0/PB1（TIM3_CH3/4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-002-stm32-l0-porting-motor-S9-7194 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-002-stm32-l0-porting-motor-S10-3105 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3566Hz DUTY 58% I 2994mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-002-V478 |
| V2 | `PWM 14593Hz DUTY 9% I 1141mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-002-V155 |
| V3 | `PWM 9294Hz DUTY 86% I 521mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-002-V547 |
| V4 | `PWM 5441Hz DUTY 36% I 1616mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-002-V712 |
| V5 | `PWM 8721Hz DUTY 71% I 2544mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-002-V613 |
| V6 | `PWM 4316Hz DUTY 29% I 650mA 0x4F` | 电机 PWM/占空比/电流记录模板 | R04-002-V513 |
| V7 | `PWM 18044Hz DUTY 35% I 375mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-002-V078 |
| V8 | `PWM 1250Hz DUTY 60% I 2615mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-002-V511 |
| V9 | `PWM 18075Hz DUTY 90% I 1534mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-002-V085 |
| V10 | `PWM 12915Hz DUTY 69% I 1184mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-002-V679 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l0-porting-motor）：适用 STM32H7 → STM32L0，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l0-porting-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-porting-002.md)
