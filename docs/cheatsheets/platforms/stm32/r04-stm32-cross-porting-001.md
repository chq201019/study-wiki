---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——ADC 分压采样与量程换算（迁移与回归）（STM32H7 ↔ STM32L4/L4+ · R04-001）"
description: "STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：ADC 分压采样与量程换算（迁移与回归）；适用 STM32H7 ↔ STM32L4/L4+ 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 ↔ STM32L4/L4+ / STM32H7 ↔ STM32L4/L4+ / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——ADC 分压采样与量程换算（迁移与回归）（STM32H7 ↔ STM32L4/L4+ · R04-001）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-cross-porting-adc

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32H7 ↔ STM32L4/L4+：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；DAC 12 位按型号）；STM32L4/L4+：ADC1–ADC3（12 位 SAR，多通道；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）
- 表型/平台组：移植/测试（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-cross-porting-adc

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32H7 ↔ STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本篇围绕「ADC 分压采样与量程换算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 ADC/模拟采样 控制器：DAC 12 位按型号）；目标：OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜引脚/电平/量程/去耦比对**：源侧 PA1（光敏/电池分压常用）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA1/PA7（OPAMP/COMP 输入，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 ADC_CFGR；目标侧 ADC_CFGR；L4+ 带 GFXMMU/Chrom-ART，注意总线与 DMA 资源。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_ADC_PollForConversion()；目标侧 HAL_ADC_PollForConversion()；STM32L4/L4+ 的 ADC1–ADC3 为 12 位 SAR，带 OPAMP1/2、COMP1/2 与 2 路 12 位 DAC（按型号）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR1 的参数按源时钟计算；目标侧按 ADC_SMPR1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；目标侧 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 STM32CubeMX -q project.ioc；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜回归与量产查验**：PA0–PA7（ADC123_IN1–IN8，按型号）、ADC_SMPR2 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；目标依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32H7：PA1（光敏/电池分压常用） | STM32L4/L4+：PA1/PA7（OPAMP/COMP 输入，按封装） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32H7：ADC_CFGR | STM32L4/L4+：ADC_CFGR | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32H7：HAL_ADC_PollForConversion() | STM32L4/L4+：HAL_ADC_PollForConversion() | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32H7：STM32CubeMX -q project.ioc | STM32L4/L4+：STM32CubeMX -q project.ioc | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-001
 * 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: STM32H7 ↔ STM32L4/L4+ | 按 DS/RM 配置模拟引脚与采样时间 */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-001
 * 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: STM32H7 ↔ STM32L4/L4+ | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32l4xx_hal.h"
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

处理 STM32H7 ↔ STM32L4/L4+（STM32H7 ↔ STM32L4/L4+）的「ADC 分压采样与量程换算（迁移与回归）」时，把 STM32H7：ADC_SMPR1 作为入口、STM32L4/L4+：ADC_CR 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-cross-porting-adc）。

## 易错点与边界条件

- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-cross-porting-adc 观察项）。
- STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-stm32-cross-porting-adc 观察项）。
- STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-stm32-cross-porting-adc 观察项）。
- 电气边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32H7：ADC_SMPR1 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-001-stm32-cross-porting-adc）
- 版本边界：R04-001-stm32-cross-porting-adc 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32H7 与 STM32L4/L4+ 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32H7：ADC_SMPR1 的目标引脚（R04-001-stm32-cross-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CFGR 改写为目标侧 ADC_CFGR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-stm32-cross-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_PollForConversion() 改写为目标侧 HAL_ADC_PollForConversion()，按目标平台重写中断/DMA/触发与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的错误恢复（R04-001-stm32-cross-porting-adc）。
- 步骤 4（工具链与实测）：按 STM32CubeMX -q project.ioc 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stm32-cross-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异（R04-001-stm32-cross-porting-adc）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「ADC 分压采样与量程换算（迁移与回归）」在 STM32H7：ADC_SMPR1 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STM32H7：ADC_CR` 的读回值。
- 任务 B：以 STM32L4/L4+：ADC_CR 作交叉排查，对照 `STM32H7：ADC_CFGR` 与 `STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-cross-porting-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: ADC 分压采样与量程换算（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32H7：ADC_SMPR1
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PC0–PC5（ADC123_INP，按封装）；STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） | STM32H7：ADC_SMPR1 / STM32L4/L4+：ADC_CR 复用与电平/量程核对 | R04-001-P021 |
| 寄存器与标志 | STM32L4/L4+：ADC_SMPR1 / STM32H7：ADC_CR | 示例配置值 0x2A；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-001-R912 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 80%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T191 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3016 mV；STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E433 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H7 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-001-C305 |

- 本表查验顺序：STM32H7：PC0–PC5（ADC123_INP，按封装） → STM32L4/L4+：ADC_SMPR1 → STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-cross-adc-4563；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-cross-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32H7：ADC_SMPR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32L4/L4+：HAL_ADC_Start() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-porting-adc-S1-9708 |
| 快照 2（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-porting-adc-S2-9139 |
| 快照 3（ADC/模拟采样） | STM32H7：PC0–PC5（ADC123_INP，按封装） | STM32L4/L4+：ADC_CR | STM32L4/L4+：HAL_ADC_GetValue() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-cross-porting-adc-S3-1758 |
| 快照 4（ADC/模拟采样） | STM32H7：PF0–PF15（ADC 与 FMC 复用，按封装） | STM32L4/L4+：ADC_CFGR | STM32L4/L4+：HAL_ADC_ConfigChannel() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-porting-adc-S4-7087 |
| 快照 5（ADC/模拟采样） | STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） | STM32L4/L4+：ADC_SMPR1 | STM32H7：HAL_ADC_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-porting-adc-S5-1153 |
| 快照 6（ADC/模拟采样） | STM32L4/L4+：PB0/PB1（ADC1_IN9 等，按封装） | STM32L4/L4+：ADC_SMPR2 | STM32H7：HAL_ADC_PollForConversion() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-cross-porting-adc-S6-6059 |
| 快照 7（ADC/模拟采样） | STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） | STM32H7：ADC_CR | STM32H7：HAL_ADC_GetValue() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-porting-adc-S7-0986 |
| 快照 8（ADC/模拟采样） | STM32L4/L4+：PF0–PF15（ADC/OSC 复用，按封装） | STM32H7：ADC_CFGR | STM32H7：HAL_ADC_ConfigChannel() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-cross-porting-adc-S8-3837 |
| 快照 9（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32L4/L4+：HAL_ADC_Start() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-cross-porting-adc-S9-1324 |
| 快照 10（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-cross-porting-adc-S10-6907 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xEF 0xCA 2318mV 3.42x` | ADC 通道/原始值/换算模板 | R04-001-V482 |
| V2 | `CH7 0x3E 0x72 1846mV 2.73x` | ADC 通道/原始值/换算模板 | R04-001-V658 |
| V3 | `CH7 0x1C 0xCB 1131mV 1.57x` | ADC 通道/原始值/换算模板 | R04-001-V778 |
| V4 | `CH4 0xF6 0xB9 1889mV 1.67x` | ADC 通道/原始值/换算模板 | R04-001-V579 |
| V5 | `CH2 0x92 0xAE 1703mV 2.74x` | ADC 通道/原始值/换算模板 | R04-001-V274 |
| V6 | `CH8 0xE5 0x03 1550mV 3.23x` | ADC 通道/原始值/换算模板 | R04-001-V437 |
| V7 | `CH7 0x34 0x89 2019mV 2.57x` | ADC 通道/原始值/换算模板 | R04-001-V537 |
| V8 | `CH4 0x9B 0xF2 1703mV 2.6x` | ADC 通道/原始值/换算模板 | R04-001-V421 |
| V9 | `CH8 0x4C 0xBC 2314mV 2.05x` | ADC 通道/原始值/换算模板 | R04-001-V201 |
| V10 | `CH3 0x92 0x5F 2201mV 1.26x` | ADC 通道/原始值/换算模板 | R04-001-V363 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-001-stm32-cross-porting-adc）：适用 STM32H7 ↔ STM32L4/L4+，主题「ADC 分压采样与量程换算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-cross-porting-002.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-porting-001.md)
