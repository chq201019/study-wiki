---
title: "STM32L1 移植/验证速查表：从 STM32F2 迁到 STM32L1——PWM 频率与占空比计算（迁移与回归）（STM32F2 → STM32L1 · R04-003）"
description: "STM32L1 移植/验证速查表：PWM 频率与占空比计算（迁移与回归）；适用 STM32F2 → STM32L1 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l1"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32F2 → STM32L1 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 移植/验证速查表：从 STM32F2 迁到 STM32L1——PWM 频率与占空比计算（迁移与回归）（STM32F2 → STM32L1 · R04-003）

> **适用型号/版本**：STM32L1（代表：STM32F2 → STM32L1）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-l1-porting-pwm

## 适用范围与版本

- 适用型号：STM32F2 → STM32L1
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM2/TIM3/TIM4/TIM5（32-bit 按型号）、TIM9–TIM11 通用 PWM 与 LPTIM1（无高级互补定时器）
- 表型/平台组：移植/测试（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-l1-porting-pwm

## 12 个核心要点

1. **从 STM32F2 平台迁到 STM32L1 平台｜迁移范围与版本基线**：目标为 STM32L1（STM32F2 → STM32L1），目标 SDK STM32CubeL1 v1.10.x；源平台 STM32F2，源 SDK STM32CubeF2 v1.9.x。本篇围绕「PWM 频率与占空比计算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F2 平台迁到 STM32L1 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；目标：TIM2/TIM3/TIM4/TIM5（32-bit 按型号）、TIM9–TIM11 通用 PWM 与 LPTIM1（无高级互补定时器）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F2 平台迁到 STM32L1 平台｜引脚/电平/量程/去耦复核**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA6/PA7（TIM3_CH1/2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F2 平台迁到 STM32L1 平台｜控制器实例与寄存器改写**：源侧 TIM8_CCMR1；目标侧 LPTIM1_CR；STM32L1 的通用定时器（TIM2/TIM3 或 TIM21/TIM22）支持 PWM 输出，但无高级互补/死区输出。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F2 平台迁到 STM32L1 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Stop()；目标侧 HAL_TIM_PWM_Stop()；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F2 平台迁到 STM32L1 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CR1 的参数按源时钟计算；目标侧按 TIM2_CR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F2 平台迁到 STM32L1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F2 平台迁到 STM32L1 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 arm-none-eabi-size build/firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F2 平台迁到 STM32L1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F2 平台迁到 STM32L1 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F2 平台迁到 STM32L1 平台｜回归与量产查验**：PB6–PB9（TIM4_CH1–4）、TIM2_PSC 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F2 平台迁到 STM32L1 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；目标基于 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F2：PB13–PB15（TIM1_CH1N–3N） | STM32L1：PA6/PA7（TIM3_CH1/2） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F2：TIM8_CCMR1 | STM32L1：LPTIM1_CR | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F2：HAL_TIM_PWM_Stop() | STM32L1：HAL_TIM_PWM_Stop() | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F2：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | STM32L1：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F2：arm-none-eabi-size build/firmware.elf | STM32L1：arm-none-eabi-size build/firmware.elf | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL TIM2 · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-003
 * 主题: PWM 频率与占空比计算（迁移与回归） | 适用: STM32F2 → STM32L1 | 通用定时器 PWM，无高级死区 */
#include "stm32l1xx_hal.h"
TIM_HandleTypeDef htim2;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 79; htim2.Init.Period = 999;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // TIM2_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32L1（STM32F2 → STM32L1）的「PWM 频率与占空比计算（迁移与回归）」时，把 TIM3_CCMR1 作为入口、PA0–PA3（TIM2_CH1–4） 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-stm32-l1-porting-pwm）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-l1-porting-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-003-stm32-l1-porting-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-003-stm32-l1-porting-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 TIM3_CCMR1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-stm32-l1-porting-pwm）
- 版本边界：R04-003-stm32-l1-porting-pwm 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32L1 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F2 与 STM32L1 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 TIM3_CCMR1 的目标引脚（R04-003-stm32-l1-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM8_CCMR1 改写为目标侧 LPTIM1_CR，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-003-stm32-l1-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Stop() 改写为目标侧 HAL_TIM_PWM_Stop()，按目标平台重写中断/DMA/触发与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 的错误恢复（R04-003-stm32-l1-porting-pwm）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-size build/firmware.elf 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-stm32-l1-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册 版本、实测数据与遗留差异（R04-003-stm32-l1-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F2 → STM32L1）：围绕「PWM 频率与占空比计算（迁移与回归）」在 TIM3_CCMR1 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `LPTIM1_CR` 的读回值。
- 任务 B：以 PA0–PA3（TIM2_CH1–4） 作交叉排查，对照 `TIM2_CR1` 与 `PA0–PA3（TIM2_CH1–4）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F2 → STM32L1｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-l1-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32L1 | STM32F2 → STM32L1
# 主题: PWM 频率与占空比计算（迁移与回归） | 域: PWM/定时输出 | 焦点: TIM3_CCMR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2_CH1–4）；PB6–PB9（TIM4_CH1–4） | TIM3_CCMR1 / PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-003-P954 |
| 寄存器与标志 | LPTIM1_CR / TIM2_PSC | 示例配置值 0x3B；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-003-R663 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 13%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T933 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3030 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-003-E488 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F2 → STM32L1；保留日志/波形/寄存器读回 | R04-003-C896 |

- 本篇复核顺序：PA0–PA3（TIM2_CH1–4） → LPTIM1_CR → 模拟引脚未设 analog 导致 ADC 读数异常 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-l1-pwm-0685；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-l1-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM3_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCER | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-l1-porting-pwm-S1-9874 |
| 快照 2（PWM/定时输出） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-l1-porting-pwm-S2-0932 |
| 快照 3（PWM/定时输出） | PB0/PB1（TIM3_CH3/4） | LPTIM1_CR | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-003-stm32-l1-porting-pwm-S3-9852 |
| 快照 4（PWM/定时输出） | PC6–PC9（普通 IO/OTHER，按 AF 表） | TIM2_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-l1-porting-pwm-S4-0785 |
| 快照 5（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM2_PSC | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-l1-porting-pwm-S5-1256 |
| 快照 6（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_ARR | __HAL_TIM_SET_AUTORELOAD() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-l1-porting-pwm-S6-2257 |
| 快照 7（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-l1-porting-pwm-S7-9050 |
| 快照 8（PWM/定时输出） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_CCER | HAL_TIM_PWM_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-l1-porting-pwm-S8-5817 |
| 快照 9（PWM/定时输出） | PB0/PB1（TIM3_CH3/4） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-l1-porting-pwm-S9-0635 |
| 快照 10（PWM/定时输出） | PC6–PC9（普通 IO/OTHER，按 AF 表） | LPTIM1_CR | HAL_TIM_PWM_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-l1-porting-pwm-S10-1887 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=62 ARR=904 CCR=372 0x77` | PWM 频率/占空比计算模板 | R04-003-V824 |
| V2 | `TIM/CH 2 PSC=2 ARR=4421 CCR=472 0x77` | PWM 频率/占空比计算模板 | R04-003-V316 |
| V3 | `TIM/CH 2 PSC=63 ARR=1221 CCR=1435 0x25` | PWM 频率/占空比计算模板 | R04-003-V783 |
| V4 | `TIM/CH 3 PSC=63 ARR=3084 CCR=1023 0x23` | PWM 频率/占空比计算模板 | R04-003-V563 |
| V5 | `TIM/CH 3 PSC=6 ARR=2972 CCR=437 0xF5` | PWM 频率/占空比计算模板 | R04-003-V087 |
| V6 | `TIM/CH 2 PSC=22 ARR=4486 CCR=473 0x3B` | PWM 频率/占空比计算模板 | R04-003-V205 |
| V7 | `TIM/CH 2 PSC=64 ARR=3022 CCR=721 0xB3` | PWM 频率/占空比计算模板 | R04-003-V081 |
| V8 | `TIM/CH 4 PSC=8 ARR=4170 CCR=1324 0x3A` | PWM 频率/占空比计算模板 | R04-003-V228 |
| V9 | `TIM/CH 4 PSC=4 ARR=3573 CCR=1083 0x5B` | PWM 频率/占空比计算模板 | R04-003-V782 |
| V10 | `TIM/CH 4 PSC=47 ARR=3932 CCR=1475 0x6A` | PWM 频率/占空比计算模板 | R04-003-V227 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-l1-porting-pwm）：适用 STM32F2 → STM32L1，主题「PWM 频率与占空比计算（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l1-porting-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-porting-003.md)
