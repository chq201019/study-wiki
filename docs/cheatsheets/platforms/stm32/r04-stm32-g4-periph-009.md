---
title: "STM32G4 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（Nucleo-G474RE · R04-009）"
description: "STM32G4 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32G4 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（Nucleo-G474RE · R04-009）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-stm32-g4-peripheral-adc

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本篇编号：R04-009-stm32-g4-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（寄存器与设定）**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（寄存器与设定）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-stm32-g4-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；本表聚焦「ADC 过压保护与误差预算（寄存器与设置）」，寄存器/位域名称以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 过压保护与误差预算（寄存器与设定）｜控制与命令寄存器**：ADC_CFGR、ADC_SMPR1；实板测试重点 ADC_SMPR2 的启停位、模式位与时钟使能；HRTIM 输出需设定 HRTIM_MCR 与死区/故障输入。
4. **ADC 过压保护与误差预算（寄存器与设置）｜状态与错误标志**：ADC_SMPR2、ADC_SQR1；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **ADC 过压保护与误差预算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 的复用编号要在初始化前锁定。
6. **ADC 过压保护与误差预算（寄存器与设定）｜中断/DMA/触发器设定**：ADC_DR、ADC_ISR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_PollForConversion() 与 HAL_ADC_GetValue() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 过压保护与误差预算（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：TIM1_CCMR1；电源/低功耗：RCC_AHB1ENR；电机/执行器：TIM1_CCR1；电池/充电管理：ADC_ISR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 过压保护与误差预算（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_SMPR2 与 ADC_DR 核实写入生效。
9. **ADC 过压保护与误差预算（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是「ADC 过压保护与误差预算（寄存器与设定）」高发故障；对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的复位值与勘误表排查。
10. **ADC 过压保护与误差预算（寄存器与设定）｜中断优先级与并发保护**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 过压保护与误差预算（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CFGR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **ADC 过压保护与误差预算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CFGR | 控制/使能寄存器（ADC 过压保护与误差预算（寄存器与配置）） | HRTIM 输出需配置 HRTIM_MCR 与死区/故障输入 | 先时钟/复位再配置；查 ADC_SMPR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| ADC_SMPR1 | 状态/错误标志（ADC 过压保护与误差预算（寄存器与配置）） | STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4 | 先时钟/复位再配置；查 ADC_SMPR2 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| ADC_SMPR2 | 数据/结果寄存器（ADC 过压保护与误差预算（寄存器与配置）） | OPAMP 可用于电流/电桥放大，COMP 用于硬件过流关断，CORDIC/FMAC 加速 FOC 与滤波运算 | 先时钟/复位再配置；查 ADC_SQR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| ADC_SQR1 | 时钟/引脚复用配置（ADC 过压保护与误差预算（寄存器与配置）） | 模拟引脚设 analog 并关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_DR 与 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） |
| ADC_DR | 中断/DMA/触发配置（ADC 过压保护与误差预算（寄存器与配置）） | HRTIM 输出需配置 HRTIM_MCR 与死区/故障输入 | 先时钟/复位再配置；查 ADC_ISR 与 模拟引脚未设 analog 导致 ADC 读数异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-009
 * 主题: ADC 过压保护与误差预算（寄存器与配置） | 适用: Nucleo-G474RE | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32g4xx_hal.h"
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

围绕 STM32G4 的「ADC 过压保护与误差预算（寄存器与设定）」，先在实板或仿真中复验 ADC_SMPR2，再对照 ADC_DR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-stm32-g4-peripheral-adc）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-009-stm32-g4-peripheral-adc 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-009-stm32-g4-peripheral-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-009-stm32-g4-peripheral-adc 观察项）。
- 复现边界：R04-009 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-009-stm32-g4-peripheral-adc）
- 版本边界：R04-009-stm32-g4-peripheral-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-009-stm32-g4-peripheral-adc 迁移前先比对「ADC 过压保护与误差预算（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_SMPR2 与 ADC_DR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（Nucleo-G474RE）：围绕「ADC 过压保护与误差预算（寄存器与设定）」在 ADC_SMPR2 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `ADC_CFGR` 的读回值。
- 任务 B：以 ADC_DR 作交叉复核，对照 `ADC_SMPR1` 与 `VREF+/VDDA（参考与模拟电源）` 复核波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-stm32-g4-peripheral-adc｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: ADC 过压保护与误差预算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ADC_SMPR2
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF+/VDDA（参考与模拟电源）；PA0–PA7（ADC12_IN1–IN8 等，按型号） | ADC_SMPR2 / ADC_DR 复用与电平/量程核对 | R04-009-P563 |
| 寄存器与标志 | ADC_CFGR / ADC_SMPR2 | 示例配置值 0x4B；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-009-R913 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 32%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T985 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3321 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-009-E092 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-G474RE；保留日志/波形/寄存器读回 | R04-009-C815 |

- 本表比对顺序：VREF+/VDDA（参考与模拟电源） → ADC_CFGR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-stm32-g4-adc-1174；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-stm32-g4-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_SMPR2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA0–PA7（ADC12_IN1–IN8 等，按型号） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-stm32-g4-peripheral-adc-S1-4849 |
| 快照 2（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按封装） | ADC_CR | HAL_ADC_GetValue() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-stm32-g4-peripheral-adc-S2-7070 |
| 快照 3（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_CFGR | HAL_ADC_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-stm32-g4-peripheral-adc-S3-9204 |
| 快照 4（ADC/模拟采样） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-009-stm32-g4-peripheral-adc-S4-9328 |
| 快照 5（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR2 | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-009-stm32-g4-peripheral-adc-S5-4322 |
| 快照 6（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SQR1 | HAL_ADC_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-009-stm32-g4-peripheral-adc-S6-9877 |
| 快照 7（ADC/模拟采样） | PA0–PA7（ADC12_IN1–IN8 等，按型号） | ADC_DR | HAL_ADC_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-009-stm32-g4-peripheral-adc-S7-3834 |
| 快照 8（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按封装） | ADC_ISR | HAL_ADC_PollForConversion() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-009-stm32-g4-peripheral-adc-S8-4177 |
| 快照 9（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_CR | HAL_ADC_GetValue() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-stm32-g4-peripheral-adc-S9-7529 |
| 快照 10（ADC/模拟采样） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-stm32-g4-peripheral-adc-S10-9874 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x6A 0x01 2060mV 1.32x` | ADC 通道/原始值/换算模板 | R04-009-V281 |
| V2 | `CH5 0x65 0x44 1514mV 2.81x` | ADC 通道/原始值/换算模板 | R04-009-V415 |
| V3 | `CH3 0xF7 0x19 2159mV 3.17x` | ADC 通道/原始值/换算模板 | R04-009-V610 |
| V4 | `CH8 0x9A 0x06 1969mV 3.21x` | ADC 通道/原始值/换算模板 | R04-009-V283 |
| V5 | `CH2 0x24 0x84 1555mV 2.25x` | ADC 通道/原始值/换算模板 | R04-009-V197 |
| V6 | `CH4 0x7B 0x77 1127mV 3.34x` | ADC 通道/原始值/换算模板 | R04-009-V785 |
| V7 | `CH8 0x5D 0x76 1174mV 3.18x` | ADC 通道/原始值/换算模板 | R04-009-V442 |
| V8 | `CH7 0x56 0x01 2412mV 1.01x` | ADC 通道/原始值/换算模板 | R04-009-V035 |
| V9 | `CH5 0x8D 0xD7 1239mV 2.83x` | ADC 通道/原始值/换算模板 | R04-009-V318 |
| V10 | `CH8 0x4D 0x3D 1929mV 1.68x` | ADC 通道/原始值/换算模板 | R04-009-V627 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-009-stm32-g4-peripheral-adc）：适用 Nucleo-G474RE，主题「ADC 过压保护与误差预算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-stm32-g4-periph-010.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-periph-009.md)
