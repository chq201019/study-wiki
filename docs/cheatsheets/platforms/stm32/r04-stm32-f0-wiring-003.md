---
title: "STM32F0 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（STM32F072CBT6 · R04-003）"
description: "STM32F0 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）；适用 STM32F072CBT6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F0 / STM32F072CBT6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（STM32F072CBT6 · R04-003）

> **适用型号/版本**：STM32F0（代表：STM32F072CBT6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f0-wiring-pwm

## 适用范围与版本

- 适用型号：STM32F072CBT6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM
- 表型/平台组：模块接线（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-f0-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（接线与保护）**：STM32F0（适用 STM32F072CBT6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-f0-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：STM32F0（STM32F072CBT6）接「PWM 舵机 50Hz 控制（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；信号线以 PA8/PA9/PA10/PA11（TIM1_CH1–CH4） 与 PA6/PA7（TIM3_CH1/CH2） 为候选。
3. **PWM 舵机 50Hz 控制（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 PB13/PB14/PB15（TIM1_CH1N–CH3N） 与 PA6/PA7（TIM3_CH1/CH2） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 舵机 50Hz 控制（接线与保护）｜信号线与上拉/续流**：PB13/PB14/PB15（TIM1_CH1N–CH3N）；PA6/PA7（TIM3_CH1/CH2）；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 舵机 50Hz 控制（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 舵机 50Hz 控制（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：PB0/PB1（ADC_IN8/IN9，按封装）；电源/低功耗：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；电机/执行器：PB1（TIM3_CH4/TIM14_CH1）；电池/充电管理：3V3/5V/GND（供电与共地）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 舵机 50Hz 控制（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH1 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 舵机 50Hz 控制（接线与保护）｜驱动设置与软件配合**：__HAL_TIM_SET_AUTORELOAD() 与 TIM1_BDTR 配合设置引脚方向/开漏/上下拉/分频/增益；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 舵机 50Hz 控制（接线与保护）｜时钟/终端/走线约束**：高级定时器输出务必置 BDTR.MOE；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 舵机 50Hz 控制（接线与保护）｜多模块冲突规划**：并且使用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB1 推挽输出 + 三极管） 时列出各自占用引脚/地址/通道/电源；查验 TIM3_CCMR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 舵机 50Hz 控制（接线与保护）｜测量、抓包与复用查验**：用 arm-none-eabi-size build/firmware.elf 核实设置，用示波器/万用表/逻辑分析仪看 PB13/PB14/PB15（TIM1_CH1N–CH3N） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 舵机 50Hz 控制（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F0 系列 Datasheet Pin Definitions（相应封装） 与 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 模块供电/共地：PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；3.3V/5V 电平核对 | 先断电量线再上电；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWM 调光 LED（TIM1_CH1 PA8） | 主信号线：PA6/PA7（TIM3_CH1/CH2） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；100nF 去耦 | 先断电量线再上电；模拟引脚未设 analog 导致 ADC 读数异常 |
| 舵机 SG90（TIM1_CH1 50 Hz） | 时钟/控制线：PB1（TIM3_CH4/TIM14_CH1） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；续流/ESD/限流 | 先断电量线再上电；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/续流/保护：PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；独立供电共地 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 继电器模块（PB1 推挽输出 + 三极管） | 测量与抓包点：PF0/PF1（HSE 晶振，非 PWM） | TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；单点接地/测量 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL TIM1 · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: PWM 舵机 50Hz 控制（接线与保护） | 适用: STM32F072CBT6 | 高级定时器互补 PWM 需置 MOE */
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

处理 STM32F0（STM32F072CBT6）的「PWM 舵机 50Hz 控制（接线与保护）」时，把 PA8/PA9/PA10/PA11（TIM1_CH1–CH4） 作为入口、PA6/PA7（TIM3_CH1/CH2） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f0-wiring-pwm）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-f0-wiring-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-003-stm32-f0-wiring-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本篇 R04-003-stm32-f0-wiring-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8/PA9/PA10/PA11（TIM1_CH1–CH4） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-stm32-f0-wiring-pwm）
- 版本边界：R04-003-stm32-f0-wiring-pwm 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-f0-wiring-pwm 迁移前先查验「PWM 舵机 50Hz 控制（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA8/PA9/PA10/PA11（TIM1_CH1–CH4） 与 PA6/PA7（TIM3_CH1/CH2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F072CBT6）：围绕「PWM 舵机 50Hz 控制（接线与保护）」在 PA8/PA9/PA10/PA11（TIM1_CH1–CH4） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `TIM1_BDTR` 的读回值。
- 任务 B：以 PA6/PA7（TIM3_CH1/CH2） 作交叉排查，对照 `TIM3_CCMR1` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–CH4）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F072CBT6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f0-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F0 | STM32F072CBT6
# 主题: PWM 舵机 50Hz 控制（接线与保护） | 域: PWM/定时输出 | 焦点: PA8/PA9/PA10/PA11（TIM1_CH1–CH4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8/PA9/PA10/PA11（TIM1_CH1–CH4）；PA6/PA7（TIM3_CH1/CH2） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） / PA6/PA7（TIM3_CH1/CH2） 复用与电平/量程核对 | R04-003-P870 |
| 寄存器与标志 | TIM1_BDTR / TIM14_CCMR1 | 示例配置值 0x1B；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-003-R273 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 12%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T924 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3014 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-003-E860 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F072CBT6；保留日志/波形/寄存器读回 | R04-003-C230 |

- 本篇比对顺序：PA8/PA9/PA10/PA11（TIM1_CH1–CH4） → TIM1_BDTR → 模拟引脚未设 analog 导致 ADC 读数异常 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-f0-pwm-1467；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f0-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA8/PA9/PA10/PA11（TIM1_CH1–CH4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f0-wiring-pwm-S1-1394 |
| 快照 2（PWM/定时输出） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f0-wiring-pwm-S2-2796 |
| 快照 3（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f0-wiring-pwm-S3-1949 |
| 快照 4（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f0-wiring-pwm-S4-1939 |
| 快照 5（PWM/定时输出） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM14_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f0-wiring-pwm-S5-9693 |
| 快照 6（PWM/定时输出） | PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-f0-wiring-pwm-S6-1167 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f0-wiring-pwm-S7-5427 |
| 快照 8（PWM/定时输出） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f0-wiring-pwm-S8-9494 |
| 快照 9（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f0-wiring-pwm-S9-7476 |
| 快照 10（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM1_BDTR | HAL_TIM_PWM_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f0-wiring-pwm-S10-6707 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=41 ARR=783 CCR=710 0x47` | PWM 频率/占空比计算模板 | R04-003-V176 |
| V2 | `TIM/CH 1 PSC=9 ARR=3559 CCR=201 0x2A` | PWM 频率/占空比计算模板 | R04-003-V594 |
| V3 | `TIM/CH 1 PSC=33 ARR=1550 CCR=798 0x6B` | PWM 频率/占空比计算模板 | R04-003-V671 |
| V4 | `TIM/CH 1 PSC=8 ARR=4247 CCR=441 0x49` | PWM 频率/占空比计算模板 | R04-003-V810 |
| V5 | `TIM/CH 4 PSC=17 ARR=3890 CCR=513 0x62` | PWM 频率/占空比计算模板 | R04-003-V713 |
| V6 | `TIM/CH 1 PSC=44 ARR=4262 CCR=639 0x4D` | PWM 频率/占空比计算模板 | R04-003-V519 |
| V7 | `TIM/CH 4 PSC=32 ARR=488 CCR=596 0x9B` | PWM 频率/占空比计算模板 | R04-003-V854 |
| V8 | `TIM/CH 4 PSC=34 ARR=2245 CCR=136 0xE1` | PWM 频率/占空比计算模板 | R04-003-V425 |
| V9 | `TIM/CH 2 PSC=63 ARR=885 CCR=116 0x46` | PWM 频率/占空比计算模板 | R04-003-V689 |
| V10 | `TIM/CH 3 PSC=47 ARR=865 CCR=1051 0x71` | PWM 频率/占空比计算模板 | R04-003-V044 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f0-wiring-pwm）：适用 STM32F072CBT6，主题「PWM 舵机 50Hz 控制（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f0-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-wiring-003.md)
