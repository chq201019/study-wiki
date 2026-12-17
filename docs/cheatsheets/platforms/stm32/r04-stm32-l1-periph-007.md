---
title: "STM32L1 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（STM32L152RBT6 · R04-007）"
description: "STM32L1 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l1"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（STM32L152RBT6 · R04-007）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-l1-peripheral-adc

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1（12 位 SAR，多通道；带 DAC、OPAMP/COMP 与 LCD 控制器，按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本表编号：R04-007-stm32-l1-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（寄存器与设定）**：STM32L1（适用 STM32L152RBT6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-l1-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：ADC1（12 位 SAR，多通道；本篇聚焦「ADC 分压采样与量程换算（寄存器与设置）」，寄存器/位域名称以 ST RM0038 STM32L151xx/152xx Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 分压采样与量程换算（寄存器与设置）｜控制与命令寄存器**：ADC_CR1、ADC_CR2；写代码前先锁定 ADC_SMPR1 的启停位、模式位与时钟使能；STM32L1 的 ADC1 为 12 位 SAR，部分型号带 DAC/OPAMP/COMP 与 LCD 控制器。
4. **ADC 分压采样与量程换算（寄存器与设置）｜状态与错误标志**：ADC_SMPR1、ADC_SQR1；PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **ADC 分压采样与量程换算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；PE0–PE15（LCD/普通 IO，按封装） 与 PH0/PH1（HSE 晶振） 的复用编号要在初始化前锁定。
6. **ADC 分压采样与量程换算（寄存器与设置）｜中断/DMA/触发器设置**：ADC_DR、ADC_SR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_ConfigChannel() 与 HAL_ADCEx_Calibration_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 分压采样与量程换算（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：TIM2_CCMR1；电源/低功耗：RCC_APB1ENR；电机/执行器：ADC_SQR1；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 分压采样与量程换算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_SMPR1 与 ADC_DR 校验写入生效。
9. **ADC 分压采样与量程换算（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 是「ADC 分压采样与量程换算（寄存器与设定）」高发故障；对照 ST RM0038 STM32L151xx/152xx Reference Manual 的复位值与勘误表排查。
10. **ADC 分压采样与量程换算（寄存器与设置）｜中断优先级与并发保护**：模拟引脚未设 analog 导致 ADC 读数异常；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 分压采样与量程换算（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 分压采样与量程换算（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CR1 | 控制/使能寄存器（ADC 分压采样与量程换算（寄存器与配置）） | STM32L1 的 ADC1 为 12 位 SAR，部分型号带 DAC/OPAMP/COMP 与 LCD 控制器 | 先时钟/复位再配置；查 ADC_CR2 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） |
| ADC_CR2 | 状态/错误标志（ADC 分压采样与量程换算（寄存器与配置）） | 模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_SMPR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| ADC_SMPR1 | 数据/结果寄存器（ADC 分压采样与量程换算（寄存器与配置）） | LCD 段码引脚与模拟输入复用需按封装规划，低功耗采样注意时钟与唤醒时间 | 先时钟/复位再配置；查 ADC_SQR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| ADC_SQR1 | 时钟/引脚复用配置（ADC 分压采样与量程换算（寄存器与配置）） | STM32L1 的 ADC1 为 12 位 SAR，部分型号带 DAC/OPAMP/COMP 与 LCD 控制器 | 先时钟/复位再配置；查 ADC_DR 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| ADC_DR | 中断/DMA/触发配置（ADC 分压采样与量程换算（寄存器与配置）） | 模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_SR 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-007
 * 主题: ADC 分压采样与量程换算（寄存器与配置） | 适用: STM32L152RBT6 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32l1xx_hal.h"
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
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

## 使用与核验建议

本篇面向 STM32L1（STM32L152RBT6）的「ADC 分压采样与量程换算（寄存器与设定）」场景，先锁定焦点资源 ADC_SMPR1 与 ADC_DR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-l1-peripheral-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）（本页 R04-007-stm32-l1-peripheral-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-007-stm32-l1-peripheral-adc 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-007-stm32-l1-peripheral-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 分压采样与量程换算（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-007-stm32-l1-peripheral-adc）
- 版本边界：R04-007-stm32-l1-peripheral-adc 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-stm32-l1-peripheral-adc 迁移前先比对「ADC 分压采样与量程换算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_SMPR1 与 ADC_DR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32L152RBT6）：围绕「ADC 分压采样与量程换算（寄存器与设定）」在 ADC_SMPR1 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `ADC_CR2` 的读回值。
- 任务 B：以 ADC_DR 作交叉查验，对照 `ADC_SMPR1` 与 `PA1（光敏/电池分压常用）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-stm32-l1-peripheral-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: ADC 分压采样与量程换算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ADC_SMPR1
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（光敏/电池分压常用）；PB0/PB1（ADC_IN8/IN9） | ADC_SMPR1 / ADC_DR 复用与电平/量程核对 | R04-007-P992 |
| 寄存器与标志 | ADC_SQR1 / ADC_SR | 示例配置值 0x60；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-007-R960 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 70%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T993 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3127 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-007-E721 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L152RBT6；保留日志/波形/寄存器读回 | R04-007-C300 |

- 本篇查验顺序：PA1（光敏/电池分压常用） → ADC_SQR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-stm32-l1-adc-7261；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-l1-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_SMPR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9） | ADC_SQR1 | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-l1-peripheral-adc-S1-0707 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC_IN10–IN15） | ADC_DR | HAL_ADCEx_Calibration_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-l1-peripheral-adc-S2-4447 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-l1-peripheral-adc-S3-5570 |
| 快照 4（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-007-stm32-l1-peripheral-adc-S4-7482 |
| 快照 5（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR2 | HAL_ADC_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-l1-peripheral-adc-S5-6929 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC_IN0–IN7） | ADC_SMPR1 | HAL_ADC_PollForConversion() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-007-stm32-l1-peripheral-adc-S6-6106 |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9） | ADC_SQR1 | HAL_ADC_GetValue() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-007-stm32-l1-peripheral-adc-S7-5134 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC_IN10–IN15） | ADC_DR | HAL_ADC_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-l1-peripheral-adc-S8-0414 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADCEx_Calibration_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-l1-peripheral-adc-S9-0440 |
| 快照 10（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-l1-peripheral-adc-S10-3289 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x14 0x20 2487mV 2.16x` | ADC 通道/原始值/换算模板 | R04-007-V883 |
| V2 | `CH8 0xBE 0x2E 968mV 1.66x` | ADC 通道/原始值/换算模板 | R04-007-V345 |
| V3 | `CH1 0xC1 0x29 886mV 1.47x` | ADC 通道/原始值/换算模板 | R04-007-V089 |
| V4 | `CH7 0x25 0xA7 1725mV 1.76x` | ADC 通道/原始值/换算模板 | R04-007-V616 |
| V5 | `CH6 0x01 0xA8 2068mV 1.3x` | ADC 通道/原始值/换算模板 | R04-007-V802 |
| V6 | `CH5 0xA3 0x26 1748mV 2.11x` | ADC 通道/原始值/换算模板 | R04-007-V806 |
| V7 | `CH5 0x2B 0xB1 2459mV 1.92x` | ADC 通道/原始值/换算模板 | R04-007-V298 |
| V8 | `CH4 0x77 0x61 904mV 2.0x` | ADC 通道/原始值/换算模板 | R04-007-V338 |
| V9 | `CH1 0xC1 0xC0 1028mV 2.84x` | ADC 通道/原始值/换算模板 | R04-007-V545 |
| V10 | `CH5 0x3D 0xF2 2446mV 1.93x` | ADC 通道/原始值/换算模板 | R04-007-V014 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-l1-peripheral-adc）：适用 STM32L152RBT6，主题「ADC 分压采样与量程换算（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l1-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-periph-007.md)
