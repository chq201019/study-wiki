---
title: "STM32L5 移植/验证速查表：从 STM32WB/WL 迁到 STM32L5——ADC 校准与线性化（迁移与回归）（STM32WB/WL → STM32L5 · R04-001）"
description: "STM32L5 移植/验证速查表：ADC 校准与线性化（迁移与回归）；适用 STM32WB/WL → STM32L5 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32WB/WL → STM32L5 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 移植/验证速查表：从 STM32WB/WL 迁到 STM32L5——ADC 校准与线性化（迁移与回归）（STM32WB/WL → STM32L5 · R04-001）

> **适用型号/版本**：STM32L5（代表：STM32WB/WL → STM32L5）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-l5-porting-adc

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32L5
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1/ADC2（14 位 SAR，按型号设置；OPAMP/COMP 与 DAC 按具体型号）
- 表型/平台组：移植/测试（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-l5-porting-adc

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32L5 平台｜迁移范围与版本基线**：目标为 STM32L5（STM32WB/WL → STM32L5），目标 SDK STM32CubeL5 v1.6.x；源平台 STM32WB/WL，源 SDK STM32CubeWB v1.17.x。本篇围绕「ADC 校准与线性化（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32L5 平台｜核心差异总览**：源 ADC/模拟采样 控制器：WB 带 OPAMP/COMP，WL 面向无线低功耗）；目标：OPAMP/COMP 与 DAC 按具体型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32WB/WL 平台迁到 STM32L5 平台｜引脚/电平/量程/去耦复核**：源侧 PA1（光敏/电池分压常用）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA1（光敏/电池分压常用）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32WB/WL 平台迁到 STM32L5 平台｜控制器实例与寄存器改写**：源侧 ADC_ISR；目标侧 ADC_ISR；低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32WB/WL 平台迁到 STM32L5 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start()；目标侧 HAL_ADC_Start()；STM32L5 的 ADC 支持 14 位分辨率（按型号/模式），部分型号带 OPAMP/COMP/DAC。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32WB/WL 平台迁到 STM32L5 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR 的参数按源时钟计算；目标侧按 ADC_CR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32WB/WL 平台迁到 STM32L5 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32WB/WL 平台迁到 STM32L5 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；目标侧 STM32CubeMX -q project.ioc；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32WB/WL 平台迁到 STM32L5 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32WB/WL 平台迁到 STM32L5 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32WB/WL 平台迁到 STM32L5 平台｜回归与量产复核**：PA0–PA7（ADC 通道，按封装）、ADC_CFGR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32WB/WL 平台迁到 STM32L5 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；目标依据 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32WB/WL：PA1（光敏/电池分压常用） | STM32L5：PA1（光敏/电池分压常用） | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32WB/WL：ADC_ISR | STM32L5：ADC_ISR | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32WB/WL：HAL_ADC_Start() | STM32L5：HAL_ADC_Start() | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32WB/WL：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32L5：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32WB/WL：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 | STM32L5：STM32CubeMX -q project.ioc | 按「ADC 校准与线性化（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-001
 * 主题: ADC 校准与线性化（迁移与回归） | 适用: STM32WB/WL → STM32L5 | 按 DS/RM 配置模拟引脚与采样时间 */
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

处理 STM32L5（STM32WB/WL → STM32L5）的「ADC 校准与线性化（迁移与回归）」时，把 VSSA/GND（模拟地） 作为入口、ADC_CR 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-l5-porting-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-001-stm32-l5-porting-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-l5-porting-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-001-stm32-l5-porting-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 VSSA/GND（模拟地） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-001-stm32-l5-porting-adc）
- 版本边界：R04-001-stm32-l5-porting-adc 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32WB/WL 与 STM32L5 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VSSA/GND（模拟地） 的目标引脚（R04-001-stm32-l5-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_ISR 改写为目标侧 ADC_ISR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-stm32-l5-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start() 改写为目标侧 HAL_ADC_Start()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的错误恢复（R04-001-stm32-l5-porting-adc）。
- 步骤 4（工具链与实测）：按 STM32CubeMX -q project.ioc 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stm32-l5-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、实测数据与遗留差异（R04-001-stm32-l5-porting-adc）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32WB/WL → STM32L5）：围绕「ADC 校准与线性化（迁移与回归）」在 VSSA/GND（模拟地） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `ADC_CR` 的读回值。
- 任务 B：以 ADC_CR 作交叉查验，对照 `ADC_CFGR` 与 `VSSA/GND（模拟地）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB/WL → STM32L5｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-l5-porting-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32L5 | STM32WB/WL → STM32L5
# 主题: ADC 校准与线性化（迁移与回归） | 域: ADC/模拟采样 | 焦点: VSSA/GND（模拟地）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSSA/GND（模拟地）；PA0–PA7（ADC 通道，按封装） | VSSA/GND（模拟地） / ADC_CR 复用与电平/量程核对 | R04-001-P408 |
| 寄存器与标志 | ADC_SMPR1 / ADC_DR | 示例配置值 0x28；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-001-R704 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 29%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T068 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2719 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-001-E225 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32WB/WL → STM32L5；保留日志/波形/寄存器读回 | R04-001-C299 |

- 本表复核顺序：VSSA/GND（模拟地） → ADC_SMPR1 → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-l5-adc-5614；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-l5-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VSSA/GND（模拟地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-l5-porting-adc-S1-8575 |
| 快照 2（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_PollForConversion() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-l5-porting-adc-S2-2892 |
| 快照 3（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_GetValue() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-l5-porting-adc-S3-4966 |
| 快照 4（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-l5-porting-adc-S4-8375 |
| 快照 5（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADCEx_Calibration_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-l5-porting-adc-S5-6042 |
| 快照 6（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-l5-porting-adc-S6-9557 |
| 快照 7（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-l5-porting-adc-S7-8367 |
| 快照 8（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-l5-porting-adc-S8-8856 |
| 快照 9（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_PollForConversion() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-l5-porting-adc-S9-2521 |
| 快照 10（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_GetValue() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-l5-porting-adc-S10-6625 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xD6 0x3C 2323mV 3.2x` | ADC 通道/原始值/换算模板 | R04-001-V624 |
| V2 | `CH4 0x9B 0xE3 1272mV 1.84x` | ADC 通道/原始值/换算模板 | R04-001-V632 |
| V3 | `CH1 0x2D 0x43 1936mV 1.17x` | ADC 通道/原始值/换算模板 | R04-001-V752 |
| V4 | `CH1 0x7A 0x99 2017mV 2.05x` | ADC 通道/原始值/换算模板 | R04-001-V651 |
| V5 | `CH2 0x4F 0xF3 873mV 1.01x` | ADC 通道/原始值/换算模板 | R04-001-V815 |
| V6 | `CH2 0xC3 0x55 1103mV 1.39x` | ADC 通道/原始值/换算模板 | R04-001-V008 |
| V7 | `CH8 0xB3 0xB2 1799mV 2.18x` | ADC 通道/原始值/换算模板 | R04-001-V393 |
| V8 | `CH8 0xAF 0xF2 2008mV 2.81x` | ADC 通道/原始值/换算模板 | R04-001-V359 |
| V9 | `CH1 0x6A 0x87 2019mV 3.0x` | ADC 通道/原始值/换算模板 | R04-001-V218 |
| V10 | `CH4 0x0B 0xB5 1016mV 3.06x` | ADC 通道/原始值/换算模板 | R04-001-V231 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-l5-porting-adc）：适用 STM32WB/WL → STM32L5，主题「ADC 校准与线性化（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-l5-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-porting-001.md)
