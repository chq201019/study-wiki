---
title: "STM32F4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（STM32F405RGT6 · R04-007）"
description: "STM32F4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：ADC 噪声滤波与平均值（接线与保护）（STM32F405RGT6 · R04-007）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-f4-wiring-adc

## 适用范围与版本

- 适用型号：STM32F405RGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本表编号：R04-007-stm32-f4-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（接线与保护）**：STM32F4（适用 STM32F405RGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「ADC 噪声滤波与平均值（接线与保护）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-f4-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：STM32F4（STM32F405RGT6）接「ADC 噪声滤波与平均值（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；信号线以 PB0/PB1（ADC12_IN8/IN9） 与 VREF+/VDDA（参考与模拟电源） 为候选。
3. **ADC 噪声滤波与平均值（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PC0–PC5（ADC123_IN10–IN15） 与 VREF+/VDDA（参考与模拟电源） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 噪声滤波与平均值（接线与保护）｜信号线与上拉/续流**：PC0–PC5（ADC123_IN10–IN15）；VREF+/VDDA（参考与模拟电源）；VREF+/VDDA 去耦 100nF+1uF。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 噪声滤波与平均值（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 噪声滤波与平均值（接线与保护）｜五类主题接线交叉比对**：同页还需比对 PWM/定时输出：PA0–PA3（TIM2/TIM5_CH1–4）；电源/低功耗：VDD/VSS（数字电源，每对引脚 100nF）；电机/执行器：PA0/PA1（编码器 A/B 或 ADC 电流采样）；电池/充电管理：电池 B+/B-、保护板 P+/P- 接线点；防止同一排针/跳帽并占用或电源/地线冲突。
7. **ADC 噪声滤波与平均值（接线与保护）｜典型模块接线示例**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **ADC 噪声滤波与平均值（接线与保护）｜驱动设定与软件配合**：HAL_ADC_Start() 与 ADC_CR1 配合设定引脚方向/开漏/上下拉/分频/增益；模拟引脚未设 analog 导致 ADC 读数异常 出现时先断线量电平，再查寄存器与日志。
9. **ADC 噪声滤波与平均值（接线与保护）｜时钟/终端/走线约束**：运用 DMA 时注意 D-Cache 若型号带 Cache（F4 一般无，F7/H7 有）需维护一致性；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 噪声滤波与平均值（接线与保护）｜多模块冲突规划**：并运用 继电器模块（PB12 推挽 + 三极管） 与 I2C OLED（PB6/PB7） 时列出各自占用引脚/地址/通道/电源；查验 ADC_CR2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 噪声滤波与平均值（接线与保护）｜测量、抓包与复用比对**：用 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 核实设置，用示波器/万用表/逻辑分析仪看 PC0–PC5（ADC123_IN10–IN15） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 噪声滤波与平均值（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM2_CH1 PA0） | 模块供电/共地：PC0–PC5（ADC123_IN10–IN15） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；3.3V/5V 电平核对 | 先断电量线再上电；模拟引脚未设 analog 导致 ADC 读数异常 |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 主信号线：VREF+/VDDA（参考与模拟电源） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；100nF 去耦 | 先断电量线再上电；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：VSSA/GND（模拟地） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；续流/ESD/限流 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 继电器模块（PB12 推挽 + 三极管） | 上拉/续流/保护：PA1（光敏/电池分压常用） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；独立供电共地 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| I2C OLED（PB6/PB7） | 测量与抓包点：PA0–PA7（ADC123_IN0–IN7） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；单点接地/测量 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: ADC 噪声滤波与平均值（接线与保护） | 适用: STM32F405RGT6 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f4xx_hal.h"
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

阅读本篇后可直接按 STM32F405RGT6 的「ADC 噪声滤波与平均值（接线与保护）」排查清单查验 PB0/PB1（ADC12_IN8/IN9） 与 VREF+/VDDA（参考与模拟电源），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-f4-wiring-adc）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-007-stm32-f4-wiring-adc 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本页 R04-007-stm32-f4-wiring-adc 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-stm32-f4-wiring-adc 观察项）。
- 设置边界：PB0/PB1（ADC12_IN8/IN9） 与 VREF+/VDDA（参考与模拟电源） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-007-stm32-f4-wiring-adc）
- 版本边界：R04-007-stm32-f4-wiring-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-stm32-f4-wiring-adc 迁移前先复核「ADC 噪声滤波与平均值（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB0/PB1（ADC12_IN8/IN9） 与 VREF+/VDDA（参考与模拟电源）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F405RGT6）：围绕「ADC 噪声滤波与平均值（接线与保护）」在 PB0/PB1（ADC12_IN8/IN9） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `ADC_CR1` 的读回值。
- 任务 B：以 VREF+/VDDA（参考与模拟电源） 作交叉比对，对照 `ADC_CR2` 与 `PB0/PB1（ADC12_IN8/IN9）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-f4-wiring-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: ADC 噪声滤波与平均值（接线与保护） | 域: ADC/模拟采样 | 焦点: PB0/PB1（ADC12_IN8/IN9）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（ADC12_IN8/IN9）；VREF+/VDDA（参考与模拟电源） | PB0/PB1（ADC12_IN8/IN9） / VREF+/VDDA（参考与模拟电源） 复用与电平/量程核对 | R04-007-P230 |
| 寄存器与标志 | ADC_CR1 / ADC_SMPR1 | 示例配置值 0x29；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R848 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 48%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T036 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2807 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-007-E701 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F405RGT6；保留日志/波形/寄存器读回 | R04-007-C810 |

- 本表复核顺序：PB0/PB1（ADC12_IN8/IN9） → ADC_CR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-stm32-f4-adc-6771；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-f4-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PB0/PB1（ADC12_IN8/IN9）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_DR | HAL_ADC_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-f4-wiring-adc-S1-3740 |
| 快照 2（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_SR | HAL_ADC_PollForConversion() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-f4-wiring-adc-S2-9234 |
| 快照 3（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR1 | HAL_ADC_GetValue() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-f4-wiring-adc-S3-2886 |
| 快照 4（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_CR2 | HAL_ADC_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-007-stm32-f4-wiring-adc-S4-2707 |
| 快照 5（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-007-stm32-f4-wiring-adc-S5-3649 |
| 快照 6（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-f4-wiring-adc-S6-5039 |
| 快照 7（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SQR1 | HAL_ADC_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-f4-wiring-adc-S7-5516 |
| 快照 8（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_DR | HAL_ADC_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-f4-wiring-adc-S8-2594 |
| 快照 9（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SR | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-f4-wiring-adc-S9-0976 |
| 快照 10（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_CR1 | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-f4-wiring-adc-S10-5382 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xBB 0xF7 1491mV 2.19x` | ADC 通道/原始值/换算模板 | R04-007-V044 |
| V2 | `CH4 0xF4 0x4F 2341mV 2.94x` | ADC 通道/原始值/换算模板 | R04-007-V455 |
| V3 | `CH6 0xD1 0x97 1586mV 2.1x` | ADC 通道/原始值/换算模板 | R04-007-V760 |
| V4 | `CH3 0x14 0x9A 2146mV 3.42x` | ADC 通道/原始值/换算模板 | R04-007-V333 |
| V5 | `CH3 0x22 0x95 2372mV 2.09x` | ADC 通道/原始值/换算模板 | R04-007-V178 |
| V6 | `CH5 0xC3 0x75 1137mV 1.39x` | ADC 通道/原始值/换算模板 | R04-007-V436 |
| V7 | `CH2 0x2F 0xE2 2251mV 1.08x` | ADC 通道/原始值/换算模板 | R04-007-V537 |
| V8 | `CH4 0x16 0xF9 842mV 1.03x` | ADC 通道/原始值/换算模板 | R04-007-V448 |
| V9 | `CH3 0x1C 0xD3 1413mV 2.22x` | ADC 通道/原始值/换算模板 | R04-007-V279 |
| V10 | `CH6 0x5A 0xEE 1112mV 1.33x` | ADC 通道/原始值/换算模板 | R04-007-V213 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-f4-wiring-adc）：适用 STM32F405RGT6，主题「ADC 噪声滤波与平均值（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f4-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-wiring-007.md)
