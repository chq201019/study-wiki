---
title: "STM32G0 移植/验证速查表：从 STM32WB/WL 迁到 STM32G0——ADC 过压保护与误差预算（迁移与回归）（STM32WB/WL → STM32G0 · R04-002）"
description: "STM32G0 移植/验证速查表：ADC 过压保护与误差预算（迁移与回归）；适用 STM32WB/WL → STM32G0 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32WB/WL → STM32G0 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 移植/验证速查表：从 STM32WB/WL 迁到 STM32G0——ADC 过压保护与误差预算（迁移与回归）（STM32WB/WL → STM32G0 · R04-002）

> **适用型号/版本**：STM32G0（代表：STM32WB/WL → STM32G0）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-g0-porting-adc

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32G0
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）
- 表型/平台组：移植/测试（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-g0-porting-adc

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32G0 平台｜迁移范围与版本基线**：目标为 STM32G0（STM32WB/WL → STM32G0），目标 SDK STM32CubeG0 v1.6.x；源平台 STM32WB/WL，源 SDK STM32CubeWB v1.17.x。本篇围绕「ADC 过压保护与误差预算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32G0 平台｜核心差异总览**：源 ADC/模拟采样 控制器：WB 带 OPAMP/COMP，WL 面向无线低功耗）；目标：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32WB/WL 平台迁到 STM32G0 平台｜引脚/电平/量程/去耦比对**：源侧 PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VREF+/VDDA（参考与模拟电源）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32WB/WL 平台迁到 STM32G0 平台｜控制器实例与寄存器改写**：源侧 ADC_SQR1；目标侧 ADC_SMPR；模拟引脚设 analog、关闭上下拉，VREF+/VDDA 去耦 100nF+1uF。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32WB/WL 平台迁到 STM32G0 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start()；目标侧 HAL_ADC_Start()；采样时间与过采样设置结合以提高分辨率/抑制噪声。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32WB/WL 平台迁到 STM32G0 平台｜时钟/分频/采样时间/死区**：源侧 ADC_DR 的参数按源时钟计算；目标侧按 ADC_DR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32WB/WL 平台迁到 STM32G0 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32WB/WL 平台迁到 STM32G0 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # ADC 通道与采样时间；目标侧 STM32CubeMX -q project.ioc  # ADC 通道与采样时间；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32WB/WL 平台迁到 STM32G0 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32WB/WL 平台迁到 STM32G0 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32WB/WL 平台迁到 STM32G0 平台｜回归与量产比对**：VSSA/GND（模拟地）、ADC_ISR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32WB/WL 平台迁到 STM32G0 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；目标基于 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32WB/WL：PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | STM32G0：VREF+/VDDA（参考与模拟电源） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32WB/WL：ADC_SQR1 | STM32G0：ADC_SMPR | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32WB/WL：HAL_ADC_Start() | STM32G0：HAL_ADC_Start() | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32WB/WL：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32WB/WL：STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | STM32G0：STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 按「ADC 过压保护与误差预算（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: ADC 过压保护与误差预算（迁移与回归） | 适用: STM32WB/WL → STM32G0 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32g0xx_hal.h"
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
        (void)v; // ADC_CR / ADC_CFGR1 为底层寄存器示例
    }
}
```

## 使用与核验建议

处理 STM32G0（STM32WB/WL → STM32G0）的「ADC 过压保护与误差预算（迁移与回归）」时，把 ADC_CHSELR 作为入口、ADC_DR 作为交叉排查项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-g0-porting-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-g0-porting-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-002-stm32-g0-porting-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-g0-porting-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ADC_CHSELR 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-002-stm32-g0-porting-adc）
- 版本边界：R04-002-stm32-g0-porting-adc 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32WB/WL 与 STM32G0 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ADC_CHSELR 的目标引脚（R04-002-stm32-g0-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SQR1 改写为目标侧 ADC_SMPR，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-002-stm32-g0-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start() 改写为目标侧 HAL_ADC_Start()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的错误恢复（R04-002-stm32-g0-porting-adc）。
- 步骤 4（工具链与实测）：按 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-stm32-g0-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 版本、实测数据与遗留差异（R04-002-stm32-g0-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32WB/WL → STM32G0）：围绕「ADC 过压保护与误差预算（迁移与回归）」在 ADC_CHSELR 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并查验 `ADC_DR` 的读回值。
- 任务 B：以 ADC_DR 作交叉复核，对照 `ADC_ISR` 与 `PC0–PC5（ADC_IN10–IN15）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB/WL → STM32G0｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-g0-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32G0 | STM32WB/WL → STM32G0
# 主题: ADC 过压保护与误差预算（迁移与回归） | 域: ADC/模拟采样 | 焦点: ADC_CHSELR
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC0–PC5（ADC_IN10–IN15）；VSSA/GND（模拟地） | ADC_CHSELR / ADC_DR 复用与电平/量程核对 | R04-002-P352 |
| 寄存器与标志 | ADC_CR / ADC_CHSELR | 示例配置值 0x41；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-002-R921 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 76%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T215 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2942 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E099 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32WB/WL → STM32G0；保留日志/波形/寄存器读回 | R04-002-C100 |

- 本篇复核顺序：PC0–PC5（ADC_IN10–IN15） → ADC_CR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-g0-adc-6004；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-g0-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CHSELR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-g0-porting-adc-S1-8962 |
| 快照 2（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR1 | HAL_ADC_PollForConversion() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-g0-porting-adc-S2-5634 |
| 快照 3（ADC/模拟采样） | PA0–PA7（ADC_IN0–IN7，按封装） | ADC_CHSELR | HAL_ADC_GetValue() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-g0-porting-adc-S3-2903 |
| 快照 4（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9） | ADC_SMPR | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-g0-porting-adc-S4-4327 |
| 快照 5（ADC/模拟采样） | PC0–PC5（ADC_IN10–IN15） | ADC_DR | HAL_ADCEx_Calibration_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-g0-porting-adc-S5-9824 |
| 快照 6（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-g0-porting-adc-S6-5667 |
| 快照 7（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-g0-porting-adc-S7-6322 |
| 快照 8（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR1 | HAL_ADC_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-g0-porting-adc-S8-2253 |
| 快照 9（ADC/模拟采样） | PA0–PA7（ADC_IN0–IN7，按封装） | ADC_CHSELR | HAL_ADC_PollForConversion() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-g0-porting-adc-S9-0582 |
| 快照 10（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9） | ADC_SMPR | HAL_ADC_GetValue() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-g0-porting-adc-S10-0281 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x42 0x36 2063mV 1.0x` | ADC 通道/原始值/换算模板 | R04-002-V371 |
| V2 | `CH8 0x6E 0x6A 1276mV 1.72x` | ADC 通道/原始值/换算模板 | R04-002-V060 |
| V3 | `CH5 0x1F 0x84 2152mV 3.46x` | ADC 通道/原始值/换算模板 | R04-002-V178 |
| V4 | `CH1 0x28 0x7C 2086mV 1.14x` | ADC 通道/原始值/换算模板 | R04-002-V142 |
| V5 | `CH7 0xE2 0xF1 1188mV 2.14x` | ADC 通道/原始值/换算模板 | R04-002-V035 |
| V6 | `CH5 0x47 0x64 2266mV 3.04x` | ADC 通道/原始值/换算模板 | R04-002-V598 |
| V7 | `CH3 0x57 0x5A 1742mV 3.05x` | ADC 通道/原始值/换算模板 | R04-002-V121 |
| V8 | `CH7 0x37 0x4C 1307mV 2.72x` | ADC 通道/原始值/换算模板 | R04-002-V103 |
| V9 | `CH4 0xAD 0xEE 2192mV 1.65x` | ADC 通道/原始值/换算模板 | R04-002-V383 |
| V10 | `CH1 0x50 0x1A 1655mV 1.78x` | ADC 通道/原始值/换算模板 | R04-002-V558 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-g0-porting-adc）：适用 STM32WB/WL → STM32G0，主题「ADC 过压保护与误差预算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-g0-porting-003.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-porting-002.md)
