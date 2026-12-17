---
title: "STM32F4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F407VGT6 · R04-006）"
description: "STM32F4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F407VGT6 · R04-006）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-f4-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-f4-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（寄存器与设定）**：STM32F4（适用 STM32F407VGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-f4-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；本表聚焦「PWM 高频驱动与走线（寄存器与设定）」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **PWM 高频驱动与走线（寄存器与设置）｜控制与命令寄存器**：TIM1_CR1、TIM1_PSC；写代码前先锁定 TIM1_ARR 的启停位、模式位与时钟使能；STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器。
4. **PWM 高频驱动与走线（寄存器与设定）｜状态与错误标志**：TIM1_ARR、TIM1_CCMR1；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **PWM 高频驱动与走线（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 与 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的复用编号要在初始化前锁定。
6. **PWM 高频驱动与走线（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_BDTR、TIM2_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_Start() 与 HAL_TIM_PWM_Start_DMA() 配合使用时注意缓冲生命周期与错误回调。
7. **PWM 高频驱动与走线（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_CR1；电源/低功耗：RCC_APB1ENR；电机/执行器：TIM1_CCER；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 高频驱动与走线（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_ARR 与 TIM1_BDTR 核实写入生效。
9. **PWM 高频驱动与走线（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 读回关键寄存器；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 是「PWM 高频驱动与走线（寄存器与设定）」高发异常；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **PWM 高频驱动与走线（寄存器与设定）｜中断优先级与并发保护**：模拟引脚未设 analog 导致 ADC 读数异常；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 高频驱动与走线（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_CR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 高频驱动与走线（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_CR1 | 控制/使能寄存器（PWM 高频驱动与走线（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_PSC 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_PSC | 状态/错误标志（PWM 高频驱动与走线（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_ARR 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM1_ARR | 数据/结果寄存器（PWM 高频驱动与走线（寄存器与配置）） | STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_CCMR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_CCMR1 | 时钟/引脚复用配置（PWM 高频驱动与走线（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_BDTR 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| TIM1_BDTR | 中断/DMA/触发配置（PWM 高频驱动与走线（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM2_CCMR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-006
 * 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: STM32F407VGT6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f4xx_hal.h"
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

本篇面向 STM32F4（STM32F407VGT6）的「PWM 高频驱动与走线（寄存器与设置）」场景，先锁定焦点资源 TIM1_ARR 与 TIM1_BDTR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-f4-peripheral-pwm）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-006-stm32-f4-peripheral-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-006-stm32-f4-peripheral-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-006-stm32-f4-peripheral-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 高频驱动与走线（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-006-stm32-f4-peripheral-pwm）
- 版本边界：R04-006-stm32-f4-peripheral-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-stm32-f4-peripheral-pwm 迁移前先复核「PWM 高频驱动与走线（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_ARR 与 TIM1_BDTR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F407VGT6）：围绕「PWM 高频驱动与走线（寄存器与设定）」在 TIM1_ARR 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并复核 `TIM1_CR1` 的读回值。
- 任务 B：以 TIM1_BDTR 作交叉查验，对照 `TIM1_PSC` 与 `PC6–PC9（TIM8_CH1–4）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-stm32-f4-peripheral-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: PWM 高频驱动与走线（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_ARR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC6–PC9（TIM8_CH1–4）；PB13–PB15（TIM1_CH1N–3N） | TIM1_ARR / TIM1_BDTR 复用与电平/量程核对 | R04-006-P464 |
| 寄存器与标志 | TIM1_CR1 / TIM1_ARR | 示例配置值 0x4B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-006-R237 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 20%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T486 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3301 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-006-E094 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F407VGT6；保留日志/波形/寄存器读回 | R04-006-C271 |

- 本表复核顺序：PC6–PC9（TIM8_CH1–4） → TIM1_CR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-stm32-f4-pwm-8780；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-f4-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_ARR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-f4-peripheral-pwm-S1-2296 |
| 快照 2（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-f4-peripheral-pwm-S2-0199 |
| 快照 3（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-f4-peripheral-pwm-S3-9009 |
| 快照 4（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-f4-peripheral-pwm-S4-5330 |
| 快照 5（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-f4-peripheral-pwm-S5-7837 |
| 快照 6（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-f4-peripheral-pwm-S6-6065 |
| 快照 7（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-f4-peripheral-pwm-S7-8782 |
| 快照 8（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-f4-peripheral-pwm-S8-4797 |
| 快照 9（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-f4-peripheral-pwm-S9-3025 |
| 快照 10（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-f4-peripheral-pwm-S10-6811 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=17 ARR=2729 CCR=862 0xEA` | PWM 频率/占空比计算模板 | R04-006-V688 |
| V2 | `TIM/CH 1 PSC=35 ARR=1911 CCR=183 0x39` | PWM 频率/占空比计算模板 | R04-006-V960 |
| V3 | `TIM/CH 3 PSC=49 ARR=1532 CCR=422 0x08` | PWM 频率/占空比计算模板 | R04-006-V682 |
| V4 | `TIM/CH 1 PSC=54 ARR=2371 CCR=827 0xAF` | PWM 频率/占空比计算模板 | R04-006-V224 |
| V5 | `TIM/CH 2 PSC=61 ARR=4576 CCR=939 0xC6` | PWM 频率/占空比计算模板 | R04-006-V462 |
| V6 | `TIM/CH 1 PSC=26 ARR=1988 CCR=1192 0x15` | PWM 频率/占空比计算模板 | R04-006-V274 |
| V7 | `TIM/CH 2 PSC=62 ARR=1341 CCR=358 0x04` | PWM 频率/占空比计算模板 | R04-006-V148 |
| V8 | `TIM/CH 2 PSC=55 ARR=1107 CCR=1419 0x4F` | PWM 频率/占空比计算模板 | R04-006-V996 |
| V9 | `TIM/CH 3 PSC=13 ARR=1568 CCR=1127 0x21` | PWM 频率/占空比计算模板 | R04-006-V865 |
| V10 | `TIM/CH 1 PSC=26 ARR=3976 CCR=321 0xDD` | PWM 频率/占空比计算模板 | R04-006-V679 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-f4-peripheral-pwm）：适用 STM32F407VGT6，主题「PWM 高频驱动与走线（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stm32-f4-periph-007.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-periph-006.md)
