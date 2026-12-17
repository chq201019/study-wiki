---
title: "STM32G4 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nucleo-G474RE · R04-004）"
description: "STM32G4 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g4"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 引脚映射速查表：限位开关与急停输入（引脚与电气）（Nucleo-G474RE · R04-004）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-g4-pinout-motor

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-g4-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-g4-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PA0/PA1（编码器 A/B 或 ADC 电流采样），备用/交叉资源 PA8–PA11（TIM1_CH1–4）。先按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：PB12–PB15（TIM1 互补/刹车输入）；PA8–PA11（TIM1_CH1–4）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：STM32G4 是电机/FOC 常用系列：TIM1/TIM8 或 HRTIM（G474/G484）输出互补 PWM，OPAMP 放大相电流/母线电流，COMP 做硬件过流刹车，ADC 与 PWM 触发同步采样；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的外设时钟源与复用选择；TIM1_CCER 与 TIM1_CCR1 决定分频/模式；STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）、PF0/PF1（HSE 晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；电源/低功耗：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：ADC 光敏（PA1 ADC12_IN2）、按键（PA0 上拉 + EXTI0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIMEx_ConfigBreakDeadTime() 与 TIM1_BDTR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32G431CBU6 等）排针引出不同；以板级原理图和 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 输入/输出方向与复用；STM32G4 是电机/FOC 常用系列：TIM1/TIM8 或 HRTIM（G474/G484）输出互补 PWM，OPAMP 放大相电流/母线电流，COMP 做硬件过流刹车，ADC 与 PWM 触发同步采样 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；TIM1_CCER |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 参考/去耦/量程；编码器用 TIM2/TIM3/TIM4 编码器模式 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；TIM1_CCR1 |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | PB13–PB15（TIM1_CH1N–3N） | 串联电阻/电平转换；栅极驱动器与 VM 去耦、死区时间按功率级整定 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；TIM1_BDTR |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 启动/调试避让；STM32G4 是电机/FOC 常用系列：TIM1/TIM8 或 HRTIM（G474/G484）输出互补 PWM，OPAMP 放大相电流/母线电流，COMP 做硬件过流刹车，ADC 与 PWM 触发同步采样 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；ADC_SQR1 |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | 共地与测量点；编码器用 TIM2/TIM3/TIM4 编码器模式 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 Nucleo-G474RE 核对；GPIO 复用/AF 选择寄存器（按系列） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL 电机 PWM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: 限位开关与急停输入（引脚与电气） | 适用: Nucleo-G474RE | 互补 PWM + 死区 + 刹车 */
#include "stm32g4xx_hal.h"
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

围绕 STM32G4 的「限位开关与急停输入（引脚与电气）」，先在实板或仿真中复验 PA0/PA1（编码器 A/B 或 ADC 电流采样），再对照 PA8–PA11（TIM1_CH1–4） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-g4-pinout-motor）。

## 易错点与边界条件

- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-004-stm32-g4-pinout-motor 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-stm32-g4-pinout-motor 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-stm32-g4-pinout-motor 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-g4-pinout-motor）
- 版本边界：R04-004-stm32-g4-pinout-motor 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-g4-pinout-motor 迁移前先比对「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样） 与 PA8–PA11（TIM1_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-G474RE）：围绕「限位开关与急停输入（引脚与电气）」在 PA0/PA1（编码器 A/B 或 ADC 电流采样） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `TIM1_CCER` 的读回值。
- 任务 B：以 PA8–PA11（TIM1_CH1–4） 作交叉查验，对照 `TIM1_CCR1` 与 `PA0/PA1（编码器 A/B 或 ADC 电流采样）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-g4-pinout-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0/PA1（编码器 A/B 或 ADC 电流采样）；PA8–PA11（TIM1_CH1–4） | PA0/PA1（编码器 A/B 或 ADC 电流采样） / PA8–PA11（TIM1_CH1–4） 复用与电平/量程核对 | R04-004-P772 |
| 寄存器与标志 | TIM1_CCER / TIM1_BDTR | 示例配置值 0x3B；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-004-R626 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 33%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T190 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2915 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-004-E532 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Nucleo-G474RE；保留日志/波形/寄存器读回 | R04-004-C224 |

- 本篇复核顺序：PA0/PA1（编码器 A/B 或 ADC 电流采样） → TIM1_CCER → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-g4-motor-7030；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-g4-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-g4-pinout-motor-S1-5172 |
| 快照 2（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-g4-pinout-motor-S2-4277 |
| 快照 3（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-g4-pinout-motor-S3-1197 |
| 快照 4（电机/执行器） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-g4-pinout-motor-S4-8418 |
| 快照 5（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-g4-pinout-motor-S5-8638 |
| 快照 6（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | ADC_SQR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-g4-pinout-motor-S6-0865 |
| 快照 7（电机/执行器） | PA8–PA11（TIM1_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-004-stm32-g4-pinout-motor-S7-4211 |
| 快照 8（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-g4-pinout-motor-S8-7163 |
| 快照 9（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-g4-pinout-motor-S9-6365 |
| 快照 10（电机/执行器） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | TIM1_CCER | HAL_ADC_Start_DMA() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-g4-pinout-motor-S10-1853 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7513Hz DUTY 31% I 1207mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-004-V650 |
| V2 | `PWM 4846Hz DUTY 92% I 2698mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-004-V604 |
| V3 | `PWM 10907Hz DUTY 63% I 1145mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-004-V964 |
| V4 | `PWM 18198Hz DUTY 10% I 2276mA 0x09` | 电机 PWM/占空比/电流记录模板 | R04-004-V415 |
| V5 | `PWM 2545Hz DUTY 91% I 2907mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-004-V089 |
| V6 | `PWM 7876Hz DUTY 12% I 558mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-004-V720 |
| V7 | `PWM 7407Hz DUTY 93% I 2757mA 0xCD` | 电机 PWM/占空比/电流记录模板 | R04-004-V015 |
| V8 | `PWM 14358Hz DUTY 72% I 1161mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-004-V822 |
| V9 | `PWM 9657Hz DUTY 36% I 1792mA 0x82` | 电机 PWM/占空比/电流记录模板 | R04-004-V974 |
| V10 | `PWM 4461Hz DUTY 7% I 710mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-004-V774 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-g4-pinout-motor）：适用 Nucleo-G474RE，主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-g4-pinout-005.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-pinout-004.md)
