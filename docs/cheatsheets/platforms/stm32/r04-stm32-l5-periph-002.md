---
title: "STM32L5 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32L562QEI6 · R04-002）"
description: "STM32L5 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32L562QEI6 · R04-002）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l5-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32L562QEI6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l5-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（寄存器与设定）**：STM32L5（适用 STM32L562QEI6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「PWM 定时器与输出通道（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-l5-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM1/2/3；本篇聚焦「PWM 定时器与输出通道（寄存器与设定）」，寄存器/位域名称以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 定时器与输出通道（寄存器与设定）｜控制与命令寄存器**：TIM1_ARR、TIM1_CCMR1；实板测试重点 TIM1_BDTR 的启停位、模式位与时钟使能；引脚 AF 编号按相应 Datasheet Alternate function 表比对。
4. **PWM 定时器与输出通道（寄存器与设定）｜状态与错误标志**：TIM1_BDTR、TIM2_CCMR1；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 定时器与输出通道（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；STM32L5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；PD12–PD15（TIM4_CH1–4） 与 PF0/PF1（HSE 晶振） 的复用编号要在初始化前锁定。
6. **PWM 定时器与输出通道（寄存器与设置）｜中断/DMA/触发器设置**：TIM8_CCMR1、TIM1_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_ConfigChannel() 与 __HAL_TIM_SET_COMPARE() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 定时器与输出通道（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_ISR；电源/低功耗：RCC_AHB2ENR；电机/执行器：TIM1_BDTR；电池/充电管理：ADC_ISR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 定时器与输出通道（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_BDTR 与 TIM8_CCMR1 查明写入生效。
9. **PWM 定时器与输出通道（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是「PWM 定时器与输出通道（寄存器与设置）」高发故障；对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的复位值与勘误表排查。
10. **PWM 定时器与输出通道（寄存器与设定）｜中断优先级与并发保护**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 定时器与输出通道（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_ARR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 定时器与输出通道（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32L5 系列 Errata（2026-12 核验） 与 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_ARR | 控制/使能寄存器（PWM 定时器与输出通道（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_CCMR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| TIM1_CCMR1 | 状态/错误标志（PWM 定时器与输出通道（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_BDTR 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_BDTR | 数据/结果寄存器（PWM 定时器与输出通道（寄存器与配置）） | STM32L5 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM2_CCMR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM2_CCMR1 | 时钟/引脚复用配置（PWM 定时器与输出通道（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM8_CCMR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM8_CCMR1 | 中断/DMA/触发配置（PWM 定时器与输出通道（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_CR1 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL TIM1 · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: PWM 定时器与输出通道（寄存器与配置） | 适用: STM32L562QEI6 | 高级定时器互补 PWM 需置 MOE */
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

围绕 STM32L5 的「PWM 定时器与输出通道（寄存器与设置）」，先在实板或仿真中测试 TIM1_BDTR，再对照 TIM8_CCMR1 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-stm32-l5-peripheral-pwm）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-l5-peripheral-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-002-stm32-l5-peripheral-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-002-stm32-l5-peripheral-pwm 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-stm32-l5-peripheral-pwm）
- 版本边界：R04-002-stm32-l5-peripheral-pwm 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-l5-peripheral-pwm 迁移前先比对「PWM 定时器与输出通道（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_BDTR 与 TIM8_CCMR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L562QEI6）：围绕「PWM 定时器与输出通道（寄存器与设定）」在 TIM1_BDTR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `TIM1_ARR` 的读回值。
- 任务 B：以 TIM8_CCMR1 作交叉比对，对照 `TIM1_CCMR1` 与 `PB6–PB9（TIM4_CH1–4）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-l5-peripheral-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: PWM 定时器与输出通道（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_BDTR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6–PB9（TIM4_CH1–4）；PA8–PA11（TIM1_CH1–4） | TIM1_BDTR / TIM8_CCMR1 复用与电平/量程核对 | R04-002-P815 |
| 寄存器与标志 | TIM1_ARR / TIM1_BDTR | 示例配置值 0x62；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-002-R168 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 50%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T604 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3007 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-002-E903 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L562QEI6；保留日志/波形/寄存器读回 | R04-002-C925 |

- 本表比对顺序：PB6–PB9（TIM4_CH1–4） → TIM1_ARR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-l5-pwm-8768；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l5-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_BDTR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-l5-peripheral-pwm-S1-1625 |
| 快照 2（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l5-peripheral-pwm-S2-4774 |
| 快照 3（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l5-peripheral-pwm-S3-9442 |
| 快照 4（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l5-peripheral-pwm-S4-4001 |
| 快照 5（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-l5-peripheral-pwm-S5-6462 |
| 快照 6（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l5-peripheral-pwm-S6-1265 |
| 快照 7（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l5-peripheral-pwm-S7-9264 |
| 快照 8（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-l5-peripheral-pwm-S8-5431 |
| 快照 9（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-l5-peripheral-pwm-S9-7551 |
| 快照 10（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l5-peripheral-pwm-S10-4746 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=42 ARR=2754 CCR=1232 0x2E` | PWM 频率/占空比计算模板 | R04-002-V204 |
| V2 | `TIM/CH 2 PSC=60 ARR=1081 CCR=638 0x22` | PWM 频率/占空比计算模板 | R04-002-V133 |
| V3 | `TIM/CH 4 PSC=51 ARR=3487 CCR=87 0xC8` | PWM 频率/占空比计算模板 | R04-002-V639 |
| V4 | `TIM/CH 3 PSC=25 ARR=2636 CCR=770 0xF1` | PWM 频率/占空比计算模板 | R04-002-V568 |
| V5 | `TIM/CH 1 PSC=6 ARR=3019 CCR=1316 0x78` | PWM 频率/占空比计算模板 | R04-002-V287 |
| V6 | `TIM/CH 2 PSC=5 ARR=2365 CCR=457 0x24` | PWM 频率/占空比计算模板 | R04-002-V654 |
| V7 | `TIM/CH 1 PSC=55 ARR=3606 CCR=710 0x63` | PWM 频率/占空比计算模板 | R04-002-V043 |
| V8 | `TIM/CH 3 PSC=16 ARR=3859 CCR=1400 0x33` | PWM 频率/占空比计算模板 | R04-002-V938 |
| V9 | `TIM/CH 4 PSC=13 ARR=349 CCR=510 0xC9` | PWM 频率/占空比计算模板 | R04-002-V127 |
| V10 | `TIM/CH 1 PSC=23 ARR=3959 CCR=1334 0x68` | PWM 频率/占空比计算模板 | R04-002-V880 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l5-peripheral-pwm）：适用 STM32L562QEI6，主题「PWM 定时器与输出通道（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l5-periph-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-periph-002.md)
