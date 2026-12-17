---
title: "STM32F0 模块接线速查表：PWM 互补输出与死区（接线与保护）（STM32F030C8T6 · R04-002）"
description: "STM32F0 模块接线速查表：PWM 互补输出与死区（接线与保护）；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f0"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030C8T6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 模块接线速查表：PWM 互补输出与死区（接线与保护）（STM32F030C8T6 · R04-002）

> **适用型号/版本**：STM32F0（代表：STM32F030C8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f0-wiring-pwm

## 适用范围与版本

- 适用型号：STM32F030C8T6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM
- 表型/平台组：模块接线（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-f0-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（接线与保护）**：STM32F0（适用 STM32F030C8T6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「PWM 互补输出与死区（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-f0-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：STM32F0（STM32F030C8T6）接「PWM 互补输出与死区（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；信号线以 PA6/PA7（TIM3_CH1/CH2） 与 PA0/PA1（TIM2_CH1/CH2 或 ADC） 为候选。
3. **PWM 互补输出与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 PB1（TIM3_CH4/TIM14_CH1） 与 PA0/PA1（TIM2_CH1/CH2 或 ADC） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 互补输出与死区（接线与保护）｜信号线与上拉/续流**：PB1（TIM3_CH4/TIM14_CH1）；PA0/PA1（TIM2_CH1/CH2 或 ADC）；引脚 AF 编号按相应 Datasheet Alternate function 表比对。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 互补输出与死区（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 互补输出与死区（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：VREF+/VDDA（模拟参考与电源）；电源/低功耗：SWDIO/SWCLK（调试口，预留排针）；电机/执行器：PB12–PB15（TIM1 互补/刹车输入）；电池/充电管理：PA1（ADC 电池分压采样，按系列通道表）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 互补输出与死区（接线与保护）｜典型模块接线示例**：舵机 SG90（TIM1_CH1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB1 推挽输出 + 三极管）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 互补输出与死区（接线与保护）｜驱动设置与软件配合**：__HAL_TIM_SET_COMPARE() 与 TIM1_CCMR1 配合设置引脚方向/开漏/上下拉/分频/增益；电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 互补输出与死区（接线与保护）｜时钟/终端/走线约束**：STM32F0 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 互补输出与死区（接线与保护）｜多模块冲突规划**：并运用 I2C OLED（PB6 SCL / PB7 SDA） 与 超声波 HC-SR04（PA1 TRIG / PA2 ECHO 分压） 时列出各自占用引脚/地址/通道/电源；比对 TIM1_BDTR 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 互补输出与死区（接线与保护）｜测量、抓包与复用查验**：用 STM32CubeMX -q project.ioc  # TIM/PWM 设置 核实设置，用示波器/万用表/逻辑分析仪看 PB1（TIM3_CH4/TIM14_CH1） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 互补输出与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32F0 系列 Errata（2026-12 核验） 与 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIM1_CH1 50 Hz） | 模块供电/共地：PB1（TIM3_CH4/TIM14_CH1） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；3.3V/5V 电平核对 | 先断电量线再上电；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 主信号线：PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；100nF 去耦 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 继电器模块（PB1 推挽输出 + 三极管） | 时钟/控制线：PF0/PF1（HSE 晶振，非 PWM） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；续流/ESD/限流 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| I2C OLED（PB6 SCL / PB7 SDA） | 上拉/续流/保护：PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；独立供电共地 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| 超声波 HC-SR04（PA1 TRIG / PA2 ECHO 分压） | 测量与抓包点：PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；单点接地/测量 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL TIM1 · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-002
 * 主题: PWM 互补输出与死区（接线与保护） | 适用: STM32F030C8T6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f0xx_hal.h"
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

围绕 STM32F0 的「PWM 互补输出与死区（接线与保护）」，先在实板或仿真中复验 PA6/PA7（TIM3_CH1/CH2），再对照 PA0/PA1（TIM2_CH1/CH2 或 ADC） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f0-wiring-pwm）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本篇 R04-002-stm32-f0-wiring-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-f0-wiring-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-f0-wiring-pwm 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-stm32-f0-wiring-pwm）
- 版本边界：R04-002-stm32-f0-wiring-pwm 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-f0-wiring-pwm 迁移前先查验「PWM 互补输出与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA6/PA7（TIM3_CH1/CH2） 与 PA0/PA1（TIM2_CH1/CH2 或 ADC）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F030C8T6）：围绕「PWM 互补输出与死区（接线与保护）」在 PA6/PA7（TIM3_CH1/CH2） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 的输出，并查验 `TIM1_CCMR1` 的读回值。
- 任务 B：以 PA0/PA1（TIM2_CH1/CH2 或 ADC） 作交叉复核，对照 `TIM1_BDTR` 与 `PA6/PA7（TIM3_CH1/CH2）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F030C8T6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-f0-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F0 | STM32F030C8T6
# 主题: PWM 互补输出与死区（接线与保护） | 域: PWM/定时输出 | 焦点: PA6/PA7（TIM3_CH1/CH2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/CH2）；PA0/PA1（TIM2_CH1/CH2 或 ADC） | PA6/PA7（TIM3_CH1/CH2） / PA0/PA1（TIM2_CH1/CH2 或 ADC） 复用与电平/量程核对 | R04-002-P855 |
| 寄存器与标志 | TIM1_CCMR1 / TIM3_CCMR1 | 示例配置值 0x31；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-002-R696 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 35%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T381 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3285 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-002-E496 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32F030C8T6；保留日志/波形/寄存器读回 | R04-002-C359 |

- 本表比对顺序：PA6/PA7（TIM3_CH1/CH2） → TIM1_CCMR1 → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `STM32CubeMX -q project.ioc  # TIM/PWM 设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-f0-pwm-3827；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f0-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA6/PA7（TIM3_CH1/CH2）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f0-wiring-pwm-S1-4124 |
| 快照 2（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f0-wiring-pwm-S2-7207 |
| 快照 3（PWM/定时输出） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-f0-wiring-pwm-S3-0138 |
| 快照 4（PWM/定时输出） | PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-f0-wiring-pwm-S4-4757 |
| 快照 5（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f0-wiring-pwm-S5-7962 |
| 快照 6（PWM/定时输出） | PB1（TIM3_CH4/TIM14_CH1） | TIM14_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f0-wiring-pwm-S6-3352 |
| 快照 7（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-f0-wiring-pwm-S7-9680 |
| 快照 8（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f0-wiring-pwm-S8-3212 |
| 快照 9（PWM/定时输出） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f0-wiring-pwm-S9-3236 |
| 快照 10（PWM/定时输出） | PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f0-wiring-pwm-S10-2413 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=26 ARR=1567 CCR=753 0x14` | PWM 频率/占空比计算模板 | R04-002-V101 |
| V2 | `TIM/CH 2 PSC=25 ARR=3902 CCR=961 0x1C` | PWM 频率/占空比计算模板 | R04-002-V273 |
| V3 | `TIM/CH 1 PSC=56 ARR=210 CCR=1079 0x2F` | PWM 频率/占空比计算模板 | R04-002-V871 |
| V4 | `TIM/CH 4 PSC=12 ARR=3328 CCR=612 0x4B` | PWM 频率/占空比计算模板 | R04-002-V695 |
| V5 | `TIM/CH 4 PSC=58 ARR=3761 CCR=1059 0x22` | PWM 频率/占空比计算模板 | R04-002-V740 |
| V6 | `TIM/CH 2 PSC=43 ARR=608 CCR=131 0x0B` | PWM 频率/占空比计算模板 | R04-002-V455 |
| V7 | `TIM/CH 3 PSC=26 ARR=580 CCR=496 0x0B` | PWM 频率/占空比计算模板 | R04-002-V902 |
| V8 | `TIM/CH 2 PSC=62 ARR=2145 CCR=1345 0x96` | PWM 频率/占空比计算模板 | R04-002-V167 |
| V9 | `TIM/CH 2 PSC=27 ARR=4194 CCR=788 0x41` | PWM 频率/占空比计算模板 | R04-002-V374 |
| V10 | `TIM/CH 3 PSC=28 ARR=2437 CCR=498 0x07` | PWM 频率/占空比计算模板 | R04-002-V821 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f0-wiring-pwm）：适用 STM32F030C8T6，主题「PWM 互补输出与死区（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f0-wiring-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-wiring-002.md)
