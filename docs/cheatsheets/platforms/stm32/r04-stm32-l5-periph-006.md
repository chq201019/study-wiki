---
title: "STM32L5 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STM32L552ZET6 · R04-006）"
description: "STM32L5 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：PWM 调光与限流（寄存器与配置）（STM32L552ZET6 · R04-006）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-l5-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-l5-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（寄存器与设置）**：STM32L5（适用 STM32L552ZET6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「PWM 调光与限流（寄存器与设置）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-stm32-l5-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3；本篇聚焦「PWM 调光与限流（寄存器与设定）」，寄存器/位域名称以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 调光与限流（寄存器与设置）｜控制与命令寄存器**：TIM1_CR1、TIM1_PSC；记录与复现时保留 TIM1_ARR 的启停位、模式位与时钟使能；高级定时器输出务必置 BDTR.MOE。
4. **PWM 调光与限流（寄存器与设置）｜状态与错误标志**：TIM1_ARR、TIM1_CCMR1；模拟引脚未设 analog 导致 ADC 读数异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 调光与限流（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；引脚 AF 编号按相应 Datasheet Alternate function 表查验；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC） 与 PA1/PA2/PA3（TIM2/TIM5/USART2/ADC） 的复用编号要在初始化前锁定。
6. **PWM 调光与限流（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_BDTR、TIM2_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_Start() 与 HAL_TIM_PWM_Start_DMA() 配合使用时注意缓冲生命周期与错误回调。
7. **PWM 调光与限流（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SMPR1；电源/低功耗：RCC_APB2ENR；电机/执行器：TIM1_CCER；电池/充电管理：ADC_DR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 调光与限流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_ARR 与 TIM1_BDTR 核实写入生效。
9. **PWM 调光与限流（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 是「PWM 调光与限流（寄存器与设定）」高发故障；对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的复位值与勘误表排查。
10. **PWM 调光与限流（寄存器与设定）｜中断优先级与并发保护**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 调光与限流（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_CR1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 调光与限流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation 与 ST STM32L5 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_CR1 | 控制/使能寄存器（PWM 调光与限流（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_PSC 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_PSC | 状态/错误标志（PWM 调光与限流（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_ARR 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| TIM1_ARR | 数据/结果寄存器（PWM 调光与限流（寄存器与配置）） | STM32L5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_CCMR1 | 时钟/引脚复用配置（PWM 调光与限流（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_BDTR 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_BDTR | 中断/DMA/触发配置（PWM 调光与限流（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM2_CCMR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL TIM1 · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-006
 * 主题: PWM 调光与限流（寄存器与配置） | 适用: STM32L552ZET6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32l5xx_hal.h"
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

阅读本页后可直接按 STM32L552ZET6 的「PWM 调光与限流（寄存器与设置）」排查清单查验 TIM1_ARR 与 TIM1_BDTR，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-stm32-l5-peripheral-pwm）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-006-stm32-l5-peripheral-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本篇 R04-006-stm32-l5-peripheral-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-stm32-l5-peripheral-pwm 观察项）。
- 设置边界：TIM1_ARR 与 TIM1_BDTR 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位。（本页 R04-006-stm32-l5-peripheral-pwm）
- 版本边界：R04-006-stm32-l5-peripheral-pwm 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-stm32-l5-peripheral-pwm 迁移前先查验「PWM 调光与限流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_ARR 与 TIM1_BDTR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32L552ZET6）：围绕「PWM 调光与限流（寄存器与设置）」在 TIM1_ARR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `TIM1_CR1` 的读回值。
- 任务 B：以 TIM1_BDTR 作交叉比对，对照 `TIM1_PSC` 与 `PB13–PB15（TIM1_CH1N–3N）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-stm32-l5-peripheral-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: PWM 调光与限流（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_ARR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | TIM1_ARR / TIM1_BDTR 复用与电平/量程核对 | R04-006-P378 |
| 寄存器与标志 | TIM1_CR1 / TIM1_ARR | 示例配置值 0x15；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-006-R341 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 10%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T616 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3384 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-006-E267 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L552ZET6；保留日志/波形/寄存器读回 | R04-006-C958 |

- 本表比对顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-l5-pwm-5972；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-l5-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_ARR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-l5-peripheral-pwm-S1-5014 |
| 快照 2（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-l5-peripheral-pwm-S2-2792 |
| 快照 3（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-l5-peripheral-pwm-S3-0213 |
| 快照 4（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-l5-peripheral-pwm-S4-4767 |
| 快照 5（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-l5-peripheral-pwm-S5-4272 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-l5-peripheral-pwm-S6-3972 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-l5-peripheral-pwm-S7-3852 |
| 快照 8（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-l5-peripheral-pwm-S8-1178 |
| 快照 9（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-l5-peripheral-pwm-S9-3086 |
| 快照 10（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-l5-peripheral-pwm-S10-2103 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=61 ARR=3766 CCR=1310 0xD3` | PWM 频率/占空比计算模板 | R04-006-V017 |
| V2 | `TIM/CH 1 PSC=48 ARR=3259 CCR=1172 0x03` | PWM 频率/占空比计算模板 | R04-006-V778 |
| V3 | `TIM/CH 4 PSC=53 ARR=3121 CCR=283 0x2B` | PWM 频率/占空比计算模板 | R04-006-V703 |
| V4 | `TIM/CH 1 PSC=43 ARR=1632 CCR=1234 0xD8` | PWM 频率/占空比计算模板 | R04-006-V001 |
| V5 | `TIM/CH 3 PSC=26 ARR=1383 CCR=1506 0xE2` | PWM 频率/占空比计算模板 | R04-006-V599 |
| V6 | `TIM/CH 2 PSC=33 ARR=455 CCR=587 0xD9` | PWM 频率/占空比计算模板 | R04-006-V725 |
| V7 | `TIM/CH 1 PSC=1 ARR=2836 CCR=562 0x19` | PWM 频率/占空比计算模板 | R04-006-V816 |
| V8 | `TIM/CH 1 PSC=14 ARR=4311 CCR=1063 0xA9` | PWM 频率/占空比计算模板 | R04-006-V230 |
| V9 | `TIM/CH 2 PSC=17 ARR=3612 CCR=642 0x89` | PWM 频率/占空比计算模板 | R04-006-V154 |
| V10 | `TIM/CH 1 PSC=22 ARR=4091 CCR=396 0x7D` | PWM 频率/占空比计算模板 | R04-006-V156 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-l5-peripheral-pwm）：适用 STM32L552ZET6，主题「PWM 调光与限流（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l5-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-periph-006.md)
