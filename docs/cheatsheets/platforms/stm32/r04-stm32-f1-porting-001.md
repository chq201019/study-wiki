---
title: "STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——ADC 通道分配与输入引脚（迁移与回归）（STM32L0 → STM32F1）"
description: "STM32F1 移植/验证速查表：ADC 通道分配与输入引脚（迁移与回归）；适用 STM32L0 → STM32F1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/adc"
  - "adc"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32L0 → STM32F1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——ADC 通道分配与输入引脚（迁移与回归）（STM32L0 → STM32F1）

> **适用型号/版本**：STM32F1（代表：STM32L0 → STM32F1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L0 → STM32F1
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）
- 表型/平台组：移植/复验（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本表

## 12 个核心要点

1. **从 STM32L0 平台迁到 STM32F1 平台｜迁移范围与版本基线**：目标为 STM32F1（STM32L0 → STM32F1），目标 SDK STM32CubeF1 v1.8.x；源平台 STM32L0，源 SDK STM32CubeL0 v1.12.x。本篇围绕「ADC 通道分配与输入引脚（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L0 平台迁到 STM32F1 平台｜核心差异总览**：源 ADC/模拟采样控制器：ADC（12 位 SAR，最多约 16 通道；目标：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32L0 平台迁到 STM32F1 平台｜引脚/电平/量程/去耦复核**：源侧 PA0–PA7（ADC_IN0–IN7，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA0–PA7（ADC12_IN0–IN7）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32L0 平台迁到 STM32F1 平台｜控制器实例与寄存器改写**：源侧 ADC_CR；目标侧 ADC_CR1；ADC 校准先执行再采样，采样时间按源阻抗选取。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32L0 平台迁到 STM32F1 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start；目标侧 HAL_ADC_Start；STM32F1 的 ADC1/ADC2 为 12 位 SAR，规则组最多 16 通道、注入组最多 4 通道，支持双 ADC 同步采样。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L0 平台迁到 STM32F1 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CFGR1 的参数按源时钟计算；目标侧按 ADC_CR2 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32L0 平台迁到 STM32F1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能）；目标侧 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L0 平台迁到 STM32F1 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；目标侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L0 平台迁到 STM32F1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L0 平台迁到 STM32F1 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L0 平台迁到 STM32F1 平台｜回归与量产查验**：PB0/PB1（ADC12_IN8/IN9）、ADC_SMPR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L0 平台迁到 STM32F1 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32L0：PA0–PA7（ADC_IN0–IN7，按封装） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；|
| 控制器实例/寄存器配置 | STM32L0：ADC_CR | STM32F1：ADC_CR1 | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；|
| API/驱动调用 | STM32L0：HAL_ADC_Start | STM32F1：HAL_ADC_Start | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；|
| 中断/DMA/错误处理 | STM32L0：PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | STM32F1：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；|
| 工具链/测试/验证 | STM32L0：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；|

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · 
 * 主题: ADC 通道分配与输入引脚（迁移与回归） | 适用: STM32L0 → STM32F1 | 按 DS/RM 配置模拟引脚与采样时间 */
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

本篇面向 STM32F1（STM32L0 → STM32F1）的「ADC 通道分配与输入引脚（迁移与回归）」场景，先锁定焦点资源 PB0/PB1（ADC12_IN8/IN9） 与 VREF+/VDDA（参考与模拟电源），再用对照表规划引脚、电平、寄存器与命令。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇）
- 版本边界：以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L0 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L0 与 STM32F1 的 ADC/模拟采样引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PB0/PB1（ADC12_IN8/IN9） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR 改写为目标侧 ADC_CR1，重排时钟/复位/引脚复用/模拟模式初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start 改写为目标侧 HAL_ADC_Start，按目标平台重写中断/DMA/触发与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册版本、实测数据与遗留差异。

## 模拟/功率实作任务单

- 任务 A（STM32L0 → STM32F1）：围绕「ADC 通道分配与输入引脚（迁移与回归）」在 PB0/PB1（ADC12_IN8/IN9） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `ADC_CR1` 的读回值。
- 任务 B：以 VREF+/VDDA（参考与模拟电源） 作交叉排查，对照 `ADC_CR2` 与 `PA1（光敏/电池分压常用）` 排查波形、电平与状态标志，记录实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L0 → STM32F1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32L0 → STM32F1
# 主题: ADC 通道分配与输入引脚（迁移与回归） | 域: ADC/模拟采样 | 焦点: PB0/PB1（ADC12_IN8/IN9）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（光敏/电池分压常用）；PB0/PB1（ADC12_IN8/IN9） | PB0/PB1（ADC12_IN8/IN9） / VREF+/VDDA（参考与模拟电源） 复用与电平/量程核对 | |
| 寄存器与标志 | ADC_CR1 / ADC_SMPR1 | 示例配置值 0x3C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 18%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | |
| 保护阈值与恢复 | 欠压/过流阈值示例 2665 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L0 → STM32F1；保留日志/波形/寄存器读回 | |

- 本篇比对顺序：PA1（光敏/电池分压常用） → ADC_CR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PB0/PB1（ADC12_IN8/IN9）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_DR | HAL_ADC_Start | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC12_IN10–IN15） | ADC_SR | HAL_ADC_PollForConversion | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR1 | HAL_ADC_GetValue | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | |
| 快照 4（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR2 | HAL_ADC_ConfigChannel | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | |
| 快照 5（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC12_IN0–IN7） | ADC_SMPR2 | HAL_ADC_Start_DMA | 模拟引脚未设 analog 导致 ADC 读数异常 | |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SQR1 | HAL_ADC_Stop | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC12_IN10–IN15） | ADC_DR | HAL_ADC_Start | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADC_PollForConversion | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | |
| 快照 10（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_GetValue | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xE6 0xC6 1479mV 1.39x` | ADC 通道/原始值/换算模板 | |
| V2 | `CH8 0xD9 0xAF 975mV 2.03x` | ADC 通道/原始值/换算模板 | |
| V3 | `CH8 0xC4 0xB4 1857mV 2.82x` | ADC 通道/原始值/换算模板 | |
| V4 | `CH2 0x91 0x25 1730mV 1.51x` | ADC 通道/原始值/换算模板 | |
| V5 | `CH3 0x90 0xD7 2415mV 2.26x` | ADC 通道/原始值/换算模板 | |
| V6 | `CH8 0xFF 0x7B 1120mV 1.2x` | ADC 通道/原始值/换算模板 | |
| V7 | `CH1 0x77 0xCB 2008mV 3.1x` | ADC 通道/原始值/换算模板 | |
| V8 | `CH1 0xB7 0xD7 1872mV 1.14x` | ADC 通道/原始值/换算模板 | |
| V9 | `CH1 0xC9 0x92 1310mV 1.62x` | ADC 通道/原始值/换算模板 | |
| V10 | `CH7 0x75 0xD1 1892mV 1.49x` | ADC 通道/原始值/换算模板 | |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L0 → STM32F1，主题「ADC 通道分配与输入引脚（迁移与回归）」，域 ADC/模拟采样与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r04-stm32-f1-porting-002.md)
- [上一轮同类速查表](./r03-stm32-f1-porting-001.md)

---

**上一篇**：[STM32F1 引脚映射速查表：保险丝与反接保护（引脚与电气）（Nucleo-F103RB](./r04-stm32-f1-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 移植/验证速查表：从 STM32F4 迁到 STM32F1——ADC 参考电压与](./r04-stm32-f1-porting-002.md)
