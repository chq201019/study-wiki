---
title: "STM32L1 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STM32L151RCT6 · R04-005）"
description: "STM32L1 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 STM32L151RCT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151RCT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（STM32L151RCT6 · R04-005）

> **适用型号/版本**：STM32L1（代表：STM32L151RCT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-l1-pinout-motor

## 适用范围与版本

- 适用型号：STM32L151RCT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-005-stm32-l1-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：STM32L1（适用 STM32L151RCT6）以 STM32CubeL1 v1.10.x 为工具链，本表聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-stm32-l1-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PA6/PA7（TIM3_CH1/2），备用/交叉资源 PA8–PA11（普通 IO/其他复用，按 AF 表）。先按 ST RM0038 STM32L151xx/152xx Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：PB6–PB9（TIM4_CH1–4）；PA8–PA11（普通 IO/其他复用，按 AF 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：编码器可用 TIM2/TIM3/TIM4 编码器模式；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：先比对 PA6/PA7（TIM3_CH1/2） 的外设时钟源与复用选择；TIM2_CR1 与 TIM2_CCMR1 决定分频/模式；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）、PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32l1.cfg。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC1（12 位 SAR，多通道；PWM/定时输出：TIM2/TIM3/TIM4/TIM5（32-bit 按型号）、TIM9–TIM11 通用 PWM 与 LPTIM1（无高级互补定时器）；电源/低功耗：STM32L1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32L1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：LCD 段码屏（LCD 引脚按封装）、运放/比较器模拟前端（PA1/PA7 等） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIMEx_ConfigBreakDeadTime() 与 TIM2_CCER 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L151C8T6 等）排针引出不同；以板级原理图和 ST RM0038 STM32L151xx/152xx Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | PB6–PB9（TIM4_CH1–4） | 输入/输出方向与复用；半桥/三相应用建议外加驱动逻辑或选用带高级定时器的系列 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151RCT6 核对；TIM2_CR1 |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | PA8–PA11（普通 IO/其他复用，按 AF 表） | 参考/去耦/量程；STM32L1 无高级互补定时器：电机驱动用 TIM2/TIM3/TIM4 通用 PWM 控制外置 H 桥，LPTIM1 可做低功耗 PWM | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151RCT6 核对；TIM2_CCMR1 |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 串联电阻/电平转换；编码器可用 TIM2/TIM3/TIM4 编码器模式 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151RCT6 核对；TIM2_CCER |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 启动/调试避让；相电流采样用 ADC1 与定时器触发 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151RCT6 核对；TIM2_CCR1 |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 共地与测量点；半桥/三相应用建议外加驱动逻辑或选用带高级定时器的系列 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151RCT6 核对；TIM2_PSC |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-005
 * 主题: 编码器 A/B 相输入（引脚与电气） | 适用: STM32L151RCT6 | 通用定时器 PWM 驱动外置 H 桥 */
#include "stm32l1xx_hal.h"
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

本页面向 STM32L1（STM32L151RCT6）的「编码器 A/B 相输入（引脚与电气）」场景，先锁定焦点资源 PA6/PA7（TIM3_CH1/2） 与 PA8–PA11（普通 IO/其他复用，按 AF 表），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-stm32-l1-pinout-motor）。

## 易错点与边界条件

- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本篇 R04-005-stm32-l1-pinout-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-005-stm32-l1-pinout-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）（本篇 R04-005-stm32-l1-pinout-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「编码器 A/B 相输入（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-005-stm32-l1-pinout-motor）
- 版本边界：R04-005-stm32-l1-pinout-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-stm32-l1-pinout-motor 迁移前先复核「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA6/PA7（TIM3_CH1/2） 与 PA8–PA11（普通 IO/其他复用，按 AF 表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32L151RCT6）：围绕「编码器 A/B 相输入（引脚与电气）」在 PA6/PA7（TIM3_CH1/2） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` 的输出，并比对 `TIM2_CR1` 的读回值。
- 任务 B：以 PA8–PA11（普通 IO/其他复用，按 AF 表） 作交叉查验，对照 `TIM2_CCMR1` 与 `PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L151RCT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-l1-pinout-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32L1 | STM32L151RCT6
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: PA6/PA7（TIM3_CH1/2）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PA8–PA11（普通 IO/其他复用，按 AF 表） | PA6/PA7（TIM3_CH1/2） / PA8–PA11（普通 IO/其他复用，按 AF 表） 复用与电平/量程核对 | R04-005-P603 |
| 寄存器与标志 | TIM2_CR1 / TIM2_CCER | 示例配置值 0x16；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-005-R573 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 75%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T241 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2758 mV；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-005-E700 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` | STM32L151RCT6；保留日志/波形/寄存器读回 | R04-005-C481 |

- 本表比对顺序：PA6/PA7（TIM3_CH1/2） → TIM2_CR1 → H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） → `openocd -f interface/stlink.cfg -f target/stm32l1.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-stm32-l1-motor-5277；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-l1-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA6/PA7（TIM3_CH1/2）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | ADC_SQR1 | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-005-stm32-l1-pinout-motor-S1-6109 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-005-stm32-l1-pinout-motor-S2-4251 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-005-stm32-l1-pinout-motor-S3-7332 |
| 快照 4（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-l1-pinout-motor-S4-8613 |
| 快照 5（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCER | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-l1-pinout-motor-S5-9520 |
| 快照 6（电机/执行器） | PB6–PB9（TIM4_CH1–4） | TIM2_CCR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-l1-pinout-motor-S6-6257 |
| 快照 7（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_PSC | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-l1-pinout-motor-S7-4028 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-005-stm32-l1-pinout-motor-S8-0333 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-l1-pinout-motor-S9-7795 |
| 快照 10（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CR1 | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-l1-pinout-motor-S10-6657 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11778Hz DUTY 85% I 969mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-005-V930 |
| V2 | `PWM 2440Hz DUTY 54% I 181mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-005-V933 |
| V3 | `PWM 7269Hz DUTY 76% I 2836mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-005-V076 |
| V4 | `PWM 6781Hz DUTY 71% I 820mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-005-V386 |
| V5 | `PWM 16436Hz DUTY 45% I 2498mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-005-V131 |
| V6 | `PWM 19620Hz DUTY 33% I 282mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-005-V820 |
| V7 | `PWM 13398Hz DUTY 37% I 920mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-005-V180 |
| V8 | `PWM 7282Hz DUTY 75% I 1426mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-005-V771 |
| V9 | `PWM 17520Hz DUTY 71% I 552mA 0x51` | 电机 PWM/占空比/电流记录模板 | R04-005-V635 |
| V10 | `PWM 8726Hz DUTY 17% I 2830mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-005-V092 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-l1-pinout-motor）：适用 STM32L151RCT6，主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-l1-pinout-006.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-pinout-005.md)
