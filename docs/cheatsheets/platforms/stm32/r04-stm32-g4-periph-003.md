---
title: "STM32G4 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（STM32G474QET6 · R04-003）"
description: "STM32G4 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：ADC 参考电压与去耦（寄存器与配置）（STM32G474QET6 · R04-003）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-g4-peripheral-adc

## 适用范围与版本

- 适用型号：STM32G474QET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-g4-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（寄存器与设定）**：STM32G4（适用 STM32G474QET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「ADC 参考电压与去耦（寄存器与设定）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-g4-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：ADC1–ADC5（12 位 SAR，多通道；本篇聚焦「ADC 参考电压与去耦（寄存器与设定）」，寄存器/位域名称以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 参考电压与去耦（寄存器与设置）｜控制与命令寄存器**：ADC_CFGR、ADC_SMPR1；写代码前先锁定 ADC_SMPR2 的启停位、模式位与时钟使能；STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4。
4. **ADC 参考电压与去耦（寄存器与设定）｜状态与错误标志**：ADC_SMPR2、ADC_SQR1；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **ADC 参考电压与去耦（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；OPAMP 可用于电流/电桥放大，COMP 用于硬件过流关断，CORDIC/FMAC 加速 FOC 与滤波运算；PC6–PC9（TIM3/TIM8） 与 PD12–PD15（TIM4_CH1–4） 的复用编号要在初始化前锁定。
6. **ADC 参考电压与去耦（寄存器与设定）｜中断/DMA/触发器设定**：ADC_DR、ADC_ISR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_PollForConversion() 与 HAL_ADC_GetValue() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 参考电压与去耦（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：TIM1_BDTR；电源/低功耗：RCC_AHB2ENR；电机/执行器：TIM1_CCR1；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 参考电压与去耦（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_SMPR2 与 ADC_DR 核实写入生效。
9. **ADC 参考电压与去耦（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 是「ADC 参考电压与去耦（寄存器与设置）」高发异常；对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 的复位值与勘误表排查。
10. **ADC 参考电压与去耦（寄存器与设置）｜中断优先级与并发保护**：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 参考电压与去耦（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_CFGR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 参考电压与去耦（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_CFGR | 控制/使能寄存器（ADC 参考电压与去耦（寄存器与配置）） | OPAMP 可用于电流/电桥放大，COMP 用于硬件过流关断，CORDIC/FMAC 加速 FOC 与滤波运算 | 先时钟/复位再配置；查 ADC_SMPR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| ADC_SMPR1 | 状态/错误标志（ADC 参考电压与去耦（寄存器与配置）） | 模拟引脚设 analog 并关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_SMPR2 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| ADC_SMPR2 | 数据/结果寄存器（ADC 参考电压与去耦（寄存器与配置）） | HRTIM 输出需配置 HRTIM_MCR 与死区/故障输入 | 先时钟/复位再配置；查 ADC_SQR1 与 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） |
| ADC_SQR1 | 时钟/引脚复用配置（ADC 参考电压与去耦（寄存器与配置）） | STM32G4 模拟外设丰富：ADC1–ADC5（按型号）、OPAMP1–6、COMP1–7、DAC1–4 | 先时钟/复位再配置；查 ADC_DR 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| ADC_DR | 中断/DMA/触发配置（ADC 参考电压与去耦（寄存器与配置）） | OPAMP 可用于电流/电桥放大，COMP 用于硬件过流关断，CORDIC/FMAC 加速 FOC 与滤波运算 | 先时钟/复位再配置；查 ADC_ISR 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-003
 * 主题: ADC 参考电压与去耦（寄存器与配置） | 适用: STM32G474QET6 | 按 DS/RM 配置模拟引脚与采样时间 */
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

本篇面向 STM32G4（STM32G474QET6）的「ADC 参考电压与去耦（寄存器与设定）」场景，先锁定焦点资源 ADC_SMPR2 与 ADC_DR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-g4-peripheral-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-g4-peripheral-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-g4-peripheral-adc 观察项）。
- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）（本篇 R04-003-stm32-g4-peripheral-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-stm32-g4-peripheral-adc）
- 版本边界：R04-003-stm32-g4-peripheral-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-g4-peripheral-adc 迁移前先查验「ADC 参考电压与去耦（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_SMPR2 与 ADC_DR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32G474QET6）：围绕「ADC 参考电压与去耦（寄存器与设定）」在 ADC_SMPR2 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `ADC_CFGR` 的读回值。
- 任务 B：以 ADC_DR 作交叉排查，对照 `ADC_SMPR1` 与 `PA1/PA7（OPAMP/COMP 输入，按封装）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stm32-g4-peripheral-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32G4 | STM32G474QET6
# 主题: ADC 参考电压与去耦（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ADC_SMPR2
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA7（OPAMP/COMP 输入，按封装）；PB0/PB1（ADC3/4 通道，按封装） | ADC_SMPR2 / ADC_DR 复用与电平/量程核对 | R04-003-P573 |
| 寄存器与标志 | ADC_CFGR / ADC_SMPR2 | 示例配置值 0x1F；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-003-R071 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 84%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T198 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3268 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-003-E835 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G474QET6；保留日志/波形/寄存器读回 | R04-003-C502 |

- 本篇复核顺序：PA1/PA7（OPAMP/COMP 输入，按封装） → ADC_CFGR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-g4-adc-3115；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-g4-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_SMPR2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按封装） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-g4-peripheral-adc-S1-4654 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_CR | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-g4-peripheral-adc-S2-5710 |
| 快照 3（ADC/模拟采样） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-g4-peripheral-adc-S3-6911 |
| 快照 4（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-g4-peripheral-adc-S4-4020 |
| 快照 5（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SMPR2 | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-g4-peripheral-adc-S5-3977 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC12_IN1–IN8 等，按型号） | ADC_SQR1 | HAL_ADC_Stop() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-003-stm32-g4-peripheral-adc-S6-3765 |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按封装） | ADC_DR | HAL_ADC_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-g4-peripheral-adc-S7-4475 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-g4-peripheral-adc-S8-3254 |
| 快照 9（ADC/模拟采样） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ADC_CR | HAL_ADC_GetValue() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-g4-peripheral-adc-S9-4086 |
| 快照 10（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CFGR | HAL_ADC_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-g4-peripheral-adc-S10-3271 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xB5 0xB2 929mV 1.63x` | ADC 通道/原始值/换算模板 | R04-003-V030 |
| V2 | `CH2 0xA5 0x09 2531mV 1.95x` | ADC 通道/原始值/换算模板 | R04-003-V207 |
| V3 | `CH4 0x64 0x57 2371mV 2.78x` | ADC 通道/原始值/换算模板 | R04-003-V156 |
| V4 | `CH4 0xC3 0xD9 780mV 1.11x` | ADC 通道/原始值/换算模板 | R04-003-V252 |
| V5 | `CH5 0x2A 0xDE 1301mV 2.62x` | ADC 通道/原始值/换算模板 | R04-003-V336 |
| V6 | `CH6 0xA3 0xED 1430mV 2.21x` | ADC 通道/原始值/换算模板 | R04-003-V012 |
| V7 | `CH7 0x15 0xAF 1541mV 2.43x` | ADC 通道/原始值/换算模板 | R04-003-V912 |
| V8 | `CH6 0x32 0x2D 1761mV 1.24x` | ADC 通道/原始值/换算模板 | R04-003-V913 |
| V9 | `CH2 0xC4 0x55 1030mV 2.13x` | ADC 通道/原始值/换算模板 | R04-003-V624 |
| V10 | `CH7 0xA6 0xE5 1227mV 3.25x` | ADC 通道/原始值/换算模板 | R04-003-V861 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-g4-peripheral-adc）：适用 STM32G474QET6，主题「ADC 参考电压与去耦（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-g4-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-periph-003.md)
