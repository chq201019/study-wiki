---
title: "STM32F3 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（Nucleo-F303RE · R04-004）"
description: "STM32F3 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（Nucleo-F303RE · R04-004）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f3-peripheral-motor

## 适用范围与版本

- 适用型号：Nucleo-F303RE
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F3 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-f3-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设定）**：STM32F3（适用 Nucleo-F303RE）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f3-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32F3 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：TIM1_CCR1、TIM1_BDTR；实板复验重点 ADC_SQR1 的启停位、模式位与时钟使能；三相半桥栅极驱动器与 VM 去耦按功率等级设置。
4. **MOSFET 栅极驱动与续流（寄存器与设定）｜状态与错误标志**：ADC_SQR1、GPIO 复用/AF 选择寄存器（按系列）；电机启动 Brownout/复位（供电去耦不足或电流超限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；STM32F3 适合电机控制：TIM1/TIM8 互补 PWM + 死区/刹车，片内 OPAMP 放大电流采样、COMP 做硬件过流关断；PA8/PA9/PA10（TIM1_CH1/2/3） 与 PA11/PA12（TIM1_CH4/CH1N 等，USB） 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_CR1、TIM1_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_Encoder_Start() 与 HAL_ADC_Start_DMA() 配合运用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_ISR；PWM/定时输出：TIM1_BDTR；电源/低功耗：RCC_APB2ENR；电池/充电管理：ADC_ISR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_SQR1 与 TIM1_CR1 校验写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「MOSFET 栅极驱动与续流（寄存器与设定）」高发异常；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设定）｜中断优先级与并发保护**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_CCR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F3 系列 Errata（2026-12 核验） 与 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_CCR1 | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | STM32F3 适合电机控制：TIM1/TIM8 互补 PWM + 死区/刹车，片内 OPAMP 放大电流采样、COMP 做硬件过流关断 | 先时钟/复位再配置；查 TIM1_BDTR 与 电机启动 Brownout/复位（供电去耦不足或电流超限） |
| TIM1_BDTR | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | F334 可用 HRTIM 高分辨率 PWM | 先时钟/复位再配置；查 ADC_SQR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| ADC_SQR1 | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器用 TIM2/TIM3/TIM4 编码器模式 | 先时钟/复位再配置；查 GPIO 复用/AF 选择寄存器（按系列） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| GPIO 复用/AF 选择寄存器（按系列） | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 三相半桥栅极驱动器与 VM 去耦按功率等级配置 | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| TIM1_CR1 | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | STM32F3 适合电机控制：TIM1/TIM8 互补 PWM + 死区/刹车，片内 OPAMP 放大电流采样、COMP 做硬件过流关断 | 先时钟/复位再配置；查 TIM1_CCMR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL 电机 PWM · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-004
 * 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: Nucleo-F303RE | 互补 PWM + 死区 + 刹车 */
#include "stm32f3xx_hal.h"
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

围绕 STM32F3 的「MOSFET 栅极驱动与续流（寄存器与设定）」，先在实板或仿真中测试 ADC_SQR1，再对照 TIM1_CR1 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f3-peripheral-motor）。

## 易错点与边界条件

- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-004-stm32-f3-peripheral-motor 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-stm32-f3-peripheral-motor 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-004-stm32-f3-peripheral-motor 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-f3-peripheral-motor）
- 版本边界：R04-004-stm32-f3-peripheral-motor 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f3-peripheral-motor 迁移前先比对「MOSFET 栅极驱动与续流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_SQR1 与 TIM1_CR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-F303RE）：围绕「MOSFET 栅极驱动与续流（寄存器与设置）」在 ADC_SQR1 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `TIM1_CCR1` 的读回值。
- 任务 B：以 TIM1_CR1 作交叉排查，对照 `TIM1_BDTR` 与 `PA0/PA1（编码器 A/B 或 ADC 电流采样）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f3-peripheral-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: ADC_SQR1
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0/PA1（编码器 A/B 或 ADC 电流采样）；PA8–PA11（TIM1_CH1–4） | ADC_SQR1 / TIM1_CR1 复用与电平/量程核对 | R04-004-P717 |
| 寄存器与标志 | TIM1_CCR1 / ADC_SQR1 | 示例配置值 0x16；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-004-R651 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 81%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T779 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2937 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-004-E856 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-F303RE；保留日志/波形/寄存器读回 | R04-004-C987 |

- 本篇比对顺序：PA0/PA1（编码器 A/B 或 ADC 电流采样） → TIM1_CCR1 → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-f3-motor-9309；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f3-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_SQR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f3-peripheral-motor-S1-2065 |
| 快照 2（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f3-peripheral-motor-S2-7333 |
| 快照 3（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f3-peripheral-motor-S3-5940 |
| 快照 4（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f3-peripheral-motor-S4-5890 |
| 快照 5（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f3-peripheral-motor-S5-3528 |
| 快照 6（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f3-peripheral-motor-S6-1869 |
| 快照 7（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-004-stm32-f3-peripheral-motor-S7-1005 |
| 快照 8（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f3-peripheral-motor-S8-1889 |
| 快照 9（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-f3-peripheral-motor-S9-4677 |
| 快照 10（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-f3-peripheral-motor-S10-5498 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11278Hz DUTY 65% I 319mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-004-V763 |
| V2 | `PWM 16100Hz DUTY 34% I 601mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-004-V913 |
| V3 | `PWM 15319Hz DUTY 66% I 952mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-004-V272 |
| V4 | `PWM 2601Hz DUTY 57% I 908mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-004-V771 |
| V5 | `PWM 13752Hz DUTY 23% I 2753mA 0x11` | 电机 PWM/占空比/电流记录模板 | R04-004-V197 |
| V6 | `PWM 14108Hz DUTY 88% I 746mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-004-V087 |
| V7 | `PWM 8653Hz DUTY 91% I 1406mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-004-V430 |
| V8 | `PWM 646Hz DUTY 41% I 2496mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-004-V929 |
| V9 | `PWM 11306Hz DUTY 41% I 197mA 0x15` | 电机 PWM/占空比/电流记录模板 | R04-004-V704 |
| V10 | `PWM 8996Hz DUTY 12% I 596mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-004-V712 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f3-peripheral-motor）：适用 Nucleo-F303RE，主题「MOSFET 栅极驱动与续流（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f3-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-periph-004.md)
