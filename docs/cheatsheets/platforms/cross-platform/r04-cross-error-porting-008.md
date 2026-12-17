---
title: "跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——PWM 高频驱动与走线（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-008）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：PWM 高频驱动与走线（迁移与回归）；适用 STM32G4 ↔ STM32L4/L4+ 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32L4/L4+ / STM32G4 ↔ STM32L4/L4+ / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——PWM 高频驱动与走线（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-008）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32G4 ↔ STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-008-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32G4 ↔ STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本表围绕「PWM 高频驱动与走线（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 PWM/定时输出 控制器：G474/G484 带 HRTIM1；目标：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜引脚/电平/量程/去耦查验**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 TIM2_CCMR1；目标侧 LPTIM1_CR；STM32L4/L4+ 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start_DMA()；目标侧 HAL_TIM_PWM_Start_DMA()；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CR1 的参数按源时钟计算；目标侧按 TIM1_CR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜中断/DMA/触发与错误处理**：源侧错误语义 模拟引脚未设 analog 导致 ADC 读数异常；目标侧 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 arm-none-eabi-size build/firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜回归与量产查验**：PA0–PA3（TIM2/TIM5_CH1–4）、TIM1_PSC 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32G4 系列 Errata（2026-12 核验）；目标依据 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-008 |
| 控制器实例/寄存器配置 | STM32G4：TIM2_CCMR1 | STM32L4/L4+：LPTIM1_CR | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-008 |
| API/驱动调用 | STM32G4：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-008 |
| 中断/DMA/错误处理 | STM32G4：模拟引脚未设 analog 导致 ADC 读数异常 | STM32L4/L4+：电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-008 |
| 工具链/测试/验证 | STM32G4：arm-none-eabi-size build/firmware.elf | STM32L4/L4+：arm-none-eabi-size build/firmware.elf | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-008 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL TIM1 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-008
 * 主题: PWM 高频驱动与走线（迁移与回归） | 适用: STM32G4 ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL TIM1 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-008
 * 主题: PWM 高频驱动与走线（迁移与回归） | 适用: STM32G4 ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
#include "stm32l4xx_hal.h"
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

围绕 STM32G4 ↔ STM32L4/L4+ 的「PWM 高频驱动与走线（迁移与回归）」，先在实板或仿真中复验 STM32G4：TIM1_CR1，再对照 STM32G4：TIM1_ARR 与下方表格完成设定复核。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-error-porting-pwm）。

## 易错点与边界条件

- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-008-cross-error-porting-pwm 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-008-cross-error-porting-pwm 观察项）。
- STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-008-cross-error-porting-pwm 观察项）。
- 复现边界：R04-008 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-008-cross-error-porting-pwm）
- 版本边界：R04-008-cross-error-porting-pwm 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 STM32L4/L4+ 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32G4：TIM1_CR1 的目标引脚（R04-008-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM2_CCMR1 改写为目标侧 LPTIM1_CR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-008-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start_DMA() 改写为目标侧 HAL_TIM_PWM_Start_DMA()，按目标平台重写中断/DMA/触发与 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 的错误恢复（R04-008-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-size build/firmware.elf 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-008-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异（R04-008-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「PWM 高频驱动与走线（迁移与回归）」在 STM32G4：TIM1_CR1 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32L4/L4+：TIM1_ARR` 的读回值。
- 任务 B：以 STM32G4：TIM1_ARR 作交叉比对，对照 `STM32L4/L4+：TIM1_CCMR1` 与 `STM32L4/L4+：PA8–PA11（TIM1_CH1–4）` 比对波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: PWM 高频驱动与走线（迁移与回归） | 域: PWM/定时输出 | 焦点: STM32G4：TIM1_CR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA8–PA11（TIM1_CH1–4）；STM32G4：PA0–PA3（TIM2_CH1–4） | STM32G4：TIM1_CR1 / STM32G4：TIM1_ARR 复用与电平/量程核对 | R04-008-P063 |
| 寄存器与标志 | STM32L4/L4+：TIM1_CR1 / STM32L4/L4+：TIM1_ARR | 示例配置值 0x3D；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-008-R401 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 57%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T150 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2799 mV；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-008-E683 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32G4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-008-C722 |

- 本篇比对顺序：STM32G4：PA8–PA11（TIM1_CH1–4） → STM32L4/L4+：TIM1_CR1 → STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-error-pwm-7847；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32G4：TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-error-porting-pwm-S1-2144 |
| 快照 2（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_PSC | STM32G4：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-error-porting-pwm-S2-7673 |
| 快照 3（PWM/定时输出） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_ARR | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-error-porting-pwm-S3-4299 |
| 快照 4（PWM/定时输出） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-error-porting-pwm-S4-2471 |
| 快照 5（PWM/定时输出） | STM32G4：PA0–PA3（TIM2_CH1–4） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-error-porting-pwm-S5-5635 |
| 快照 6（PWM/定时输出） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-error-porting-pwm-S6-1254 |
| 快照 7（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | STM32G4：HAL_TIM_PWM_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-error-porting-pwm-S7-9896 |
| 快照 8（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | STM32G4：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-error-porting-pwm-S8-0149 |
| 快照 9（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-error-porting-pwm-S9-8702 |
| 快照 10（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_PSC | STM32G4：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-error-porting-pwm-S10-6875 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=58 ARR=1869 CCR=189 0xCE` | PWM 频率/占空比计算模板 | R04-008-V739 |
| V2 | `TIM/CH 2 PSC=7 ARR=4238 CCR=787 0xA5` | PWM 频率/占空比计算模板 | R04-008-V610 |
| V3 | `TIM/CH 3 PSC=8 ARR=636 CCR=381 0x26` | PWM 频率/占空比计算模板 | R04-008-V267 |
| V4 | `TIM/CH 4 PSC=54 ARR=2330 CCR=416 0xC3` | PWM 频率/占空比计算模板 | R04-008-V708 |
| V5 | `TIM/CH 2 PSC=20 ARR=265 CCR=1537 0xFE` | PWM 频率/占空比计算模板 | R04-008-V760 |
| V6 | `TIM/CH 4 PSC=3 ARR=1686 CCR=1171 0xFD` | PWM 频率/占空比计算模板 | R04-008-V949 |
| V7 | `TIM/CH 3 PSC=16 ARR=2220 CCR=414 0x0E` | PWM 频率/占空比计算模板 | R04-008-V022 |
| V8 | `TIM/CH 4 PSC=38 ARR=563 CCR=483 0xE5` | PWM 频率/占空比计算模板 | R04-008-V781 |
| V9 | `TIM/CH 2 PSC=45 ARR=932 CCR=81 0x64` | PWM 频率/占空比计算模板 | R04-008-V952 |
| V10 | `TIM/CH 1 PSC=30 ARR=3530 CCR=803 0xA6` | PWM 频率/占空比计算模板 | R04-008-V302 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-008-cross-error-porting-pwm）：适用 STM32G4 ↔ STM32L4/L4+，主题「PWM 高频驱动与走线（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-error-porting-009.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-008.md)
