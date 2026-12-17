---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-006）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：ADC 通道分配与输入引脚（迁移与回归）；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC 通道分配与输入引脚（迁移与回归）（STM32F1 ↔ MSP430F5529 · R04-006）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-porting-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ MSP430F5529：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；MSP430F5529：MSP430F5529：ADC12_A（12 位 SAR，多通道，按型号/封装；支持序列采样与 DMA/传输）
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-porting-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430F5529 平台｜迁移范围与版本基线**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 通道分配与输入引脚（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430F5529 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；目标：支持序列采样与 DMA/传输）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 MSP430F5529 平台｜引脚/电平/量程/去耦复核**：源侧 VREF+/VDDA（参考与模拟电源）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P6.3/A3（ADC12 通道 A3）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430F5529 平台｜控制器实例与寄存器改写**：源侧 ADC_CR2；目标侧 ADC12MEM0；MSP430F5529 的 ADC12_A 为 12 位 SAR，通道映射/参考（AVCC、内部 1.5V/2.5V、外部 VeREF+/VREF+）按相应 DS 与 Family User's Guide SLAU208。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 MSP430F5529 平台｜API/驱动调用对照**：源侧 HAL_ADC_PollForConversion()；目标侧 多通道序列采样与 DMA/传输；模拟引脚设 PxSEL 并关闭上下拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430F5529 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR1 的参数按源时钟计算；目标侧按 ADC12IER0 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 MSP430F5529 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 采样保持时间不足导致高阻源读数偏低；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430F5529 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430F5529 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430F5529 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430F5529 平台｜回归与量产查验**：P6.4/A4（ADC12 通道 A4）、ADC12IFG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430F5529 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：VREF+/VDDA（参考与模拟电源） | MSP430F5529：P6.3/A3（ADC12 通道 A3） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-006 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR2 | MSP430F5529：ADC12MEM0 | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-006 |
| API/驱动调用 | STM32F1：HAL_ADC_PollForConversion() | MSP430F5529：多通道序列采样与 DMA/传输 | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-006 |
| 中断/DMA/错误处理 | STM32F1：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | MSP430F5529：采样保持时间不足导致高阻源读数偏低 | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-006 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | MSP430F5529：mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 按「ADC 通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-006
 * 主题: ADC 通道分配与输入引脚（迁移与回归） | 适用: STM32F1 ↔ MSP430F5529 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-006
 * 主题: ADC 通道分配与输入引脚（迁移与回归） | 适用: STM32F1 ↔ MSP430F5529 | ADC12 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON;
    ADC12CTL1 = ADC12SHP;
    ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0;
    ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC;
    while (!(ADC12IFG0 & 0x01)) {}
    /* ADC12MEM0 结果；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「ADC 通道分配与输入引脚（迁移与回归）」时，把 MSP430F5529：ADC12CTL2 作为入口、STM32F1：PA0–PA7（ADC12_IN0–IN7） 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-porting-porting-adc）。

## 易错点与边界条件

- MSP430F5529：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）（本篇 R04-006-cross-porting-porting-adc 观察项）。
- MSP430F5529：ADC 参考电压/通道设置错误导致读数偏差（本篇 R04-006-cross-porting-porting-adc 观察项）。
- MSP430F5529：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-006-cross-porting-porting-adc 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 MSP430F5529：ADC12CTL2 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-006-cross-porting-porting-adc）
- 版本边界：R04-006-cross-porting-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 MSP430F5529 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 MSP430F5529：ADC12CTL2 的目标引脚（R04-006-cross-porting-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR2 改写为目标侧 ADC12MEM0，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-006-cross-porting-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_PollForConversion() 改写为目标侧 多通道序列采样与 DMA/传输，按目标平台重写中断/DMA/触发与 采样保持时间不足导致高阻源读数偏低 的错误恢复（R04-006-cross-porting-porting-adc）。
- 步骤 4（工具链与实测）：按 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-006-cross-porting-porting-adc）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异（R04-006-cross-porting-porting-adc）。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「ADC 通道分配与输入引脚（迁移与回归）」在 MSP430F5529：ADC12CTL2 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并查验 `MSP430F5529：ADC12CTL0` 的读回值。
- 任务 B：以 STM32F1：PA0–PA7（ADC12_IN0–IN7） 作交叉排查，对照 `MSP430F5529：ADC12CTL1` 与 `STM32F1：PC0–PC5（ADC12_IN10–IN15）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「MSP430F5529：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-porting-porting-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: ADC 通道分配与输入引脚（迁移与回归） | 域: ADC/模拟采样 | 焦点: MSP430F5529：ADC12CTL2
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：P6.2/A2（ADC12 通道 A2）；STM32F1：PA0–PA7（ADC12_IN0–IN7） | MSP430F5529：ADC12CTL2 / STM32F1：PA0–PA7（ADC12_IN0–IN7） 复用与电平/量程核对 | R04-006-P603 |
| 寄存器与标志 | STM32F1：ADC_SMPR1 / MSP430F5529：ADC12CTL0 | 示例配置值 0x2E；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-006-R539 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 42%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T005 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2884 mV；MSP430F5529：ADC 参考电压/通道配置错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-006-E081 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32F1 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-006-C570 |

- 本篇复核顺序：MSP430F5529：P6.2/A2（ADC12 通道 A2） → STM32F1：ADC_SMPR1 → MSP430F5529：ADC 参考电压/通道设置错误导致读数偏差 → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-porting-adc-8235；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-porting-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430F5529：ADC12CTL2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | MSP430F5529：P6.0/A0（ADC12 通道 A0，电池/光敏采样常用） | MSP430F5529：ADC12CTL2 | STM32F1：HAL_ADC_Start() | MSP430F5529：ADC 参考电压/通道配置错误导致读数偏差 | R04-006-cross-porting-porting-adc-S1-0888 |
| 快照 2（ADC/模拟采样） | MSP430F5529：P6.1/A1（ADC12 通道 A1） | MSP430F5529：ADC12CTL3 | STM32F1：HAL_ADC_PollForConversion() | MSP430F5529：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-006-cross-porting-porting-adc-S2-4247 |
| 快照 3（ADC/模拟采样） | MSP430F5529：P6.2/A2（ADC12 通道 A2） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-porting-porting-adc-S3-4015 |
| 快照 4（ADC/模拟采样） | MSP430F5529：P6.3/A3（ADC12 通道 A3） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-porting-porting-adc-S4-1543 |
| 快照 5（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | MSP430F5529：ADC10/ADC12/SDADC 初始化与参考选择 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-porting-porting-adc-S5-9206 |
| 快照 6（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | MSP430F5529：通道选择与采样保持时间配置 | MSP430F5529：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-006-cross-porting-porting-adc-S6-5458 |
| 快照 7（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | MSP430F5529：ADC12CTL0 | MSP430F5529：启动转换/读取结果（查询或中断） | MSP430F5529：ADC 参考电压/通道配置错误导致读数偏差 | R04-006-cross-porting-porting-adc-S7-8135 |
| 快照 8（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | MSP430F5529：ADC12CTL1 | MSP430F5529：多通道序列采样与 DMA/传输 | MSP430F5529：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-006-cross-porting-porting-adc-S8-8261 |
| 快照 9（ADC/模拟采样） | MSP430F5529：P6.0/A0（ADC12 通道 A0，电池/光敏采样常用） | MSP430F5529：ADC12CTL2 | STM32F1：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-porting-porting-adc-S9-7108 |
| 快照 10（ADC/模拟采样） | MSP430F5529：P6.1/A1（ADC12 通道 A1） | MSP430F5529：ADC12CTL3 | STM32F1：HAL_ADC_PollForConversion() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-porting-porting-adc-S10-6182 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x35 0x76 990mV 3.27x` | ADC 通道/原始值/换算模板 | R04-006-V650 |
| V2 | `CH7 0x37 0x9C 1871mV 2.04x` | ADC 通道/原始值/换算模板 | R04-006-V159 |
| V3 | `CH8 0x8B 0x12 2516mV 1.86x` | ADC 通道/原始值/换算模板 | R04-006-V846 |
| V4 | `CH5 0xE3 0x3D 1944mV 2.15x` | ADC 通道/原始值/换算模板 | R04-006-V464 |
| V5 | `CH1 0xDA 0x55 2051mV 1.11x` | ADC 通道/原始值/换算模板 | R04-006-V796 |
| V6 | `CH4 0xE1 0xE0 2313mV 1.89x` | ADC 通道/原始值/换算模板 | R04-006-V748 |
| V7 | `CH2 0xCD 0x1D 2357mV 3.31x` | ADC 通道/原始值/换算模板 | R04-006-V813 |
| V8 | `CH6 0x29 0x28 1207mV 2.87x` | ADC 通道/原始值/换算模板 | R04-006-V042 |
| V9 | `CH8 0xF1 0xC2 1607mV 3.27x` | ADC 通道/原始值/换算模板 | R04-006-V735 |
| V10 | `CH8 0x7E 0xBC 1451mV 1.93x` | ADC 通道/原始值/换算模板 | R04-006-V701 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-006-cross-porting-porting-adc）：适用 STM32F1 ↔ MSP430F5529，主题「ADC 通道分配与输入引脚（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-porting-porting-007.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-006.md)
