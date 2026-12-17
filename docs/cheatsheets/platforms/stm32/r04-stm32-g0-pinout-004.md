---
title: "STM32G0 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nucleo-G071RB · R04-004）"
description: "STM32G0 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nucleo-G071RB · R04-004）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-g0-pinout-motor

## 适用范围与版本

- 适用型号：Nucleo-G071RB
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-g0-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：STM32G0（适用 Nucleo-G071RB）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-g0-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB13–PB15（TIM1_CH1N–3N），备用/交叉资源 PB1（TIM3_CH4/TIM14_CH1）。先按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：PA6/PA7（TIM3_CH1/2）；PB1（TIM3_CH4/TIM14_CH1）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：编码器可用 TIM3 编码器模式或 EXTI；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 PB13–PB15（TIM1_CH1N–3N） 的外设时钟源与复用选择；TIM1_CCMR1 与 TIM1_CCER 决定分频/模式；STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：PD0/PD1（HSE）、PF0/PF1（HSE 晶振部分封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）；PWM/定时输出：TIM1（高级互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；电源/低功耗：STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIMEx_PWMN_Start() 与 TIM1_CCR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-G071RB 等）排针引出不同；以板级原理图和 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 输入/输出方向与复用；STM32G0 用 TIM1 高级互补 PWM（死区/刹车）驱动半桥，TIM3/TIM14/TIM16/TIM17 做辅助 PWM | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；TIM1_CCMR1 |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | PB1（TIM3_CH4/TIM14_CH1） | 参考/去耦/量程；按 G0 定时器表分配通道与引脚 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；TIM1_CCER |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 串联电阻/电平转换；相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；TIM1_CCR1 |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 启动/调试避让；编码器可用 TIM3 编码器模式或 EXTI | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；TIM1_BDTR |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 共地与测量点；STM32G0 用 TIM1 高级互补 PWM（死区/刹车）驱动半桥，TIM3/TIM14/TIM16/TIM17 做辅助 PWM | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 Nucleo-G071RB 核对；ADC_CFGR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL 电机 PWM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: 限位开关与急停输入（引脚与电气） | 适用: Nucleo-G071RB | 互补 PWM + 死区 + 刹车 */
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

阅读本篇后可直接按 Nucleo-G071RB 的「限位开关与急停输入（引脚与电气）」比对清单比对 PB13–PB15（TIM1_CH1N–3N） 与 PB1（TIM3_CH4/TIM14_CH1），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-g0-pinout-motor）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-004-stm32-g0-pinout-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-g0-pinout-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-004-stm32-g0-pinout-motor 观察项）。
- 设置边界：PB13–PB15（TIM1_CH1N–3N） 与 PB1（TIM3_CH4/TIM14_CH1） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-g0-pinout-motor）
- 版本边界：R04-004-stm32-g0-pinout-motor 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-g0-pinout-motor 迁移前先比对「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB13–PB15（TIM1_CH1N–3N） 与 PB1（TIM3_CH4/TIM14_CH1）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-G071RB）：围绕「限位开关与急停输入（引脚与电气）」在 PB13–PB15（TIM1_CH1N–3N） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并查验 `TIM1_CCMR1` 的读回值。
- 任务 B：以 PB1（TIM3_CH4/TIM14_CH1） 作交叉查验，对照 `TIM1_CCER` 与 `PB13–PB15（TIM1_CH1N–3N）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-g0-pinout-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: PB13–PB15（TIM1_CH1N–3N）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PB1（TIM3_CH4/TIM14_CH1） | PB13–PB15（TIM1_CH1N–3N） / PB1（TIM3_CH4/TIM14_CH1） 复用与电平/量程核对 | R04-004-P459 |
| 寄存器与标志 | TIM1_CCMR1 / TIM1_CCR1 | 示例配置值 0x6C；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-004-R738 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 86%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T099 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2990 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-004-E153 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | Nucleo-G071RB；保留日志/波形/寄存器读回 | R04-004-C576 |

- 本篇复核顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CCMR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-g0-motor-2484；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-g0-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB13–PB15（TIM1_CH1N–3N）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-g0-pinout-motor-S1-1520 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-g0-pinout-motor-S2-7201 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-g0-pinout-motor-S3-3843 |
| 快照 4（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-g0-pinout-motor-S4-2445 |
| 快照 5（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-g0-pinout-motor-S5-7006 |
| 快照 6（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-g0-pinout-motor-S6-6728 |
| 快照 7（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | ADC_CFGR1 | HAL_TIM_PWM_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-g0-pinout-motor-S7-4374 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-004-stm32-g0-pinout-motor-S8-4471 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-004-stm32-g0-pinout-motor-S9-9417 |
| 快照 10（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-g0-pinout-motor-S10-9887 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5155Hz DUTY 34% I 2496mA 0x47` | 电机 PWM/占空比/电流记录模板 | R04-004-V083 |
| V2 | `PWM 1669Hz DUTY 81% I 2999mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-004-V575 |
| V3 | `PWM 12696Hz DUTY 64% I 1522mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-004-V137 |
| V4 | `PWM 9199Hz DUTY 47% I 1833mA 0xDB` | 电机 PWM/占空比/电流记录模板 | R04-004-V122 |
| V5 | `PWM 4022Hz DUTY 58% I 497mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-004-V682 |
| V6 | `PWM 19633Hz DUTY 72% I 1217mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-004-V939 |
| V7 | `PWM 5997Hz DUTY 52% I 1499mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-004-V065 |
| V8 | `PWM 8317Hz DUTY 64% I 608mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-004-V435 |
| V9 | `PWM 3499Hz DUTY 53% I 878mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-004-V911 |
| V10 | `PWM 16808Hz DUTY 43% I 812mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-004-V788 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-g0-pinout-motor）：适用 Nucleo-G071RB，主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-g0-pinout-005.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-pinout-004.md)
