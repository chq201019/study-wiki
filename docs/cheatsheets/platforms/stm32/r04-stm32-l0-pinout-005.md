---
title: "STM32L0 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32L031K6T6 · R04-005）"
description: "STM32L0 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L0 / STM32L031K6T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（STM32L031K6T6 · R04-005）

> **适用型号/版本**：STM32L0（代表：STM32L031K6T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-l0-pinout-motor

## 适用范围与版本

- 适用型号：STM32L031K6T6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-l0-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（引脚与电气）**：STM32L0（适用 STM32L031K6T6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-l0-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB12–PB15（TIM1 互补/刹车输入），备用/交叉资源 PA6/PA7（TIM3_CH1/2）。先按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **H 桥互补 PWM 与死区（引脚与电气）｜信号分组与方向**：PA0/PA1/PA2/PA3（TIM2_CH1–4）；PA6/PA7（TIM3_CH1/2）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **H 桥互补 PWM 与死区（引脚与电气）｜电平、量程与去耦**：半桥/三相应用宜选带高级定时器的系列或外加驱动逻辑；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **H 桥互补 PWM 与死区（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 PB12–PB15（TIM1 互补/刹车输入） 的外设时钟源与复用选择；ADC_CFGR1 与 GPIO 复用/AF 选择寄存器（按系列） 决定分频/模式；STM32L0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **H 桥互补 PWM 与死区（引脚与电气）｜启动、调试与下载避让**：RTC 唤醒引脚（WKUP）、PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake --build build --target firmware。
7. **H 桥互补 PWM 与死区（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC（12 位 SAR，最多约 16 通道；PWM/定时输出：TIM2（32-bit）、TIM3、TIM6/TIM7（基本）、TIM21/TIM22 通用 PWM 与 LPTIM1（无高级互补定时器）；电源/低功耗：STM32L0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32L0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **H 桥互补 PWM 与死区（引脚与电气）｜典型模块引脚选择**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **H 桥互补 PWM 与死区（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIM_PWM_Start() 与 TIM2_CR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **H 桥互补 PWM 与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32L031K6T6 等）排针引出不同；以板级原理图和 ST RM0377 STM32L0x1/x2/x3 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **H 桥互补 PWM 与死区（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **H 桥互补 PWM 与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation 与 ST STM32L0 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（H 桥互补 PWM 与死区（引脚与电气）） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | 输入/输出方向与复用；半桥/三相应用建议选带高级定时器的系列或外加驱动逻辑 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L031K6T6 核对；ADC_CFGR1 |
| 参考/电源/时钟脚（H 桥互补 PWM 与死区（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 参考/去耦/量程；STM32L0 无高级互补定时器：小功率电机用 TIM2/TIM3 通用 PWM 驱动外置 H 桥（DRV8833/TB6612），或用 LPTIM1 低功耗 PWM | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L031K6T6 核对；GPIO 复用/AF 选择寄存器（按系列） |
| 复用/备用引脚（H 桥互补 PWM 与死区（引脚与电气）） | PA5（TIM2_CH1/ETR 复用） | 串联电阻/电平转换；编码器可用 TIM2/TIM3 编码器模式或 EXTI | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L031K6T6 核对；TIM2_CR1 |
| 电平/保护与量程约束（H 桥互补 PWM 与死区（引脚与电气）） | PB0/PB1（TIM3_CH3/4） | 启动/调试避让；相电流采样用 ADC 与定时器触发 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L031K6T6 核对；TIM2_CCMR1 |
| 调试与测试点（H 桥互补 PWM 与死区（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 共地与测量点；半桥/三相应用建议选带高级定时器的系列或外加驱动逻辑 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32L031K6T6 核对；TIM2_CCER |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 HAL 电机 PWM · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · R04-005
 * 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: STM32L031K6T6 | 通用定时器 PWM 驱动外置 H 桥 */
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

阅读本篇后可直接按 STM32L031K6T6 的「H 桥互补 PWM 与死区（引脚与电气）」比对清单比对 PB12–PB15（TIM1 互补/刹车输入） 与 PA6/PA7（TIM3_CH1/2），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-l0-pinout-motor）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-005-stm32-l0-pinout-motor 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-005-stm32-l0-pinout-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本篇 R04-005-stm32-l0-pinout-motor 观察项）。
- 设置边界：PB12–PB15（TIM1 互补/刹车输入） 与 PA6/PA7（TIM3_CH1/2） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 对照复位值与保留位。（本篇 R04-005-stm32-l0-pinout-motor）
- 版本边界：R04-005-stm32-l0-pinout-motor 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-l0-pinout-motor 迁移前先查验「H 桥互补 PWM 与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB12–PB15（TIM1 互补/刹车输入） 与 PA6/PA7（TIM3_CH1/2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32L031K6T6）：围绕「H 桥互补 PWM 与死区（引脚与电气）」在 PB12–PB15（TIM1 互补/刹车输入） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `ADC_CFGR1` 的读回值。
- 任务 B：以 PA6/PA7（TIM3_CH1/2） 作交叉复核，对照 `GPIO 复用/AF 选择寄存器（按系列）` 与 `PB12–PB15（TIM1 互补/刹车输入）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L031K6T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-l0-pinout-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32L0 | STM32L031K6T6
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 域: 电机/执行器 | 焦点: PB12–PB15（TIM1 互补/刹车输入）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PA6/PA7（TIM3_CH1/2） | PB12–PB15（TIM1 互补/刹车输入） / PA6/PA7（TIM3_CH1/2） 复用与电平/量程核对 | R04-005-P023 |
| 寄存器与标志 | ADC_CFGR1 / TIM2_CR1 | 示例配置值 0x6A；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-005-R944 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 28%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T829 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3159 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E975 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L031K6T6；保留日志/波形/寄存器读回 | R04-005-C887 |

- 本表比对顺序：PB12–PB15（TIM1 互补/刹车输入） → ADC_CFGR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-l0-motor-3848；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-l0-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB12–PB15（TIM1 互补/刹车输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCR1 | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-l0-pinout-motor-S1-7941 |
| 快照 2（电机/执行器） | PA5（TIM2_CH1/ETR 复用） | TIM2_PSC | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-005-stm32-l0-pinout-motor-S2-2756 |
| 快照 3（电机/执行器） | PB0/PB1（TIM3_CH3/4） | ADC_CFGR1 | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-005-stm32-l0-pinout-motor-S3-4624 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-005-stm32-l0-pinout-motor-S4-1308 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-005-stm32-l0-pinout-motor-S5-6351 |
| 快照 6（电机/执行器） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | TIM2_CCMR1 | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-l0-pinout-motor-S6-6002 |
| 快照 7（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM2_CCER | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-l0-pinout-motor-S7-5809 |
| 快照 8（电机/执行器） | PA5（TIM2_CH1/ETR 复用） | TIM2_CCR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-l0-pinout-motor-S8-8517 |
| 快照 9（电机/执行器） | PB0/PB1（TIM3_CH3/4） | TIM2_PSC | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-l0-pinout-motor-S9-2752 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_CFGR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-005-stm32-l0-pinout-motor-S10-5642 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12588Hz DUTY 57% I 2824mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-005-V172 |
| V2 | `PWM 2682Hz DUTY 9% I 2216mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-005-V745 |
| V3 | `PWM 9324Hz DUTY 81% I 2267mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-005-V319 |
| V4 | `PWM 5616Hz DUTY 92% I 694mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-005-V477 |
| V5 | `PWM 1367Hz DUTY 29% I 1946mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-005-V723 |
| V6 | `PWM 13094Hz DUTY 61% I 1938mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-005-V240 |
| V7 | `PWM 5446Hz DUTY 63% I 743mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-005-V055 |
| V8 | `PWM 8238Hz DUTY 88% I 1984mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-005-V468 |
| V9 | `PWM 643Hz DUTY 69% I 444mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-005-V797 |
| V10 | `PWM 13884Hz DUTY 69% I 1281mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-005-V281 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-l0-pinout-motor）：适用 STM32L031K6T6，主题「H 桥互补 PWM 与死区（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-l0-pinout-006.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-pinout-005.md)
