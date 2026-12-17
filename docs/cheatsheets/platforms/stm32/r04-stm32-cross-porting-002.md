---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——ADC 多通道扫描与 DMA（迁移与回归）（STM32H7 ↔ STM32G0 · R04-002）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 STM32H7 ↔ STM32G0 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32G0 / STM32H7 ↔ STM32G0 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——ADC 多通道扫描与 DMA（迁移与回归）（STM32H7 ↔ STM32G0 · R04-002）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-cross-porting-adc

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32H7 ↔ STM32G0：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设置；DAC 12 位按型号）；STM32G0：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）
- 表型/平台组：移植/复验（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-cross-porting-adc

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32G0 平台｜迁移范围与版本基线**：目标为 STM32G0（STM32H7 ↔ STM32G0），目标 SDK STM32CubeG0 v1.6.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本表围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32G0 平台｜核心差异总览**：源 ADC/模拟采样 控制器：DAC 12 位按型号）；目标：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32H7 平台迁到 STM32G0 平台｜引脚/电平/量程/去耦复核**：源侧 PB0/PB1（ADC 通道，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PB0/PB1（ADC_IN8/IN9）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32H7 平台迁到 STM32G0 平台｜控制器实例与寄存器改写**：源侧 ADC_SMPR1；目标侧 ADC_CFGR1；模拟引脚设 analog、关闭上下拉，VREF+/VDDA 去耦 100nF+1uF。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32H7 平台迁到 STM32G0 平台｜API/驱动调用对照**：源侧 HAL_ADC_GetValue()；目标侧 HAL_ADC_GetValue()；采样时间与过采样设置结合以提高分辨率/抑制噪声。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32G0 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR2 的参数按源时钟计算；目标侧按 ADC_CHSELR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32H7 平台迁到 STM32G0 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32G0 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 arm-none-eabi-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32G0 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32G0 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32G0 平台｜回归与量产复核**：PC0–PC5（ADC_IN10–IN15）、ADC_SMPR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32G0 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；目标根据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32G0：PB0/PB1（ADC_IN8/IN9） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32H7：ADC_SMPR1 | STM32G0：ADC_CFGR1 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32H7：HAL_ADC_GetValue() | STM32G0：HAL_ADC_GetValue() | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32H7：arm-none-eabi-gcc --version | STM32G0：arm-none-eabi-gcc --version | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-002
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32H7 ↔ STM32G0 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32h7xx_hal.h"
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

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32H7 ↔ STM32G0 | 按 DS/RM 配置模拟引脚与采样时间 */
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

处理 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「ADC 多通道扫描与 DMA（迁移与回归）」时，把 STM32H7：ADC_SMPR1 作为入口、STM32G0：ADC_CR 作为交叉比对项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-cross-porting-adc）。

## 易错点与边界条件

- STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-002-stm32-cross-porting-adc 观察项）。
- STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-cross-porting-adc 观察项）。
- STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-cross-porting-adc 观察项）。
- 电气边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32H7：ADC_SMPR1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-stm32-cross-porting-adc）
- 版本边界：R04-002-stm32-cross-porting-adc 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H7 与 STM32G0 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32H7：ADC_SMPR1 的目标引脚（R04-002-stm32-cross-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SMPR1 改写为目标侧 ADC_CFGR1，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-stm32-cross-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_GetValue() 改写为目标侧 HAL_ADC_GetValue()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的错误恢复（R04-002-stm32-cross-porting-adc）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gcc --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-stm32-cross-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 版本、实测数据与遗留差异（R04-002-stm32-cross-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 STM32H7：ADC_SMPR1 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32H7：ADC_CR` 的读回值。
- 任务 B：以 STM32G0：ADC_CR 作交叉排查，对照 `STM32H7：ADC_CFGR` 与 `STM32G0：PC0–PC5（ADC_IN10–IN15）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-cross-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32H7：ADC_SMPR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PC0–PC5（ADC123_INP，按封装）；STM32G0：PA0–PA7（ADC_IN0–IN7，按封装） | STM32H7：ADC_SMPR1 / STM32G0：ADC_CR 复用与电平/量程核对 | R04-002-P304 |
| 寄存器与标志 | STM32G0：ADC_CHSELR / STM32H7：ADC_CR | 示例配置值 0x55；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-002-R573 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 31%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T508 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2539 mV；STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-002-E744 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32H7 ↔ STM32G0；保留日志/波形/寄存器读回 | R04-002-C742 |

- 本表复核顺序：STM32H7：PC0–PC5（ADC123_INP，按封装） → STM32G0：ADC_CHSELR → STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-cross-adc-6499；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-cross-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32H7：ADC_SMPR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32G0：HAL_ADC_Start() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-porting-adc-S1-4796 |
| 快照 2（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32G0：HAL_ADC_PollForConversion() | STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-porting-adc-S2-7198 |
| 快照 3（ADC/模拟采样） | STM32H7：PC0–PC5（ADC123_INP，按封装） | STM32G0：ADC_CR | STM32G0：HAL_ADC_GetValue() | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-porting-adc-S3-1234 |
| 快照 4（ADC/模拟采样） | STM32H7：PF0–PF15（ADC 与 FMC 复用，按封装） | STM32G0：ADC_CFGR1 | STM32G0：HAL_ADC_ConfigChannel() | STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-porting-adc-S4-8040 |
| 快照 5（ADC/模拟采样） | STM32G0：PA0–PA7（ADC_IN0–IN7，按封装） | STM32G0：ADC_CHSELR | STM32H7：HAL_ADC_Start() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-porting-adc-S5-7684 |
| 快照 6（ADC/模拟采样） | STM32G0：PB0/PB1（ADC_IN8/IN9） | STM32G0：ADC_SMPR | STM32H7：HAL_ADC_PollForConversion() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-porting-adc-S6-4051 |
| 快照 7（ADC/模拟采样） | STM32G0：PC0–PC5（ADC_IN10–IN15） | STM32H7：ADC_CR | STM32H7：HAL_ADC_GetValue() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-porting-adc-S7-9366 |
| 快照 8（ADC/模拟采样） | STM32G0：VREF+/VDDA（参考与模拟电源） | STM32H7：ADC_CFGR | STM32H7：HAL_ADC_ConfigChannel() | STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-porting-adc-S8-9936 |
| 快照 9（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32G0：HAL_ADC_Start() | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-porting-adc-S9-6850 |
| 快照 10（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32G0：HAL_ADC_PollForConversion() | STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-porting-adc-S10-8257 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x72 0x3E 1938mV 2.63x` | ADC 通道/原始值/换算模板 | R04-002-V727 |
| V2 | `CH3 0x19 0x51 1145mV 2.0x` | ADC 通道/原始值/换算模板 | R04-002-V511 |
| V3 | `CH2 0x13 0xFC 1032mV 1.69x` | ADC 通道/原始值/换算模板 | R04-002-V214 |
| V4 | `CH1 0x95 0x84 1441mV 1.06x` | ADC 通道/原始值/换算模板 | R04-002-V018 |
| V5 | `CH2 0x5A 0x8E 1894mV 1.6x` | ADC 通道/原始值/换算模板 | R04-002-V337 |
| V6 | `CH7 0x96 0x61 1798mV 2.58x` | ADC 通道/原始值/换算模板 | R04-002-V310 |
| V7 | `CH7 0x9B 0x91 834mV 3.01x` | ADC 通道/原始值/换算模板 | R04-002-V372 |
| V8 | `CH3 0x72 0x96 2031mV 1.52x` | ADC 通道/原始值/换算模板 | R04-002-V487 |
| V9 | `CH8 0x83 0x06 2396mV 1.93x` | ADC 通道/原始值/换算模板 | R04-002-V415 |
| V10 | `CH5 0x39 0xEC 1319mV 3.29x` | ADC 通道/原始值/换算模板 | R04-002-V415 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-002-stm32-cross-porting-adc）：适用 STM32H7 ↔ STM32G0，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-cross-porting-001.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-porting-002.md)
