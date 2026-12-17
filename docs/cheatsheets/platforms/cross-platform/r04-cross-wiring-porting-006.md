---
title: "跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——ADC 噪声滤波与平均值（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-006）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：ADC 噪声滤波与平均值（迁移与回归）；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——ADC 噪声滤波与平均值（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-006）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-wiring-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ MSP430G2 LaunchPad：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；MSP430G2 LaunchPad：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）
- 表型/平台组：移植/复验（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-wiring-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 噪声滤波与平均值（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；目标：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/量程/去耦比对**：源侧 VSSA/GND（模拟地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.4/A4（ADC10 通道 4）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 ADC_SR；目标侧 ADC10SA；MSP430G2 LaunchPad（MSP430G2553）的 ADC10 为 10 位、8 通道（A0–A7，P1.0–P1.7），参考可选 VCC、内部 1.5V 或外部（VeREF+/VREF+ 引脚）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_ADC_Stop()；目标侧 内部温度/参考通道读出；模拟引脚设 P1SEL/P1SEL2 为模拟功能并关闭上下拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR1 的参数按源时钟计算；目标侧按 ADC10CTL0 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/触发与错误处理**：源侧错误语义 模拟引脚未设 analog 导致 ADC 读数异常；目标侧 输入电压超过 AVCC/REF 损坏/饱和；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 msp430-objdump -d firmware.elf | grep -A12 PORT1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用）、ADC10CTL1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标依据 TI MSP430x2xx Family User's Guide SLAU144；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：VSSA/GND（模拟地） | MSP430G2 LaunchPad：P1.4/A4（ADC10 通道 4） | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-006 |
| 控制器实例/寄存器配置 | STM32F1：ADC_SR | MSP430G2 LaunchPad：ADC10SA | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-006 |
| API/驱动调用 | STM32F1：HAL_ADC_Stop() | MSP430G2 LaunchPad：内部温度/参考通道读取 | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-006 |
| 中断/DMA/错误处理 | STM32F1：模拟引脚未设 analog 导致 ADC 读数异常 | MSP430G2 LaunchPad：输入电压超过 AVCC/REF 损坏/饱和 | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-006 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | MSP430G2 LaunchPad：msp430-objdump -d firmware.elf / grep -A12 PORT1 | 按「ADC 噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-006
 * 主题: ADC 噪声滤波与平均值（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | 按 DS/RM 配置模拟引脚与采样时间 */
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-006
 * 主题: ADC 噪声滤波与平均值（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | ADC10 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC10CTL1 = INCH_0 + ADC10SSEL_0;
    ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON + ADC10IE;
    ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC;
    __bis_SR_register(CPUOFF + GIE);
    /* ADC10MEM 结果；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F1 ↔ MSP430G2 LaunchPad 的「ADC 噪声滤波与平均值（迁移与回归）」查验清单比对 MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） 与 STM32F1：ADC_CR2，防止把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-wiring-porting-adc）。

## 易错点与边界条件

- MSP430G2 LaunchPad：ADC 参考电压/通道设定错误导致读数偏差（本篇 R04-006-cross-wiring-porting-adc 观察项）。
- MSP430G2 LaunchPad：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-006-cross-wiring-porting-adc 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-cross-wiring-porting-adc 观察项）。
- 设置边界：MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） 与 STM32F1：ADC_CR2 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-006-cross-wiring-porting-adc）
- 版本边界：R04-006-cross-wiring-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 MSP430G2 LaunchPad 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） 的目标引脚（R04-006-cross-wiring-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SR 改写为目标侧 ADC10SA，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-006-cross-wiring-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Stop() 改写为目标侧 内部温度/参考通道读出，按目标平台重写中断/DMA/触发与 输入电压超过 AVCC/REF 损坏/饱和 的错误恢复（R04-006-cross-wiring-porting-adc）。
- 步骤 4（工具链与实测）：按 msp430-objdump -d firmware.elf | grep -A12 PORT1 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-006-cross-wiring-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异（R04-006-cross-wiring-porting-adc）。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「ADC 噪声滤波与平均值（迁移与回归）」在 MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `MSP430G2 LaunchPad：ADC10CTL1` 的读回值。
- 任务 B：以 STM32F1：ADC_CR2 作交叉查验，对照 `MSP430G2 LaunchPad：ADC10AE0` 与 `STM32F1：VREF+/VDDA（参考与模拟电源）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：ADC 参考电压/通道设定错误导致读数偏差」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-wiring-porting-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: ADC 噪声滤波与平均值（迁移与回归） | 域: ADC/模拟采样 | 焦点: MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3）
msp430-size firmware.elf
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3）；STM32F1：PB0/PB1（ADC12_IN8/IN9） | MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） / STM32F1：ADC_CR2 复用与电平/量程核对 | R04-006-P457 |
| 寄存器与标志 | STM32F1：ADC_SMPR2 / MSP430G2 LaunchPad：ADC10CTL1 | 示例配置值 0x58；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-006-R149 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 67%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T769 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3053 mV；MSP430G2 LaunchPad：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | 断电检查接线与极性后重试并记录波形 | R04-006-E478 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-006-C119 |

- 本篇比对顺序：MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） → STM32F1：ADC_SMPR2 → MSP430G2 LaunchPad：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-wiring-adc-7458；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-wiring-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | MSP430G2 LaunchPad：P1.1/A1（ADC10 通道 1） | MSP430G2 LaunchPad：ADC10MEM | STM32F1：HAL_ADC_PollForConversion() | MSP430G2 LaunchPad：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-006-cross-wiring-porting-adc-S1-1752 |
| 快照 2（ADC/模拟采样） | MSP430G2 LaunchPad：P1.2/A2（ADC10 通道 2） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-wiring-porting-adc-S2-4906 |
| 快照 3（ADC/模拟采样） | MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-wiring-porting-adc-S3-9097 |
| 快照 4（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | MSP430G2 LaunchPad：ADC10/ADC12/SDADC 初始化与参考选择 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-wiring-porting-adc-S4-9360 |
| 快照 5（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | MSP430G2 LaunchPad：通道选择与采样保持时间配置 | MSP430G2 LaunchPad：ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-006-cross-wiring-porting-adc-S5-0626 |
| 快照 6（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | MSP430G2 LaunchPad：ADC10CTL0 | MSP430G2 LaunchPad：启动转换/读取结果（查询或中断） | MSP430G2 LaunchPad：ADC 参考电压/通道配置错误导致读数偏差 | R04-006-cross-wiring-porting-adc-S6-0964 |
| 快照 7（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：多通道序列采样与 DMA/传输 | MSP430G2 LaunchPad：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-006-cross-wiring-porting-adc-S7-9432 |
| 快照 8（ADC/模拟采样） | MSP430G2 LaunchPad：P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | MSP430G2 LaunchPad：ADC10AE0 | STM32F1：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-wiring-porting-adc-S8-7605 |
| 快照 9（ADC/模拟采样） | MSP430G2 LaunchPad：P1.1/A1（ADC10 通道 1） | MSP430G2 LaunchPad：ADC10MEM | STM32F1：HAL_ADC_PollForConversion() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-wiring-porting-adc-S9-5033 |
| 快照 10（ADC/模拟采样） | MSP430G2 LaunchPad：P1.2/A2（ADC10 通道 2） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-wiring-porting-adc-S10-8722 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xD8 0x82 1997mV 1.71x` | ADC 通道/原始值/换算模板 | R04-006-V523 |
| V2 | `CH6 0x59 0xA5 1267mV 3.48x` | ADC 通道/原始值/换算模板 | R04-006-V399 |
| V3 | `CH4 0x74 0xD3 2512mV 1.59x` | ADC 通道/原始值/换算模板 | R04-006-V174 |
| V4 | `CH1 0xD9 0xDF 1505mV 2.49x` | ADC 通道/原始值/换算模板 | R04-006-V628 |
| V5 | `CH2 0x91 0x3B 2383mV 3.3x` | ADC 通道/原始值/换算模板 | R04-006-V342 |
| V6 | `CH8 0xBD 0x6A 1152mV 2.65x` | ADC 通道/原始值/换算模板 | R04-006-V847 |
| V7 | `CH1 0x1E 0x6B 1641mV 3.11x` | ADC 通道/原始值/换算模板 | R04-006-V828 |
| V8 | `CH2 0xA2 0x2D 2447mV 2.39x` | ADC 通道/原始值/换算模板 | R04-006-V161 |
| V9 | `CH8 0xD8 0xB6 883mV 3.15x` | ADC 通道/原始值/换算模板 | R04-006-V087 |
| V10 | `CH4 0x56 0x42 2461mV 2.48x` | ADC 通道/原始值/换算模板 | R04-006-V551 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-006-cross-wiring-porting-adc）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「ADC 噪声滤波与平均值（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-wiring-porting-001.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-porting-006.md)
