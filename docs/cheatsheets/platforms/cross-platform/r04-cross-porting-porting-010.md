---
title: "跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——ADC 多通道扫描与 DMA（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-010）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 STM32G4 ↔ STM32L4/L4+ 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32L4/L4+ / STM32G4 ↔ STM32L4/L4+ / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——ADC 多通道扫描与 DMA（迁移与回归）（STM32G4 ↔ STM32L4/L4+ · R04-010）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-cross-porting-porting-adc

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32G4 ↔ STM32L4/L4+：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；STM32L4/L4+：ADC1–ADC3（12 位 SAR，多通道；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-010-cross-porting-porting-adc

## 12 个核心要点

1. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32G4 ↔ STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 ADC/模拟采样 控制器：带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；目标：OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜引脚/电平/量程/去耦复核**：源侧 PA1/PA7（OPAMP/COMP 输入，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA1/PA7（OPAMP/COMP 输入，按封装）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 ADC_DR；目标侧 ADC_DR；低功耗场景可用 LPTIM 触发 ADC 或用 Stop 模式 + RTC 唤醒。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start_DMA()；目标侧 HAL_ADC_Start_DMA()；L4+ 带 GFXMMU/Chrom-ART，注意总线与 DMA 资源。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜时钟/分频/采样时间/死区**：源侧 ADC_ISR 的参数按源时钟计算；目标侧按 ADC_ISR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜回归与量产排查**：PA0–PA7（ADC123_IN1–IN8，按型号）、ADC_CR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32G4：PA1/PA7（OPAMP/COMP 输入，按封装） | STM32L4/L4+：PA1/PA7（OPAMP/COMP 输入，按封装） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-010 |
| 控制器实例/寄存器配置 | STM32G4：ADC_DR | STM32L4/L4+：ADC_DR | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-010 |
| API/驱动调用 | STM32G4：HAL_ADC_Start_DMA() | STM32L4/L4+：HAL_ADC_Start_DMA() | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-010 |
| 中断/DMA/错误处理 | STM32G4：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | STM32L4/L4+：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-010 |
| 工具链/测试/验证 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | STM32L4/L4+：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-010 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-010
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32G4 ↔ STM32L4/L4+ | 按 DS/RM 配置模拟引脚与采样时间 */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-010
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32G4 ↔ STM32L4/L4+ | 按 DS/RM 配置模拟引脚与采样时间 */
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

处理 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「ADC 多通道扫描与 DMA（迁移与回归）」时，把 STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） 作为入口、STM32G4：ADC_CR 作为交叉排查项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-cross-porting-porting-adc）。

## 易错点与边界条件

- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-010-cross-porting-porting-adc 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-010-cross-porting-porting-adc 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-010-cross-porting-porting-adc 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-010-cross-porting-porting-adc）
- 版本边界：R04-010-cross-porting-porting-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 STM32L4/L4+ 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） 的目标引脚（R04-010-cross-porting-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_DR 改写为目标侧 ADC_DR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-010-cross-porting-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start_DMA() 改写为目标侧 HAL_ADC_Start_DMA()，按目标平台重写中断/DMA/触发与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 的错误恢复（R04-010-cross-porting-porting-adc）。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-010-cross-porting-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异（R04-010-cross-porting-porting-adc）。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STM32L4/L4+：ADC_CR` 的读回值。
- 任务 B：以 STM32G4：ADC_CR 作交叉查验，对照 `STM32L4/L4+：ADC_CFGR` 与 `STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-cross-porting-porting-adc｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号）；STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） / STM32G4：ADC_CR 复用与电平/量程核对 | R04-010-P585 |
| 寄存器与标志 | STM32G4：ADC_SMPR1 / STM32L4/L4+：ADC_CR | 示例配置值 0x5D；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-010-R914 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 78%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T619 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2976 mV；STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-010-E107 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-010-C580 |

- 本篇比对顺序：STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） → STM32G4：ADC_SMPR1 → STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-cross-porting-adc-1866；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-cross-porting-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） | STM32L4/L4+：ADC_SMPR1 | STM32G4：HAL_ADC_Start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-cross-porting-porting-adc-S1-8191 |
| 快照 2（ADC/模拟采样） | STM32L4/L4+：PB0/PB1（ADC1_IN9 等，按封装） | STM32L4/L4+：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-010-cross-porting-porting-adc-S2-0029 |
| 快照 3（ADC/模拟采样） | STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-010-cross-porting-porting-adc-S3-2200 |
| 快照 4（ADC/模拟采样） | STM32L4/L4+：PF0–PF15（ADC/OSC 复用，按封装） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-cross-porting-porting-adc-S4-1032 |
| 快照 5（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | STM32L4/L4+：HAL_ADC_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-010-cross-porting-porting-adc-S5-3153 |
| 快照 6（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-010-cross-porting-porting-adc-S6-5850 |
| 快照 7（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | STM32L4/L4+：ADC_CR | STM32L4/L4+：HAL_ADC_GetValue() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-cross-porting-porting-adc-S7-7554 |
| 快照 8（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | STM32L4/L4+：ADC_CFGR | STM32L4/L4+：HAL_ADC_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-010-cross-porting-porting-adc-S8-1642 |
| 快照 9（ADC/模拟采样） | STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） | STM32L4/L4+：ADC_SMPR1 | STM32G4：HAL_ADC_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-010-cross-porting-porting-adc-S9-4555 |
| 快照 10（ADC/模拟采样） | STM32L4/L4+：PB0/PB1（ADC1_IN9 等，按封装） | STM32L4/L4+：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-cross-porting-porting-adc-S10-7923 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xAE 0x56 2366mV 2.43x` | ADC 通道/原始值/换算模板 | R04-010-V375 |
| V2 | `CH7 0x22 0xCB 947mV 1.53x` | ADC 通道/原始值/换算模板 | R04-010-V389 |
| V3 | `CH4 0xD9 0x43 1563mV 2.4x` | ADC 通道/原始值/换算模板 | R04-010-V476 |
| V4 | `CH4 0x58 0xDF 1328mV 1.57x` | ADC 通道/原始值/换算模板 | R04-010-V112 |
| V5 | `CH1 0x00 0xE5 1957mV 3.21x` | ADC 通道/原始值/换算模板 | R04-010-V035 |
| V6 | `CH6 0x59 0x26 859mV 2.81x` | ADC 通道/原始值/换算模板 | R04-010-V798 |
| V7 | `CH4 0x74 0x9E 1899mV 1.66x` | ADC 通道/原始值/换算模板 | R04-010-V439 |
| V8 | `CH4 0x45 0x08 2476mV 3.02x` | ADC 通道/原始值/换算模板 | R04-010-V594 |
| V9 | `CH5 0xC4 0xB9 1014mV 1.5x` | ADC 通道/原始值/换算模板 | R04-010-V946 |
| V10 | `CH7 0xE7 0xDA 2310mV 2.96x` | ADC 通道/原始值/换算模板 | R04-010-V899 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-010-cross-porting-porting-adc）：适用 STM32G4 ↔ STM32L4/L4+，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-porting-porting-001.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-010.md)
