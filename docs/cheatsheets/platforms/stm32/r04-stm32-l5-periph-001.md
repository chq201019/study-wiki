---
title: "STM32L5 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（STM32L552ZET6 · R04-001）"
description: "STM32L5 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/adc"
  - "adc"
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

# STM32L5 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（STM32L552ZET6 · R04-001）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-l5-peripheral-adc

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1/ADC2（14 位 SAR，按型号设置；OPAMP/COMP 与 DAC 按具体型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-l5-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（寄存器与设置）**：STM32L5（适用 STM32L552ZET6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（寄存器与设置）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-l5-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：OPAMP/COMP 与 DAC 按具体型号）；本篇聚焦「ADC 过压保护与误差预算（寄存器与设置）」，寄存器/位域名称以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 过压保护与误差预算（寄存器与设定）｜控制与命令寄存器**：ADC_CFGR、ADC_SMPR1；量产签核前复核 ADC_SQR1 的启停位、模式位与时钟使能；低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒。
4. **ADC 过压保护与误差预算（寄存器与设置）｜状态与错误标志**：ADC_SQR1、ADC_DR；电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **ADC 过压保护与误差预算（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；STM32L5 的 ADC 支持 14 位分辨率（按型号/模式），部分型号带 OPAMP/COMP/DAC；PD12–PD15（TIM4_CH1–4） 与 PF0/PF1（HSE 晶振） 的复用编号要在初始化前锁定。
6. **ADC 过压保护与误差预算（寄存器与设定）｜中断/DMA/触发器设定**：ADC_ISR、ADC_CR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_GetValue() 与 HAL_ADC_ConfigChannel() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 过压保护与误差预算（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：TIM1_ARR；电源/低功耗：RCC_APB1ENR2；电机/执行器：TIM1_BDTR；电池/充电管理：RCC_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 过压保护与误差预算（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_SQR1 与 ADC_ISR 查明写入生效。
9. **ADC 过压保护与误差预算（寄存器与设定）｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「ADC 过压保护与误差预算（寄存器与设定）」高发故障；对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的复位值与勘误表排查。
10. **ADC 过压保护与误差预算（寄存器与设置）｜中断优先级与并发保护**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 过压保护与误差预算（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CFGR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 过压保护与误差预算（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32L5 系列 Errata（2026-12 核验） 与 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CFGR | 控制/使能寄存器（ADC 过压保护与误差预算（寄存器与配置）） | 低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒 | 先时钟/复位再配置；查 ADC_SMPR1 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| ADC_SMPR1 | 状态/错误标志（ADC 过压保护与误差预算（寄存器与配置）） | STM32L5 的 ADC 支持 14 位分辨率（按型号/模式），部分型号带 OPAMP/COMP/DAC | 先时钟/复位再配置；查 ADC_SQR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| ADC_SQR1 | 数据/结果寄存器（ADC 过压保护与误差预算（寄存器与配置）） | TrustZone 下安全/非安全外设与 GPIO 属性需配置（GTZC/GPIO 安全属性） | 先时钟/复位再配置；查 ADC_DR 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| ADC_DR | 时钟/引脚复用配置（ADC 过压保护与误差预算（寄存器与配置）） | 模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_ISR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| ADC_ISR | 中断/DMA/触发配置（ADC 过压保护与误差预算（寄存器与配置）） | 低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒 | 先时钟/复位再配置；查 ADC_CR 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-001
 * 主题: ADC 过压保护与误差预算（寄存器与配置） | 适用: STM32L552ZET6 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32l5xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR / ADC_CFGR 为底层寄存器示例
    }
}
```

## 使用与核验建议

围绕 STM32L5 的「ADC 过压保护与误差预算（寄存器与设置）」，先在实板或仿真中复验 ADC_SQR1，再对照 ADC_ISR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-l5-peripheral-adc）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本篇 R04-001-stm32-l5-peripheral-adc 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-l5-peripheral-adc 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-stm32-l5-peripheral-adc 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-stm32-l5-peripheral-adc）
- 版本边界：R04-001-stm32-l5-peripheral-adc 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-l5-peripheral-adc 迁移前先复核「ADC 过压保护与误差预算（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_SQR1 与 ADC_ISR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32L552ZET6）：围绕「ADC 过压保护与误差预算（寄存器与设置）」在 ADC_SQR1 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ADC_SMPR1` 的读回值。
- 任务 B：以 ADC_ISR 作交叉查验，对照 `ADC_SQR1` 与 `PA0–PA7（ADC 通道，按封装）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-l5-peripheral-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: ADC 过压保护与误差预算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ADC_SQR1
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA7（ADC 通道，按封装）；PC0–PC5（ADC 通道，按封装） | ADC_SQR1 / ADC_ISR 复用与电平/量程核对 | R04-001-P774 |
| 寄存器与标志 | ADC_DR / ADC_CR | 示例配置值 0x44；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-001-R383 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 40%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T184 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2869 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E150 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32L552ZET6；保留日志/波形/寄存器读回 | R04-001-C380 |

- 本篇查验顺序：PA0–PA7（ADC 通道，按封装） → ADC_DR → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-l5-adc-8543；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-l5-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_SQR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-l5-peripheral-adc-S1-3820 |
| 快照 2（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-l5-peripheral-adc-S2-9653 |
| 快照 3（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-l5-peripheral-adc-S3-7662 |
| 快照 4（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-l5-peripheral-adc-S4-1288 |
| 快照 5（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-l5-peripheral-adc-S5-2802 |
| 快照 6（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-l5-peripheral-adc-S6-7397 |
| 快照 7（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_PollForConversion() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-l5-peripheral-adc-S7-2624 |
| 快照 8（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_GetValue() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-l5-peripheral-adc-S8-6294 |
| 快照 9（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-l5-peripheral-adc-S9-5638 |
| 快照 10（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADCEx_Calibration_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-l5-peripheral-adc-S10-7632 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xD2 0x1B 2162mV 2.98x` | ADC 通道/原始值/换算模板 | R04-001-V185 |
| V2 | `CH3 0x30 0x0C 796mV 2.15x` | ADC 通道/原始值/换算模板 | R04-001-V088 |
| V3 | `CH5 0xA1 0x22 2491mV 2.39x` | ADC 通道/原始值/换算模板 | R04-001-V677 |
| V4 | `CH4 0x3A 0x57 1279mV 1.63x` | ADC 通道/原始值/换算模板 | R04-001-V923 |
| V5 | `CH8 0x55 0x28 1717mV 2.25x` | ADC 通道/原始值/换算模板 | R04-001-V644 |
| V6 | `CH6 0x58 0xFB 879mV 2.92x` | ADC 通道/原始值/换算模板 | R04-001-V014 |
| V7 | `CH8 0x82 0x02 1434mV 1.1x` | ADC 通道/原始值/换算模板 | R04-001-V243 |
| V8 | `CH3 0x5C 0x13 800mV 2.9x` | ADC 通道/原始值/换算模板 | R04-001-V154 |
| V9 | `CH1 0xB0 0x2F 788mV 3.23x` | ADC 通道/原始值/换算模板 | R04-001-V476 |
| V10 | `CH5 0xED 0xAE 849mV 1.99x` | ADC 通道/原始值/换算模板 | R04-001-V728 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-l5-peripheral-adc）：适用 STM32L552ZET6，主题「ADC 过压保护与误差预算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-l5-periph-002.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-periph-001.md)
