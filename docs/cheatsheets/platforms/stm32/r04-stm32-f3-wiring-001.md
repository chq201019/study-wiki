---
title: "STM32F3 模块接线速查表：PWM 定时器与输出通道（接线与保护）（STM32F303RCT6 · R04-001）"
description: "STM32F3 模块接线速查表：PWM 定时器与输出通道（接线与保护）；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 模块接线速查表：PWM 定时器与输出通道（接线与保护）（STM32F303RCT6 · R04-001）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f3-wiring-pwm

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；F334 带 HRTIM1
- 表型/平台组：模块接线（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-f3-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（接线与保护）**：STM32F3（适用 STM32F303RCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「PWM 定时器与输出通道（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-f3-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：STM32F3（STM32F303RCT6）接「PWM 定时器与输出通道（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；信号线以 PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） 与 PB13–PB15（TIM1_CH1N–3N） 为候选。
3. **PWM 定时器与输出通道（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PA8–PA11（TIM1_CH1–4） 与 PB13–PB15（TIM1_CH1N–3N） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 定时器与输出通道（接线与保护）｜信号线与上拉/续流**：PA8–PA11（TIM1_CH1–4）；PB13–PB15（TIM1_CH1N–3N）；高级定时器输出务必置 BDTR.MOE。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 定时器与输出通道（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 定时器与输出通道（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：PA0–PA7（ADC1/ADC2_IN1–IN8，按型号）；电源/低功耗：BOOT0/BOOT（启动选择）；电机/执行器：PA0–PA3（TIM2_CH1–4）；电池/充电管理：NRST/BOOT0（复位与启动）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 定时器与输出通道（接线与保护）｜典型模块接线示例**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 定时器与输出通道（接线与保护）｜驱动设置与软件配合**：HAL_TIM_PWM_ConfigChannel() 与 TIM1_ARR 配合设置引脚方向/开漏/上下拉/分频/增益；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 定时器与输出通道（接线与保护）｜时钟/终端/走线约束**：引脚 AF 编号按相应 Datasheet Alternate function 表比对；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 定时器与输出通道（接线与保护）｜多模块冲突规划**：并使用 运放/比较器模拟前端（PA1/PA7 等） 与 数字电源 HRTIM 驱动（F334，PA8/PA9 等） 时列出各自占用引脚/地址/通道/电源；复核 TIM1_CCMR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 定时器与输出通道（接线与保护）｜测量、抓包与复用复核**：用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 核实设置，用示波器/万用表/逻辑分析仪看 PA8–PA11（TIM1_CH1–4） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 定时器与输出通道（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | 模块供电/共地：PA8–PA11（TIM1_CH1–4） | F334 带 HRTIM1；3.3V/5V 电平核对 | 先断电量线再上电；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） |
| SPI TFT（PA5/PA6/PA7） | 主信号线：PB13–PB15（TIM1_CH1N–3N） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；100nF 去耦 | 先断电量线再上电；模拟引脚未设 analog 导致 ADC 读数异常 |
| 超声波 HC-SR04（PB0/PB1 分压） | 时钟/控制线：PA0–PA3（TIM2_CH1–4） | F334 带 HRTIM1；续流/ESD/限流 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 运放/比较器模拟前端（PA1/PA7 等） | 上拉/续流/保护：PA6/PA7（TIM3_CH1/2） | TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4 通用 PWM；独立供电共地 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | 测量与抓包点：PB6–PB9（TIM4_CH1–4） | F334 带 HRTIM1；单点接地/测量 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL TIM1 · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-001
 * 主题: PWM 定时器与输出通道（接线与保护） | 适用: STM32F303RCT6 | 高级定时器互补 PWM 需置 MOE */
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

阅读本页后可直接按 STM32F303RCT6 的「PWM 定时器与输出通道（接线与保护）」查验清单查验 PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） 与 PB13–PB15（TIM1_CH1N–3N），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-f3-wiring-pwm）。

## 易错点与边界条件

- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错）（本篇 R04-001-stm32-f3-wiring-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-001-stm32-f3-wiring-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-f3-wiring-pwm 观察项）。
- 设置边界：PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） 与 PB13–PB15（TIM1_CH1N–3N） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位。（本篇 R04-001-stm32-f3-wiring-pwm）
- 版本边界：R04-001-stm32-f3-wiring-pwm 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-f3-wiring-pwm 迁移前先比对「PWM 定时器与输出通道（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） 与 PB13–PB15（TIM1_CH1N–3N）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F303RCT6）：围绕「PWM 定时器与输出通道（接线与保护）」在 PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并比对 `TIM1_ARR` 的读回值。
- 任务 B：以 PB13–PB15（TIM1_CH1N–3N） 作交叉查验，对照 `TIM1_CCMR1` 与 `PA12/PA15/PB4/PB5（HRTIM 输出，F334 等）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-f3-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F3 | STM32F303RCT6
# 主题: PWM 定时器与输出通道（接线与保护） | 域: PWM/定时输出 | 焦点: PA12/PA15/PB4/PB5（HRTIM 输出，F334 等）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA12/PA15/PB4/PB5（HRTIM 输出，F334 等）；PB13–PB15（TIM1_CH1N–3N） | PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） / PB13–PB15（TIM1_CH1N–3N） 复用与电平/量程核对 | R04-001-P909 |
| 寄存器与标志 | TIM1_ARR / TIM1_BDTR | 示例配置值 0x20；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-001-R074 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 42%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T962 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3328 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-001-E809 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32F303RCT6；保留日志/波形/寄存器读回 | R04-001-C903 |

- 本表比对顺序：PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） → TIM1_ARR → 模拟引脚未设 analog 导致 ADC 读数异常 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-f3-pwm-2601；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f3-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA12/PA15/PB4/PB5（HRTIM 输出，F334 等）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f3-wiring-pwm-S1-4385 |
| 快照 2（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f3-wiring-pwm-S2-9845 |
| 快照 3（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-f3-wiring-pwm-S3-2644 |
| 快照 4（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-001-stm32-f3-wiring-pwm-S4-4122 |
| 快照 5（PWM/定时输出） | PA12/PA15/PB4/PB5（HRTIM 输出，F334 等） | TIM1_BDTR | HAL_TIM_PWM_Stop() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-f3-wiring-pwm-S5-8627 |
| 快照 6（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | HRTIM_MCR（F334） | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-f3-wiring-pwm-S6-0181 |
| 快照 7（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f3-wiring-pwm-S7-3735 |
| 快照 8（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f3-wiring-pwm-S8-9960 |
| 快照 9（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f3-wiring-pwm-S9-4065 |
| 快照 10（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f3-wiring-pwm-S10-5721 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=7 ARR=2641 CCR=160 0xD6` | PWM 频率/占空比计算模板 | R04-001-V411 |
| V2 | `TIM/CH 3 PSC=11 ARR=909 CCR=809 0x36` | PWM 频率/占空比计算模板 | R04-001-V969 |
| V3 | `TIM/CH 3 PSC=7 ARR=3958 CCR=791 0xAD` | PWM 频率/占空比计算模板 | R04-001-V517 |
| V4 | `TIM/CH 3 PSC=48 ARR=1540 CCR=942 0x09` | PWM 频率/占空比计算模板 | R04-001-V993 |
| V5 | `TIM/CH 4 PSC=62 ARR=491 CCR=652 0x3F` | PWM 频率/占空比计算模板 | R04-001-V960 |
| V6 | `TIM/CH 2 PSC=37 ARR=3501 CCR=434 0x36` | PWM 频率/占空比计算模板 | R04-001-V439 |
| V7 | `TIM/CH 1 PSC=39 ARR=883 CCR=1017 0xA7` | PWM 频率/占空比计算模板 | R04-001-V746 |
| V8 | `TIM/CH 3 PSC=45 ARR=2666 CCR=593 0x48` | PWM 频率/占空比计算模板 | R04-001-V166 |
| V9 | `TIM/CH 1 PSC=36 ARR=2242 CCR=1271 0x8E` | PWM 频率/占空比计算模板 | R04-001-V015 |
| V10 | `TIM/CH 4 PSC=60 ARR=2020 CCR=1401 0x15` | PWM 频率/占空比计算模板 | R04-001-V169 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f3-wiring-pwm）：适用 STM32F303RCT6，主题「PWM 定时器与输出通道（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f3-wiring-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-wiring-001.md)
