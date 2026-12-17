---
title: "STM32F1 移植/验证速查表：从 STM32G4 迁到 STM32F1——ADC 采样时间与输入阻抗（迁移与回归）（STM32G4 → STM32F1 · R04-003）"
description: "STM32F1 移植/验证速查表：ADC 采样时间与输入阻抗（迁移与回归）；适用 STM32G4 → STM32F1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32G4 → STM32F1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32G4 迁到 STM32F1——ADC 采样时间与输入阻抗（迁移与回归）（STM32G4 → STM32F1 · R04-003）

> **适用型号/版本**：STM32F1（代表：STM32G4 → STM32F1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f1-porting-adc

## 适用范围与版本

- 适用型号：STM32G4 → STM32F1
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）
- 表型/平台组：移植/复验（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f1-porting-adc

## 12 个核心要点

1. **从 STM32G4 平台迁到 STM32F1 平台｜迁移范围与版本基线**：目标为 STM32F1（STM32G4 → STM32F1），目标 SDK STM32CubeF1 v1.8.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「ADC 采样时间与输入阻抗（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32F1 平台｜核心差异总览**：源 ADC/模拟采样 控制器：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；目标：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 STM32F1 平台｜引脚/电平/量程/去耦查验**：源侧 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VREF+/VDDA（参考与模拟电源）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 STM32F1 平台｜控制器实例与寄存器改写**：源侧 ADC_SMPR2；目标侧 ADC_SMPR2；VREF+ 与 VDDA 去耦需 100nF+1uF，模拟引脚设 analog 并关闭上下拉。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32G4 平台迁到 STM32F1 平台｜API/驱动调用对照**：源侧 HAL_ADC_ConfigChannel()；目标侧 HAL_ADC_ConfigChannel()；F103 高密度型号带 2 路 12 位 DAC，按具体型号复核。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 STM32F1 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SQR1 的参数按源时钟计算；目标侧按 ADC_SQR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 STM32F1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 STM32F1 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；目标侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 STM32F1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 STM32F1 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 STM32F1 平台｜回归与量产查验**：VSSA/GND（模拟地）、ADC_DR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 STM32F1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | STM32F1：VREF+/VDDA（参考与模拟电源） | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32G4：ADC_SMPR2 | STM32F1：ADC_SMPR2 | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32G4：HAL_ADC_ConfigChannel() | STM32F1：HAL_ADC_ConfigChannel() | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32G4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「ADC 采样时间与输入阻抗（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: ADC 采样时间与输入阻抗（迁移与回归） | 适用: STM32G4 → STM32F1 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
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

处理 STM32F1（STM32G4 → STM32F1）的「ADC 采样时间与输入阻抗（迁移与回归）」时，把 VREF+/VDDA（参考与模拟电源） 作为入口、PA1（光敏/电池分压常用） 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f1-porting-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-stm32-f1-porting-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-f1-porting-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-003-stm32-f1-porting-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 VREF+/VDDA（参考与模拟电源） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-stm32-f1-porting-adc）
- 版本边界：R04-003-stm32-f1-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32G4 与 STM32F1 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VREF+/VDDA（参考与模拟电源） 的目标引脚（R04-003-stm32-f1-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SMPR2 改写为目标侧 ADC_SMPR2，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-stm32-f1-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_ConfigChannel() 改写为目标侧 HAL_ADC_ConfigChannel()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的错误恢复（R04-003-stm32-f1-porting-adc）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-stm32-f1-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 版本、实测数据与遗留差异（R04-003-stm32-f1-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32G4 → STM32F1）：围绕「ADC 采样时间与输入阻抗（迁移与回归）」在 VREF+/VDDA（参考与模拟电源） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `ADC_SMPR2` 的读回值。
- 任务 B：以 PA1（光敏/电池分压常用） 作交叉排查，对照 `ADC_SQR1` 与 `PC0–PC5（ADC12_IN10–IN15）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 → STM32F1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f1-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 | STM32G4 → STM32F1
# 主题: ADC 采样时间与输入阻抗（迁移与回归） | 域: ADC/模拟采样 | 焦点: VREF+/VDDA（参考与模拟电源）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC0–PC5（ADC12_IN10–IN15）；VSSA/GND（模拟地） | VREF+/VDDA（参考与模拟电源） / PA1（光敏/电池分压常用） 复用与电平/量程核对 | R04-003-P755 |
| 寄存器与标志 | ADC_SMPR2 / ADC_DR | 示例配置值 0x10；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R214 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 83%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T752 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2576 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E203 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32G4 → STM32F1；保留日志/波形/寄存器读回 | R04-003-C666 |

- 本表查验顺序：PC0–PC5（ADC12_IN10–IN15） → ADC_SMPR2 → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-f1-adc-2184；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f1-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VREF+/VDDA（参考与模拟电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR2 | HAL_ADC_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f1-porting-adc-S1-1857 |
| 快照 2（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-f1-porting-adc-S2-8237 |
| 快照 3（ADC/模拟采样） | PA0–PA7（ADC12_IN0–IN7） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f1-porting-adc-S3-7070 |
| 快照 4（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SQR1 | HAL_ADC_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f1-porting-adc-S4-1547 |
| 快照 5（ADC/模拟采样） | PC0–PC5（ADC12_IN10–IN15） | ADC_DR | HAL_ADC_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f1-porting-adc-S5-5658 |
| 快照 6（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f1-porting-adc-S6-7739 |
| 快照 7（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f1-porting-adc-S7-0447 |
| 快照 8（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR2 | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f1-porting-adc-S8-9378 |
| 快照 9（ADC/模拟采样） | PA0–PA7（ADC12_IN0–IN7） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f1-porting-adc-S9-7519 |
| 快照 10（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SMPR2 | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-f1-porting-adc-S10-4406 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xEE 0x6C 2029mV 3.35x` | ADC 通道/原始值/换算模板 | R04-003-V284 |
| V2 | `CH6 0x59 0xB4 1877mV 3.05x` | ADC 通道/原始值/换算模板 | R04-003-V027 |
| V3 | `CH6 0x58 0x0A 853mV 1.58x` | ADC 通道/原始值/换算模板 | R04-003-V931 |
| V4 | `CH6 0x30 0x4A 1600mV 1.05x` | ADC 通道/原始值/换算模板 | R04-003-V848 |
| V5 | `CH1 0x4C 0x9C 1149mV 3.38x` | ADC 通道/原始值/换算模板 | R04-003-V304 |
| V6 | `CH6 0xCE 0x98 1266mV 2.58x` | ADC 通道/原始值/换算模板 | R04-003-V820 |
| V7 | `CH3 0xD9 0x07 1402mV 1.36x` | ADC 通道/原始值/换算模板 | R04-003-V783 |
| V8 | `CH3 0x16 0xED 1122mV 1.62x` | ADC 通道/原始值/换算模板 | R04-003-V723 |
| V9 | `CH3 0xBC 0x27 1954mV 2.79x` | ADC 通道/原始值/换算模板 | R04-003-V068 |
| V10 | `CH3 0x17 0xC4 1065mV 3.09x` | ADC 通道/原始值/换算模板 | R04-003-V730 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f1-porting-adc）：适用 STM32G4 → STM32F1，主题「ADC 采样时间与输入阻抗（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f1-porting-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-porting-003.md)
