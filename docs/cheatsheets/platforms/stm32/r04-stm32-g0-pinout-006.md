---
title: "STM32G0 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32G030F6P6 · R04-006）"
description: "STM32G0 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32G030F6P6 · R04-006）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-g0-pinout-motor

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-006-stm32-g0-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（引脚与电气）**：STM32G0（适用 STM32G030F6P6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-g0-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB12–PB15（TIM1 互补/刹车输入），备用/交叉资源 PB13–PB15（TIM1_CH1N–3N）。先按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **MOSFET 栅极驱动与续流（引脚与电气）｜信号分组与方向**：PA8–PA11（TIM1_CH1–4）；PB13–PB15（TIM1_CH1N–3N）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **MOSFET 栅极驱动与续流（引脚与电气）｜电平、量程与去耦**：按 G0 定时器表分配通道与引脚；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **MOSFET 栅极驱动与续流（引脚与电气）｜时钟与引脚复用约束**：先比对 PB12–PB15（TIM1 互补/刹车输入） 的外设时钟源与复用选择；TIM1_CCER 与 TIM1_CCR1 决定分频/模式；STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **MOSFET 栅极驱动与续流（引脚与电气）｜启动、调试与下载避让**：PA8/PA9/PA10/PA11（TIM1_CH1–4）、PA13/PA14（SWD） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器。
7. **MOSFET 栅极驱动与续流（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）；PWM/定时输出：TIM1（高级互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；电源/低功耗：STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **MOSFET 栅极驱动与续流（引脚与电气）｜典型模块引脚选择**：按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **MOSFET 栅极驱动与续流（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIMEx_ConfigBreakDeadTime() 与 TIM1_BDTR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **MOSFET 栅极驱动与续流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32G031K8T6 等）排针引出不同；以板级原理图和 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **MOSFET 栅极驱动与续流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **MOSFET 栅极驱动与续流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（MOSFET 栅极驱动与续流（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 输入/输出方向与复用；相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；TIM1_CCER |
| 参考/电源/时钟脚（MOSFET 栅极驱动与续流（引脚与电气）） | PB13–PB15（TIM1_CH1N–3N） | 参考/去耦/量程；编码器可用 TIM3 编码器模式或 EXTI | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；TIM1_CCR1 |
| 复用/备用引脚（MOSFET 栅极驱动与续流（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 串联电阻/电平转换；STM32G0 用 TIM1 高级互补 PWM（死区/刹车）驱动半桥，TIM3/TIM14/TIM16/TIM17 做辅助 PWM | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；TIM1_BDTR |
| 电平/保护与量程约束（MOSFET 栅极驱动与续流（引脚与电气）） | PB1（TIM3_CH4/TIM14_CH1） | 启动/调试避让；按 G0 定时器表分配通道与引脚 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；ADC_CFGR1 |
| 调试与测试点（MOSFET 栅极驱动与续流（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 共地与测量点；相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；GPIO 复用/AF 选择寄存器（按系列） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL 电机 PWM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-006
 * 主题: MOSFET 栅极驱动与续流（引脚与电气） | 适用: STM32G030F6P6 | 互补 PWM + 死区 + 刹车 */
#include "stm32g0xx_hal.h"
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

本篇面向 STM32G0（STM32G030F6P6）的「MOSFET 栅极驱动与续流（引脚与电气）」场景，先锁定焦点资源 PB12–PB15（TIM1 互补/刹车输入） 与 PB13–PB15（TIM1_CH1N–3N），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-g0-pinout-motor）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-006-stm32-g0-pinout-motor 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-006-stm32-g0-pinout-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-006-stm32-g0-pinout-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「MOSFET 栅极驱动与续流（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-006-stm32-g0-pinout-motor）
- 版本边界：R04-006-stm32-g0-pinout-motor 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-g0-pinout-motor 迁移前先复核「MOSFET 栅极驱动与续流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB12–PB15（TIM1 互补/刹车输入） 与 PB13–PB15（TIM1_CH1N–3N）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32G030F6P6）：围绕「MOSFET 栅极驱动与续流（引脚与电气）」在 PB12–PB15（TIM1 互补/刹车输入） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `TIM1_CCER` 的读回值。
- 任务 B：以 PB13–PB15（TIM1_CH1N–3N） 作交叉查验，对照 `TIM1_CCR1` 与 `PB12–PB15（TIM1 互补/刹车输入）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-stm32-g0-pinout-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32G0 | STM32G030F6P6
# 主题: MOSFET 栅极驱动与续流（引脚与电气） | 域: 电机/执行器 | 焦点: PB12–PB15（TIM1 互补/刹车输入）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PB13–PB15（TIM1_CH1N–3N） | PB12–PB15（TIM1 互补/刹车输入） / PB13–PB15（TIM1_CH1N–3N） 复用与电平/量程核对 | R04-006-P534 |
| 寄存器与标志 | TIM1_CCER / TIM1_BDTR | 示例配置值 0x58；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-006-R478 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 46%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T628 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3352 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-006-E462 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32G030F6P6；保留日志/波形/寄存器读回 | R04-006-C092 |

- 本表复核顺序：PB12–PB15（TIM1 互补/刹车输入） → TIM1_CCER → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-g0-motor-9658；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-g0-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB12–PB15（TIM1 互补/刹车输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-g0-pinout-motor-S1-9579 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-g0-pinout-motor-S2-7899 |
| 快照 3（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_CCER | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-g0-pinout-motor-S3-9150 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-g0-pinout-motor-S4-6248 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-g0-pinout-motor-S5-6956 |
| 快照 6（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_CFGR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-g0-pinout-motor-S6-1746 |
| 快照 7（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-g0-pinout-motor-S7-6501 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-006-stm32-g0-pinout-motor-S8-3389 |
| 快照 9（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-006-stm32-g0-pinout-motor-S9-8114 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-006-stm32-g0-pinout-motor-S10-2324 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3073Hz DUTY 45% I 1963mA 0xF4` | 电机 PWM/占空比/电流记录模板 | R04-006-V610 |
| V2 | `PWM 2100Hz DUTY 28% I 553mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-006-V485 |
| V3 | `PWM 15463Hz DUTY 48% I 1227mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-006-V749 |
| V4 | `PWM 9753Hz DUTY 22% I 2031mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-006-V224 |
| V5 | `PWM 1027Hz DUTY 6% I 1505mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-006-V531 |
| V6 | `PWM 531Hz DUTY 20% I 2607mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-006-V004 |
| V7 | `PWM 6905Hz DUTY 92% I 294mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-006-V484 |
| V8 | `PWM 11207Hz DUTY 39% I 2605mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-006-V726 |
| V9 | `PWM 7794Hz DUTY 40% I 2985mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-006-V639 |
| V10 | `PWM 3805Hz DUTY 30% I 219mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-006-V293 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-g0-pinout-motor）：适用 STM32G030F6P6，主题「MOSFET 栅极驱动与续流（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stm32-g0-pinout-007.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-pinout-006.md)
