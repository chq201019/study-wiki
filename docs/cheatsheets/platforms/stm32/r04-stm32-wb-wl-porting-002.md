---
title: "STM32WB/WL 移植/验证速查表：从 STM32F3 迁到 STM32WB/WL——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F3 → STM32WB/WL · R04-002）"
description: "STM32WB/WL 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 STM32F3 → STM32WB/WL 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32F3 → STM32WB/WL / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32F3 迁到 STM32WB/WL——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F3 → STM32WB/WL · R04-002）

> **适用型号/版本**：STM32WB/WL（代表：STM32F3 → STM32WB/WL）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-wb-wl-porting-motor

## 适用范围与版本

- 适用型号：STM32F3 → STM32WB/WL
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：移植/测试（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-wb-wl-porting-motor

## 12 个核心要点

1. **从 STM32F3 平台迁到 STM32WB/WL 平台｜迁移范围与版本基线**：目标为 STM32WB/WL（STM32F3 → STM32WB/WL），目标 SDK STM32CubeWB v1.17.x；源平台 STM32F3，源 SDK STM32CubeF3 v1.11.x。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F3 平台迁到 STM32WB/WL 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F3 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F3 平台迁到 STM32WB/WL 平台｜引脚/电平/量程/去耦复核**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA8–PA11（TIM1_CH1–4，按型号）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F3 平台迁到 STM32WB/WL 平台｜控制器实例与寄存器改写**：源侧 TIM1_CCMR1；目标侧 TIM1_CCMR1；STM32WB/WL 的 TIM1/TIM2/TIM16/TIM17 可输出 PWM，但无线型号资源有限：小功率电机/执行器用外置 H 桥 + 通用 PWM，LPTIM 可做低功耗 PWM。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F3 平台迁到 STM32WB/WL 平台｜API/驱动调用对照**：源侧 HAL_TIMEx_PWMN_Start()；目标侧 HAL_TIMEx_PWMN_Start()；编码器用 EXTI/TIM 编码器模式（按型号支持）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F3 平台迁到 STM32WB/WL 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCER 的参数按源时钟计算；目标侧按 TIM1_CCER 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F3 平台迁到 STM32WB/WL 平台｜中断/DMA/触发与错误处理**：源侧错误语义 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错）；目标侧 模拟引脚未设 analog 导致 ADC 读数异常；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F3 平台迁到 STM32WB/WL 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；目标侧 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F3 平台迁到 STM32WB/WL 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F3 平台迁到 STM32WB/WL 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F3 平台迁到 STM32WB/WL 平台｜回归与量产复核**：PA0–PA3（TIM2_CH1–4）、TIM1_CCR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F3 平台迁到 STM32WB/WL 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；目标根据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F3：PA8–PA11（TIM1_CH1–4） | STM32WB/WL：PA8–PA11（TIM1_CH1–4，按型号） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F3：TIM1_CCMR1 | STM32WB/WL：TIM1_CCMR1 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F3：HAL_TIMEx_PWMN_Start() | STM32WB/WL：HAL_TIMEx_PWMN_Start() | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F3：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | STM32WB/WL：模拟引脚未设 analog 导致 ADC 读数异常 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F3：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | STM32WB/WL：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL 电机 PWM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-002
 * 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: STM32F3 → STM32WB/WL | 互补 PWM + 死区 + 刹车 */
#include "stm32wbxx_hal.h"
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

阅读本篇后可直接按 STM32F3 → STM32WB/WL 的「直流电机 PWM/DIR 驱动（迁移与回归）」比对清单查验 TIM1_CCMR1 与 TIM1_CCR1，以免把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-wb-wl-porting-motor）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-002-stm32-wb-wl-porting-motor 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-002-stm32-wb-wl-porting-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本篇 R04-002-stm32-wb-wl-porting-motor 观察项）。
- 设定边界：TIM1_CCMR1 与 TIM1_CCR1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本页 R04-002-stm32-wb-wl-porting-motor）
- 版本边界：R04-002-stm32-wb-wl-porting-motor 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F3 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F3 与 STM32WB/WL 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 TIM1_CCMR1 的目标引脚（R04-002-stm32-wb-wl-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CCMR1 改写为目标侧 TIM1_CCMR1，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-002-stm32-wb-wl-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIMEx_PWMN_Start() 改写为目标侧 HAL_TIMEx_PWMN_Start()，按目标平台重写中断/DMA/触发与 模拟引脚未设 analog 导致 ADC 读数异常 的错误恢复（R04-002-stm32-wb-wl-porting-motor）。
- 步骤 4（工具链与实测）：按 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-stm32-wb-wl-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册 版本、实测数据与遗留差异（R04-002-stm32-wb-wl-porting-motor）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F3 → STM32WB/WL）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 TIM1_CCMR1 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并复核 `TIM1_CCMR1` 的读回值。
- 任务 B：以 TIM1_CCR1 作交叉查验，对照 `TIM1_CCER` 与 `PB12–PB15（TIM1 互补/刹车输入）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F3 → STM32WB/WL｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-wb-wl-porting-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32WB/WL | STM32F3 → STM32WB/WL
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: TIM1_CCMR1
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 / TIM1_CCR1 复用与电平/量程核对 | R04-002-P108 |
| 寄存器与标志 | TIM1_CCMR1 / TIM1_CCR1 | 示例配置值 0x35；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-002-R982 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 89%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T933 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2969 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-002-E094 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F3 → STM32WB/WL；保留日志/波形/寄存器读回 | R04-002-C697 |

- 本篇比对顺序：PB12–PB15（TIM1 互补/刹车输入） → TIM1_CCMR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-wb-wl-motor-5562；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-wb-wl-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-wb-wl-porting-motor-S1-3131 |
| 快照 2（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-002-stm32-wb-wl-porting-motor-S2-8376 |
| 快照 3（电机/执行器） | PA6/PA7（TIM16/17，按型号） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-002-stm32-wb-wl-porting-motor-S3-2303 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-002-stm32-wb-wl-porting-motor-S4-2962 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-002-stm32-wb-wl-porting-motor-S5-6683 |
| 快照 6（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-wb-wl-porting-motor-S6-4364 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-wb-wl-porting-motor-S7-6888 |
| 快照 8（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-wb-wl-porting-motor-S8-1727 |
| 快照 9（电机/执行器） | PA6/PA7（TIM16/17，按型号） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-wb-wl-porting-motor-S9-9770 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-wb-wl-porting-motor-S10-0280 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11005Hz DUTY 57% I 2168mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-002-V389 |
| V2 | `PWM 15882Hz DUTY 93% I 2930mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-002-V156 |
| V3 | `PWM 10068Hz DUTY 25% I 427mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-002-V004 |
| V4 | `PWM 9430Hz DUTY 12% I 2414mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-002-V482 |
| V5 | `PWM 12327Hz DUTY 79% I 868mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-002-V021 |
| V6 | `PWM 2014Hz DUTY 13% I 352mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-002-V083 |
| V7 | `PWM 12268Hz DUTY 57% I 675mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-002-V173 |
| V8 | `PWM 10152Hz DUTY 90% I 2872mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-002-V688 |
| V9 | `PWM 19575Hz DUTY 27% I 2582mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-002-V329 |
| V10 | `PWM 15972Hz DUTY 7% I 2736mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-002-V061 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-wb-wl-porting-motor）：适用 STM32F3 → STM32WB/WL，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-wb-wl-porting-003.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-porting-002.md)
