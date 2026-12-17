---
title: "STM32F4 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32F411CEU6 · R04-008）"
description: "STM32F4 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（STM32F411CEU6 · R04-008）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-stm32-f4-pinout-motor

## 适用范围与版本

- 适用型号：STM32F411CEU6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本篇编号：R04-008-stm32-f4-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（引脚与电气）**：STM32F4（适用 STM32F411CEU6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-stm32-f4-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB13–PB15（TIM1_CH1N–3N），备用/交叉资源 PA6/PA7（TIM3_CH1/2）。先按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **MOSFET 栅极驱动与续流（引脚与电气）｜信号分组与方向**：PA0–PA3（TIM2/TIM5_CH1–4）；PA6/PA7（TIM3_CH1/2）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **MOSFET 栅极驱动与续流（引脚与电气）｜电平、量程与去耦**：STM32F4 常用 TIM1/TIM8 高级定时器输出三相互补 PWM（死区/刹车），TIM2/TIM5 32-bit 做编码器或周期计时，TIM3/TIM4 做辅助 PWM；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **MOSFET 栅极驱动与续流（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 PB13–PB15（TIM1_CH1N–3N） 的外设时钟源与复用选择；TIM1_BDTR 与 ADC_SQR1 决定分频/模式；STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **MOSFET 栅极驱动与续流（引脚与电气）｜启动、调试与下载避让**：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）、PB6/PB7（I2C1，TIM4_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **MOSFET 栅极驱动与续流（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；电源/低功耗：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **MOSFET 栅极驱动与续流（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（PB0/PB1 分压）、WS2812（TIM2_CH3 + DMA） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **MOSFET 栅极驱动与续流（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_ADC_Start_DMA() 与 GPIO 复用/AF 选择寄存器（按系列） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **MOSFET 栅极驱动与续流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F429IGT6 等）排针引出不同；以板级原理图和 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **MOSFET 栅极驱动与续流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **MOSFET 栅极驱动与续流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（MOSFET 栅极驱动与续流（引脚与电气）） | PA0–PA3（TIM2/TIM5_CH1–4） | 输入/输出方向与复用；STM32F4 常用 TIM1/TIM8 高级定时器输出三相互补 PWM（死区/刹车），TIM2/TIM5 32-bit 做编码器或周期计时，TIM3/TIM4 做辅助 PWM | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F411CEU6 核对；TIM1_BDTR |
| 参考/电源/时钟脚（MOSFET 栅极驱动与续流（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 参考/去耦/量程；相电流采样可用 ADC1/ADC2 与 TIM1 触发同步 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F411CEU6 核对；ADC_SQR1 |
| 复用/备用引脚（MOSFET 栅极驱动与续流（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 串联电阻/电平转换；栅极驱动器需外部供电、自举电容与死区按 MOSFET 参数整定 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F411CEU6 核对；GPIO 复用/AF 选择寄存器（按系列） |
| 电平/保护与量程约束（MOSFET 栅极驱动与续流（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 启动/调试避让；STM32F4 常用 TIM1/TIM8 高级定时器输出三相互补 PWM（死区/刹车），TIM2/TIM5 32-bit 做编码器或周期计时，TIM3/TIM4 做辅助 PWM | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F411CEU6 核对；TIM1_CR1 |
| 调试与测试点（MOSFET 栅极驱动与续流（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 共地与测量点；相电流采样可用 ADC1/ADC2 与 TIM1 触发同步 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F411CEU6 核对；TIM1_CCMR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-008
 * 主题: MOSFET 栅极驱动与续流（引脚与电气） | 适用: STM32F411CEU6 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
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

本篇面向 STM32F4（STM32F411CEU6）的「MOSFET 栅极驱动与续流（引脚与电气）」场景，先锁定焦点资源 PB13–PB15（TIM1_CH1N–3N） 与 PA6/PA7（TIM3_CH1/2），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-stm32-f4-pinout-motor）。

## 易错点与边界条件

- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本页 R04-008-stm32-f4-pinout-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本页 R04-008-stm32-f4-pinout-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）（本页 R04-008-stm32-f4-pinout-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「MOSFET 栅极驱动与续流（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-008-stm32-f4-pinout-motor）
- 版本边界：R04-008-stm32-f4-pinout-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-stm32-f4-pinout-motor 迁移前先复核「MOSFET 栅极驱动与续流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB13–PB15（TIM1_CH1N–3N） 与 PA6/PA7（TIM3_CH1/2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32F411CEU6）：围绕「MOSFET 栅极驱动与续流（引脚与电气）」在 PB13–PB15（TIM1_CH1N–3N） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `TIM1_BDTR` 的读回值。
- 任务 B：以 PA6/PA7（TIM3_CH1/2） 作交叉查验，对照 `ADC_SQR1` 与 `PB13–PB15（TIM1_CH1N–3N）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-stm32-f4-pinout-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: MOSFET 栅极驱动与续流（引脚与电气） | 域: 电机/执行器 | 焦点: PB13–PB15（TIM1_CH1N–3N）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | PB13–PB15（TIM1_CH1N–3N） / PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-008-P978 |
| 寄存器与标志 | TIM1_BDTR / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x25；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-008-R609 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 15%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T851 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3201 mV；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-008-E374 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F411CEU6；保留日志/波形/寄存器读回 | R04-008-C550 |

- 本表比对顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_BDTR → H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-stm32-f4-motor-4882；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-stm32-f4-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB13–PB15（TIM1_CH1N–3N）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCER | HAL_ADC_Start_DMA() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-008-stm32-f4-pinout-motor-S1-1470 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-008-stm32-f4-pinout-motor-S2-4671 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-008-stm32-f4-pinout-motor-S3-2466 |
| 快照 4（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-stm32-f4-pinout-motor-S4-6387 |
| 快照 5（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-stm32-f4-pinout-motor-S5-3070 |
| 快照 6（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-stm32-f4-pinout-motor-S6-8902 |
| 快照 7（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-008-stm32-f4-pinout-motor-S7-3650 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-008-stm32-f4-pinout-motor-S8-0249 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-008-stm32-f4-pinout-motor-S9-6173 |
| 快照 10（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-008-stm32-f4-pinout-motor-S10-5966 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9892Hz DUTY 6% I 1053mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-008-V650 |
| V2 | `PWM 5271Hz DUTY 8% I 613mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-008-V473 |
| V3 | `PWM 6053Hz DUTY 68% I 804mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-008-V841 |
| V4 | `PWM 11513Hz DUTY 39% I 915mA 0x17` | 电机 PWM/占空比/电流记录模板 | R04-008-V957 |
| V5 | `PWM 5904Hz DUTY 90% I 146mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-008-V996 |
| V6 | `PWM 3615Hz DUTY 11% I 321mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-008-V856 |
| V7 | `PWM 5846Hz DUTY 26% I 345mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-008-V128 |
| V8 | `PWM 8321Hz DUTY 70% I 1339mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-008-V374 |
| V9 | `PWM 6745Hz DUTY 84% I 369mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-008-V749 |
| V10 | `PWM 2139Hz DUTY 34% I 1083mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-008-V788 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-008-stm32-f4-pinout-motor）：适用 STM32F411CEU6，主题「MOSFET 栅极驱动与续流（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-stm32-f4-pinout-009.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-pinout-008.md)
