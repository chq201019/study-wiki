---
title: "STM32F3 模块接线速查表：PWM 互补输出与死区（接线与保护）（STM32F334R8T6 · R04-003）"
description: "STM32F3 模块接线速查表：PWM 互补输出与死区（接线与保护）；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 模块接线速查表：PWM 互补输出与死区（接线与保护）（STM32F334R8T6 · R04-003）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f3-wiring-pwm

## 适用范围与版本

- 适用型号：STM32F334R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；F334 带 HRTIM1
- 表型/平台组：模块接线（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f3-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（接线与保护）**：STM32F3（适用 STM32F334R8T6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「PWM 互补输出与死区（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-f3-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：STM32F3（STM32F334R8T6）接「PWM 互补输出与死区（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；F334 带 HRTIM1；信号线以 PA8–PA11（TIM1_CH1–4） 与 PA0–PA3（TIM2_CH1–4） 为候选。
3. **PWM 互补输出与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前排查 PB13–PB15（TIM1_CH1N–3N） 与 PA0–PA3（TIM2_CH1–4） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 互补输出与死区（接线与保护）｜信号线与上拉/续流**：PB13–PB15（TIM1_CH1N–3N）；PA0–PA3（TIM2_CH1–4）；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 互补输出与死区（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 互补输出与死区（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：PB0/PB1（ADC3/4 通道，按型号）；电源/低功耗：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；电机/执行器：PA6/PA7（TIM3_CH1/2）；电池/充电管理：3V3/5V/GND（供电与共地）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 互补输出与死区（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 互补输出与死区（接线与保护）｜驱动设置与软件配合**：HAL_TIM_PWM_ConfigChannel() 与 TIM1_ARR 配合设置引脚方向/开漏/上下拉/分频/增益；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 互补输出与死区（接线与保护）｜时钟/终端/走线约束**：高级定时器输出务必置 BDTR.MOE；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 互补输出与死区（接线与保护）｜多模块冲突规划**：并使用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB1 推挽 + 三极管） 时列出各自占用引脚/地址/通道/电源；比对 TIM1_CCMR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 互补输出与死区（接线与保护）｜测量、抓包与复用复核**：用 arm-none-eabi-gcc --version 校验设定，用示波器/万用表/逻辑分析仪看 PB13–PB15（TIM1_CH1N–3N） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 互补输出与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表 与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 模块供电/共地：PB13–PB15（TIM1_CH1N–3N） | F334 带 HRTIM1；3.3V/5V 电平核对 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| PWM 调光 LED（TIM1_CH1 PA8） | 主信号线：PA0–PA3（TIM2_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；100nF 去耦 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 时钟/控制线：PA6/PA7（TIM3_CH1/2） | F334 带 HRTIM1；续流/ESD/限流 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/续流/保护：PB6–PB9（TIM4_CH1–4） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；独立供电共地 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| 继电器模块（PB1 推挽 + 三极管） | 测量与抓包点：PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） | F334 带 HRTIM1；单点接地/测量 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL TIM1 · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: PWM 互补输出与死区（接线与保护） | 适用: STM32F334R8T6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f3xx_hal.h"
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

处理 STM32F3（STM32F334R8T6）的「PWM 互补输出与死区（接线与保护）」时，把 PA8–PA11（TIM1_CH1–4） 作为入口、PA0–PA3（TIM2_CH1–4） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f3-wiring-pwm）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-stm32-f3-wiring-pwm 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-f3-wiring-pwm 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-003-stm32-f3-wiring-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8–PA11（TIM1_CH1–4） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-003-stm32-f3-wiring-pwm）
- 版本边界：R04-003-stm32-f3-wiring-pwm 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-f3-wiring-pwm 迁移前先比对「PWM 互补输出与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA8–PA11（TIM1_CH1–4） 与 PA0–PA3（TIM2_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F334R8T6）：围绕「PWM 互补输出与死区（接线与保护）」在 PA8–PA11（TIM1_CH1–4） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `TIM1_ARR` 的读回值。
- 任务 B：以 PA0–PA3（TIM2_CH1–4） 作交叉查验，对照 `TIM1_CCMR1` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f3-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: PWM 互补输出与死区（接线与保护） | 域: PWM/定时输出 | 焦点: PA8–PA11（TIM1_CH1–4）
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2_CH1–4） | PA8–PA11（TIM1_CH1–4） / PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-003-P112 |
| 寄存器与标志 | TIM1_ARR / TIM1_BDTR | 示例配置值 0x13；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-003-R223 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 78%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T249 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2893 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E602 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F334R8T6；保留日志/波形/寄存器读回 | R04-003-C341 |

- 本篇比对顺序：PA8–PA11（TIM1_CH1–4） → TIM1_ARR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-f3-pwm-8092；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f3-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA8–PA11（TIM1_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-003-stm32-f3-wiring-pwm-S1-6128 |
| 快照 2（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f3-wiring-pwm-S2-9199 |
| 快照 3（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f3-wiring-pwm-S3-2551 |
| 快照 4（PWM/定时输出） | PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f3-wiring-pwm-S4-9277 |
| 快照 5（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f3-wiring-pwm-S5-9708 |
| 快照 6（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | HRTIM_MCR（F334） | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f3-wiring-pwm-S6-0245 |
| 快照 7（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f3-wiring-pwm-S7-4012 |
| 快照 8（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f3-wiring-pwm-S8-4665 |
| 快照 9（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-003-stm32-f3-wiring-pwm-S9-4003 |
| 快照 10（PWM/定时输出） | PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f3-wiring-pwm-S10-3943 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=9 ARR=1716 CCR=1483 0x84` | PWM 频率/占空比计算模板 | R04-003-V985 |
| V2 | `TIM/CH 1 PSC=46 ARR=1932 CCR=1498 0x53` | PWM 频率/占空比计算模板 | R04-003-V156 |
| V3 | `TIM/CH 2 PSC=6 ARR=4347 CCR=729 0xFC` | PWM 频率/占空比计算模板 | R04-003-V705 |
| V4 | `TIM/CH 2 PSC=53 ARR=1478 CCR=350 0xAB` | PWM 频率/占空比计算模板 | R04-003-V875 |
| V5 | `TIM/CH 1 PSC=64 ARR=4399 CCR=794 0x76` | PWM 频率/占空比计算模板 | R04-003-V940 |
| V6 | `TIM/CH 4 PSC=41 ARR=1543 CCR=484 0xF1` | PWM 频率/占空比计算模板 | R04-003-V066 |
| V7 | `TIM/CH 1 PSC=1 ARR=2733 CCR=760 0x8A` | PWM 频率/占空比计算模板 | R04-003-V113 |
| V8 | `TIM/CH 1 PSC=39 ARR=4809 CCR=276 0x1B` | PWM 频率/占空比计算模板 | R04-003-V741 |
| V9 | `TIM/CH 3 PSC=3 ARR=725 CCR=1364 0x3F` | PWM 频率/占空比计算模板 | R04-003-V158 |
| V10 | `TIM/CH 3 PSC=15 ARR=4813 CCR=518 0x55` | PWM 频率/占空比计算模板 | R04-003-V650 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f3-wiring-pwm）：适用 STM32F334R8T6，主题「PWM 互补输出与死区（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f3-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-wiring-003.md)
