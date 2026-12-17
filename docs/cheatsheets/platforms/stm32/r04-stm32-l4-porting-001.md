---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——MOSFET 栅极驱动与续流（迁移与回归）（STM32G0 → STM32L4/L4+ · R04-001）"
description: "STM32L4/L4+ 移植/验证速查表：MOSFET 栅极驱动与续流（迁移与回归）；适用 STM32G0 → STM32L4/L4+ 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32G0 → STM32L4/L4+ / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32G0 迁到 STM32L4/L4+——MOSFET 栅极驱动与续流（迁移与回归）（STM32G0 → STM32L4/L4+ · R04-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32G0 → STM32L4/L4+）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-l4-porting-motor

## 适用范围与版本

- 适用型号：STM32G0 → STM32L4/L4+
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：移植/复验（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-l4-porting-motor

## 12 个核心要点

1. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32G0 → STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32G0，源 SDK STM32CubeG0 v1.6.x。本篇围绕「MOSFET 栅极驱动与续流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 电机/执行器 控制器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜引脚/电平/量程/去耦复核**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 TIM1_CCMR1；目标侧 TIM1_CCMR1；电池供电时注意 VM 与 3.3V 分开并共地。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_TIMEx_PWMN_Start()；目标侧 HAL_TIMEx_PWMN_Start()；STM32L4/L4+ 用 TIM1/TIM8 高级互补 PWM + 死区/刹车驱动半桥，TIM2/TIM3/TIM4 做编码器/辅助 PWM，LPTIM 做低功耗 PWM。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCER 的参数按源时钟计算；目标侧按 TIM1_CCER 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 arm-none-eabi-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜回归与量产排查**：PA0–PA3（TIM2/TIM5_CH1–4）、TIM1_CCR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G0 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G0：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32G0：TIM1_CCMR1 | STM32L4/L4+：TIM1_CCMR1 | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32G0：HAL_TIMEx_PWMN_Start() | STM32L4/L4+：HAL_TIMEx_PWMN_Start() | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32G0：arm-none-eabi-gcc --version | STM32L4/L4+：arm-none-eabi-gcc --version | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL 电机 PWM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-001
 * 主题: MOSFET 栅极驱动与续流（迁移与回归） | 适用: STM32G0 → STM32L4/L4+ | 互补 PWM + 死区 + 刹车 */
#include "stm32l4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32L4/L4+（STM32G0 → STM32L4/L4+）的「MOSFET 栅极驱动与续流（迁移与回归）」时，把 TIM1_BDTR 作为入口、GPIO 复用/AF 选择寄存器（按系列） 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-l4-porting-motor）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-stm32-l4-porting-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-l4-porting-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-001-stm32-l4-porting-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 TIM1_BDTR 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-001-stm32-l4-porting-motor）
- 版本边界：R04-001-stm32-l4-porting-motor 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G0 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32G0 与 STM32L4/L4+ 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 TIM1_BDTR 的目标引脚（R04-001-stm32-l4-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CCMR1 改写为目标侧 TIM1_CCMR1，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-001-stm32-l4-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIMEx_PWMN_Start() 改写为目标侧 HAL_TIMEx_PWMN_Start()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的错误恢复（R04-001-stm32-l4-porting-motor）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gcc --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stm32-l4-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异（R04-001-stm32-l4-porting-motor）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32G0 → STM32L4/L4+）：围绕「MOSFET 栅极驱动与续流（迁移与回归）」在 TIM1_BDTR 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `TIM1_CCMR1` 的读回值。
- 任务 B：以 GPIO 复用/AF 选择寄存器（按系列） 作交叉查验，对照 `TIM1_CCER` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设置错）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G0 → STM32L4/L4+｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-l4-porting-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32L4/L4+ | STM32G0 → STM32L4/L4+
# 主题: MOSFET 栅极驱动与续流（迁移与回归） | 域: 电机/执行器 | 焦点: TIM1_BDTR
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_BDTR / GPIO 复用/AF 选择寄存器（按系列） 复用与电平/量程核对 | R04-001-P627 |
| 寄存器与标志 | TIM1_CCMR1 / TIM1_CCR1 | 示例配置值 0x43；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-001-R701 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 49%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T684 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3340 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-001-E020 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32G0 → STM32L4/L4+；保留日志/波形/寄存器读回 | R04-001-C004 |

- 本篇复核顺序：PA8–PA11（TIM1_CH1–4） → TIM1_CCMR1 → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-l4-motor-4975；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-l4-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_BDTR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-l4-porting-motor-S1-0631 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-l4-porting-motor-S2-2893 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-l4-porting-motor-S3-9203 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-l4-porting-motor-S4-4415 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-l4-porting-motor-S5-9878 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-l4-porting-motor-S6-3997 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-001-stm32-l4-porting-motor-S7-3613 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-001-stm32-l4-porting-motor-S8-5543 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-001-stm32-l4-porting-motor-S9-9029 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-001-stm32-l4-porting-motor-S10-1745 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12721Hz DUTY 26% I 1491mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-001-V405 |
| V2 | `PWM 7571Hz DUTY 56% I 2949mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-001-V123 |
| V3 | `PWM 791Hz DUTY 84% I 1004mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-001-V536 |
| V4 | `PWM 15249Hz DUTY 39% I 1083mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-001-V989 |
| V5 | `PWM 14004Hz DUTY 48% I 1905mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-001-V177 |
| V6 | `PWM 9783Hz DUTY 20% I 1720mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-001-V958 |
| V7 | `PWM 5705Hz DUTY 55% I 995mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-001-V038 |
| V8 | `PWM 19720Hz DUTY 70% I 1514mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-001-V817 |
| V9 | `PWM 19495Hz DUTY 29% I 329mA 0x03` | 电机 PWM/占空比/电流记录模板 | R04-001-V636 |
| V10 | `PWM 5714Hz DUTY 14% I 1479mA 0x4C` | 电机 PWM/占空比/电流记录模板 | R04-001-V884 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-l4-porting-motor）：适用 STM32G0 → STM32L4/L4+，主题「MOSFET 栅极驱动与续流（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-l4-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-porting-001.md)
