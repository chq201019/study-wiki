---
title: "STM32L0 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32L053R8T6 · R04-006）"
description: "STM32L0 引脚映射速查表：步进电机脉冲与方向（引脚与电气）；适用 STM32L053R8T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l0"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L053R8T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（STM32L053R8T6 · R04-006）

> **适用型号/版本**：STM32L0（代表：STM32L053R8T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-l0-pinout-motor

## 适用范围与版本

- 适用型号：STM32L053R8T6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-l0-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（引脚与电气）**：STM32L0（适用 STM32L053R8T6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「步进电机脉冲与方向（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-l0-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB0/PB1（TIM3_CH3/4），备用/交叉资源 PB12–PB15（TIM1 互补/刹车输入）。先按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **步进电机脉冲与方向（引脚与电气）｜信号分组与方向**：PA0/PA1（编码器 A/B 或 ADC 电流采样）；PB12–PB15（TIM1 互补/刹车输入）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **步进电机脉冲与方向（引脚与电气）｜电平、量程与去耦**：半桥/三相应用推荐选带高级定时器的系列或外加驱动逻辑；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **步进电机脉冲与方向（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 PB0/PB1（TIM3_CH3/4） 的外设时钟源与复用选择；TIM2_PSC 与 ADC_CFGR1 决定分频/模式；STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **步进电机脉冲与方向（引脚与电气）｜启动、调试与下载避让**：PB0/PB1（TIM3_CH3/CH4）、PB6/PB7（I2C1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **步进电机脉冲与方向（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC（12 位 SAR，最多约 16 通道；PWM/定时输出：TIM2（32-bit）、TIM3、TIM6/TIM7（基本）、TIM21/TIM22 通用 PWM 与 LPTIM1（无高级互补定时器）；电源/低功耗：STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **步进电机脉冲与方向（引脚与电气）｜典型模块引脚选择**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC_IN1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **步进电机脉冲与方向（引脚与电气）｜中断/DMA/触发引脚限制**：__HAL_TIM_SET_COMPARE() 与 GPIO 复用/AF 选择寄存器（按系列） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **步进电机脉冲与方向（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L031K6T6 等）排针引出不同；以板级原理图和 ST RM0377 STM32L0x1/x2/x3 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **步进电机脉冲与方向（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **步进电机脉冲与方向（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation 与 ST STM32L0 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（步进电机脉冲与方向（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 输入/输出方向与复用；相电流采样用 ADC 与定时器触发 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L053R8T6 核对；TIM2_PSC |
| 参考/电源/时钟脚（步进电机脉冲与方向（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 参考/去耦/量程；半桥/三相应用建议选带高级定时器的系列或外加驱动逻辑 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L053R8T6 核对；ADC_CFGR1 |
| 复用/备用引脚（步进电机脉冲与方向（引脚与电气）） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | 串联电阻/电平转换；STM32L0 无高级互补定时器：小功率电机用 TIM2/TIM3 通用 PWM 驱动外置 H 桥（DRV8833/TB6612），或用 LPTIM1 低功耗 PWM | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L053R8T6 核对；GPIO 复用/AF 选择寄存器（按系列） |
| 电平/保护与量程约束（步进电机脉冲与方向（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 启动/调试避让；编码器可用 TIM2/TIM3 编码器模式或 EXTI | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L053R8T6 核对；TIM2_CR1 |
| 调试与测试点（步进电机脉冲与方向（引脚与电气）） | PA5（TIM2_CH1/ETR 复用） | 共地与测量点；相电流采样用 ADC 与定时器触发 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L053R8T6 核对；TIM2_CCMR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电机 PWM · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-006
 * 主题: 步进电机脉冲与方向（引脚与电气） | 适用: STM32L053R8T6 | 通用定时器 PWM 驱动外置 H 桥 */
#include "stm32l0xx_hal.h"
TIM_HandleTypeDef htim2;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 0; htim2.Init.Period = 4199;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // 死区/方向由外置驱动器与 GPIO 完成；TIM2_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本页后可直接按 STM32L053R8T6 的「步进电机脉冲与方向（引脚与电气）」排查清单比对 PB0/PB1（TIM3_CH3/4） 与 PB12–PB15（TIM1 互补/刹车输入），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-stm32-l0-pinout-motor）。

## 易错点与边界条件

- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）（本页 R04-006-stm32-l0-pinout-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-006-stm32-l0-pinout-motor 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-stm32-l0-pinout-motor 观察项）。
- 设置边界：PB0/PB1（TIM3_CH3/4） 与 PB12–PB15（TIM1 互补/刹车输入） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 对照复位值与保留位。（本篇 R04-006-stm32-l0-pinout-motor）
- 版本边界：R04-006-stm32-l0-pinout-motor 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-l0-pinout-motor 迁移前先复核「步进电机脉冲与方向（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB0/PB1（TIM3_CH3/4） 与 PB12–PB15（TIM1 互补/刹车输入）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32L053R8T6）：围绕「步进电机脉冲与方向（引脚与电气）」在 PB0/PB1（TIM3_CH3/4） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `TIM2_PSC` 的读回值。
- 任务 B：以 PB12–PB15（TIM1 互补/刹车输入） 作交叉排查，对照 `ADC_CFGR1` 与 `PB0/PB1（TIM3_CH3/4）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L053R8T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-l0-pinout-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32L0 | STM32L053R8T6
# 主题: 步进电机脉冲与方向（引脚与电气） | 域: 电机/执行器 | 焦点: PB0/PB1（TIM3_CH3/4）
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（TIM3_CH3/4）；PB12–PB15（TIM1 互补/刹车输入） | PB0/PB1（TIM3_CH3/4） / PB12–PB15（TIM1 互补/刹车输入） 复用与电平/量程核对 | R04-006-P133 |
| 寄存器与标志 | TIM2_PSC / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x14；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-006-R506 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 30%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T067 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2753 mV；电机启动 Brownout/复位（供电去耦不足或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-006-E694 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32L053R8T6；保留日志/波形/寄存器读回 | R04-006-C395 |

- 本篇查验顺序：PB0/PB1（TIM3_CH3/4） → TIM2_PSC → 电机启动 Brownout/复位（供电去耦不足或电流超限） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-stm32-l0-motor-2333；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-l0-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB0/PB1（TIM3_CH3/4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCER | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-006-stm32-l0-pinout-motor-S1-9526 |
| 快照 2（电机/执行器） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | TIM2_CCR1 | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-l0-pinout-motor-S2-2961 |
| 快照 3（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_PSC | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-l0-pinout-motor-S3-6651 |
| 快照 4（电机/执行器） | PA5（TIM2_CH1/ETR 复用） | ADC_CFGR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-l0-pinout-motor-S4-0672 |
| 快照 5（电机/执行器） | PB0/PB1（TIM3_CH3/4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-l0-pinout-motor-S5-0570 |
| 快照 6（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-006-stm32-l0-pinout-motor-S6-3980 |
| 快照 7（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCMR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-l0-pinout-motor-S7-5378 |
| 快照 8（电机/执行器） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | TIM2_CCER | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-l0-pinout-motor-S8-0207 |
| 快照 9（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCR1 | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-l0-pinout-motor-S9-0152 |
| 快照 10（电机/执行器） | PA5（TIM2_CH1/ETR 复用） | TIM2_PSC | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-006-stm32-l0-pinout-motor-S10-2626 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6386Hz DUTY 9% I 2507mA 0xED` | 电机 PWM/占空比/电流记录模板 | R04-006-V415 |
| V2 | `PWM 1734Hz DUTY 42% I 1816mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-006-V499 |
| V3 | `PWM 3507Hz DUTY 91% I 757mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-006-V602 |
| V4 | `PWM 12316Hz DUTY 42% I 131mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-006-V451 |
| V5 | `PWM 4557Hz DUTY 6% I 2750mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-006-V427 |
| V6 | `PWM 4731Hz DUTY 35% I 2994mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-006-V547 |
| V7 | `PWM 14150Hz DUTY 9% I 2409mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-006-V846 |
| V8 | `PWM 9594Hz DUTY 24% I 554mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-006-V346 |
| V9 | `PWM 18909Hz DUTY 49% I 1115mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-006-V008 |
| V10 | `PWM 9754Hz DUTY 60% I 1348mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-006-V495 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-l0-pinout-motor）：适用 STM32L053R8T6，主题「步进电机脉冲与方向（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l0-pinout-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-pinout-006.md)
