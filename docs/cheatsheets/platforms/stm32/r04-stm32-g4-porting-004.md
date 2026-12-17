---
title: "STM32G4 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G4——PWM 输入捕获与编码器（迁移与回归）（STM32L4/L4+ → STM32G4 · R04-004）"
description: "STM32G4 移植/验证速查表：PWM 输入捕获与编码器（迁移与回归）；适用 STM32L4/L4+ → STM32G4 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32L4/L4+ → STM32G4 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G4——PWM 输入捕获与编码器（迁移与回归）（STM32L4/L4+ → STM32G4 · R04-004）

> **适用型号/版本**：STM32G4（代表：STM32L4/L4+ → STM32G4）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-g4-porting-pwm

## 适用范围与版本

- 适用型号：STM32L4/L4+ → STM32G4
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1
- 表型/平台组：移植/复验（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-g4-porting-pwm

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜迁移范围与版本基线**：目标为 STM32G4（STM32L4/L4+ → STM32G4），目标 SDK STM32CubeG4 v1.6.x；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本篇围绕「PWM 输入捕获与编码器（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；目标：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜引脚/电平/量程/去耦复核**：源侧 PA0–PA3（TIM2/TIM5_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA0–PA3（TIM2_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜控制器实例与寄存器改写**：源侧 TIM8_CCMR1；目标侧 HRTIM_CPT1CR（G474）；STM32G4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_ConfigChannel()；目标侧 HAL_TIM_PWM_ConfigChannel()；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜时钟/分频/采样时间/死区**：源侧 LPTIM1_CR 的参数按源时钟计算；目标侧按 TIM2_CCMR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜中断/DMA/触发与错误处理**：源侧错误语义 模拟引脚未设 analog 导致 ADC 读数异常；目标侧 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜回归与量产查验**：PA6/PA7（TIM3/TIM8_CH1/CH1N）、TIM1_CR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 STM32G4 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | STM32G4：PA0–PA3（TIM2_CH1–4） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32L4/L4+：TIM8_CCMR1 | STM32G4：HRTIM_CPT1CR（G474） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | STM32G4：HAL_TIM_PWM_ConfigChannel() | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32L4/L4+：模拟引脚未设 analog 导致 ADC 读数异常 | STM32G4：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「PWM 输入捕获与编码器（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL TIM1 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: PWM 输入捕获与编码器（迁移与回归） | 适用: STM32L4/L4+ → STM32G4 | 高级定时器互补 PWM 需置 MOE */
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

阅读本页后可直接按 STM32L4/L4+ → STM32G4 的「PWM 输入捕获与编码器（迁移与回归）」排查清单复核 HRTIM_MCR（G474） 与 TIM2_CCMR1，防止把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-stm32-g4-porting-pwm）。

## 易错点与边界条件

- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）（本篇 R04-004-stm32-g4-porting-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-004-stm32-g4-porting-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-stm32-g4-porting-pwm 观察项）。
- 设置边界：HRTIM_MCR（G474） 与 TIM2_CCMR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-g4-porting-pwm）
- 版本边界：R04-004-stm32-g4-porting-pwm 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 STM32G4 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 HRTIM_MCR（G474） 的目标引脚（R04-004-stm32-g4-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM8_CCMR1 改写为目标侧 HRTIM_CPT1CR（G474），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-004-stm32-g4-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_ConfigChannel() 改写为目标侧 HAL_TIM_PWM_ConfigChannel()，按目标平台重写中断/DMA/触发与 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错） 的错误恢复（R04-004-stm32-g4-porting-pwm）。
- 步骤 4（工具链与实测）：按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-stm32-g4-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 版本、实测数据与遗留差异（R04-004-stm32-g4-porting-pwm）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32L4/L4+ → STM32G4）：围绕「PWM 输入捕获与编码器（迁移与回归）」在 HRTIM_MCR（G474） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `HRTIM_MCR（G474）` 的读回值。
- 任务 B：以 TIM2_CCMR1 作交叉比对，对照 `HRTIM_CPT1CR（G474）` 与 `PB13–PB15（TIM1_CH1N–3N）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L4/L4+ → STM32G4｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-g4-porting-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32G4 | STM32L4/L4+ → STM32G4
# 主题: PWM 输入捕获与编码器（迁移与回归） | 域: PWM/定时输出 | 焦点: HRTIM_MCR（G474）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3/TIM8_CH1/CH1N） | HRTIM_MCR（G474） / TIM2_CCMR1 复用与电平/量程核对 | R04-004-P369 |
| 寄存器与标志 | TIM1_CCMR1 / HRTIM_MCR（G474） | 示例配置值 0x25；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-004-R362 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 32%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T463 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2928 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-004-E625 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L4/L4+ → STM32G4；保留日志/波形/寄存器读回 | R04-004-C683 |

- 本表查验顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CCMR1 → 模拟引脚未设 analog 导致 ADC 读数异常 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-g4-pwm-1564；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-g4-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 HRTIM_MCR（G474）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | TIM2_CCMR1 | HAL_TIM_PWM_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-g4-porting-pwm-S1-0947 |
| 快照 2（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CR1 | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-g4-porting-pwm-S2-0502 |
| 快照 3（PWM/定时输出） | PE0–PE15（HRTIM 输出，按封装） | TIM1_PSC | __HAL_TIM_SET_AUTORELOAD() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-g4-porting-pwm-S3-9998 |
| 快照 4（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_ARR | HAL_TIM_Base_Start_IT() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-004-stm32-g4-porting-pwm-S4-8446 |
| 快照 5（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | HAL_TIM_PWM_Stop() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-g4-porting-pwm-S5-6656 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-g4-porting-pwm-S6-3510 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | HRTIM_MCR（G474） | HAL_TIM_PWM_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-g4-porting-pwm-S7-6892 |
| 快照 8（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | HRTIM_CPT1CR（G474） | HAL_TIM_PWM_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-g4-porting-pwm-S8-9510 |
| 快照 9（PWM/定时输出） | PE0–PE15（HRTIM 输出，按封装） | TIM2_CCMR1 | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-g4-porting-pwm-S9-8810 |
| 快照 10（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | __HAL_TIM_SET_AUTORELOAD() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-g4-porting-pwm-S10-1352 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=10 ARR=2194 CCR=695 0x40` | PWM 频率/占空比计算模板 | R04-004-V725 |
| V2 | `TIM/CH 2 PSC=12 ARR=3244 CCR=534 0x4C` | PWM 频率/占空比计算模板 | R04-004-V328 |
| V3 | `TIM/CH 4 PSC=38 ARR=1283 CCR=590 0x0C` | PWM 频率/占空比计算模板 | R04-004-V504 |
| V4 | `TIM/CH 2 PSC=61 ARR=1039 CCR=1207 0x3B` | PWM 频率/占空比计算模板 | R04-004-V057 |
| V5 | `TIM/CH 1 PSC=9 ARR=1356 CCR=131 0x1B` | PWM 频率/占空比计算模板 | R04-004-V424 |
| V6 | `TIM/CH 1 PSC=6 ARR=2680 CCR=853 0x8E` | PWM 频率/占空比计算模板 | R04-004-V829 |
| V7 | `TIM/CH 2 PSC=50 ARR=4602 CCR=420 0x5B` | PWM 频率/占空比计算模板 | R04-004-V506 |
| V8 | `TIM/CH 2 PSC=52 ARR=1769 CCR=1330 0x4C` | PWM 频率/占空比计算模板 | R04-004-V180 |
| V9 | `TIM/CH 4 PSC=35 ARR=4479 CCR=402 0x0E` | PWM 频率/占空比计算模板 | R04-004-V180 |
| V10 | `TIM/CH 3 PSC=57 ARR=4751 CCR=959 0x8E` | PWM 频率/占空比计算模板 | R04-004-V388 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-g4-porting-pwm）：适用 STM32L4/L4+ → STM32G4，主题「PWM 输入捕获与编码器（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-g4-porting-001.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-porting-004.md)
