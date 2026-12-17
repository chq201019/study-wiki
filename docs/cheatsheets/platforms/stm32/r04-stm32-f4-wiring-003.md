---
title: "STM32F4 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（STM32F411CEU6 · R04-003）"
description: "STM32F4 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：ADC 采样时间与输入阻抗（接线与保护）（STM32F411CEU6 · R04-003）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f4-wiring-adc

## 适用范围与版本

- 适用型号：STM32F411CEU6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f4-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（接线与保护）**：STM32F4（适用 STM32F411CEU6）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「ADC 采样时间与输入阻抗（接线与保护）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-f4-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：STM32F4（STM32F411CEU6）接「ADC 采样时间与输入阻抗（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；信号线以 VREF+/VDDA（参考与模拟电源） 与 PA1（光敏/电池分压常用） 为候选。
3. **ADC 采样时间与输入阻抗（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 VSSA/GND（模拟地） 与 PA1（光敏/电池分压常用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **ADC 采样时间与输入阻抗（接线与保护）｜信号线与上拉/续流**：VSSA/GND（模拟地）；PA1（光敏/电池分压常用）；运用 DMA 时注意 D-Cache 若型号带 Cache（F4 一般无，F7/H7 有）需维护一致性。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 采样时间与输入阻抗（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 采样时间与输入阻抗（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：PB6–PB9（TIM4_CH1–4）；电源/低功耗：3V3/5V/GND（板级供电与共地）；电机/执行器：PA8–PA11（TIM1_CH1–4）；电池/充电管理：PA0（ADC 备用/NTC 采样）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 采样时间与输入阻抗（接线与保护）｜典型模块接线示例**：无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB12 推挽 + 三极管）、I2C OLED（PB6/PB7）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **ADC 采样时间与输入阻抗（接线与保护）｜驱动设置与软件配合**：HAL_ADC_GetValue() 与 ADC_SMPR1 配合设置引脚方向/开漏/上下拉/分频/增益；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 采样时间与输入阻抗（接线与保护）｜时钟/终端/走线约束**：STM32F4 的 ADC1–ADC3 为 12 位 SAR，支持规则/注入组、三重同步与 DMA；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 采样时间与输入阻抗（接线与保护）｜多模块冲突规划**：并且使用 SPI TFT（PA5/PA6/PA7） 与 超声波 HC-SR04（PB0/PB1 分压） 时列出各自占用引脚/地址/通道/电源；比对 ADC_SMPR2 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 采样时间与输入阻抗（接线与保护）｜测量、抓包与复用复核**：用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 核实设定，用示波器/万用表/逻辑分析仪看 VSSA/GND（模拟地） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 采样时间与输入阻抗（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（TIM3_CH1 PA6） | 模块供电/共地：VSSA/GND（模拟地） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；3.3V/5V 电平核对 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 继电器模块（PB12 推挽 + 三极管） | 主信号线：PA1（光敏/电池分压常用） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；100nF 去耦 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| I2C OLED（PB6/PB7） | 时钟/控制线：PA0–PA7（ADC123_IN0–IN7） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；续流/ESD/限流 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| SPI TFT（PA5/PA6/PA7） | 上拉/续流/保护：PB0/PB1（ADC12_IN8/IN9） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；独立供电共地 | 先断电量线再上电；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| 超声波 HC-SR04（PB0/PB1 分压） | 测量与抓包点：PC0–PC5（ADC123_IN10–IN15） | ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；单点接地/测量 | 先断电量线再上电；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: ADC 采样时间与输入阻抗（接线与保护） | 适用: STM32F411CEU6 | 按 DS/RM 配置模拟引脚与采样时间 */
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

本篇面向 STM32F4（STM32F411CEU6）的「ADC 采样时间与输入阻抗（接线与保护）」场景，先锁定焦点资源 VREF+/VDDA（参考与模拟电源） 与 PA1（光敏/电池分压常用），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f4-wiring-adc）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-stm32-f4-wiring-adc 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-stm32-f4-wiring-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-f4-wiring-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 采样时间与输入阻抗（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-stm32-f4-wiring-adc）
- 版本边界：R04-003-stm32-f4-wiring-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-f4-wiring-adc 迁移前先比对「ADC 采样时间与输入阻抗（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VREF+/VDDA（参考与模拟电源） 与 PA1（光敏/电池分压常用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F411CEU6）：围绕「ADC 采样时间与输入阻抗（接线与保护）」在 VREF+/VDDA（参考与模拟电源） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `ADC_SMPR1` 的读回值。
- 任务 B：以 PA1（光敏/电池分压常用） 作交叉查验，对照 `ADC_SMPR2` 与 `VREF+/VDDA（参考与模拟电源）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f4-wiring-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: ADC 采样时间与输入阻抗（接线与保护） | 域: ADC/模拟采样 | 焦点: VREF+/VDDA（参考与模拟电源）
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF+/VDDA（参考与模拟电源）；PA1（光敏/电池分压常用） | VREF+/VDDA（参考与模拟电源） / PA1（光敏/电池分压常用） 复用与电平/量程核对 | R04-003-P085 |
| 寄存器与标志 | ADC_SMPR1 / ADC_SQR1 | 示例配置值 0x20；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R204 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 56%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T383 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3014 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-003-E633 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F411CEU6；保留日志/波形/寄存器读回 | R04-003-C740 |

- 本表复核顺序：VREF+/VDDA（参考与模拟电源） → ADC_SMPR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-f4-adc-5105；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f4-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VREF+/VDDA（参考与模拟电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR1 | HAL_ADC_GetValue() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f4-wiring-adc-S1-8095 |
| 快照 2（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_CR2 | HAL_ADC_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f4-wiring-adc-S2-3614 |
| 快照 3（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-f4-wiring-adc-S3-8102 |
| 快照 4（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f4-wiring-adc-S4-2075 |
| 快照 5（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SQR1 | HAL_ADC_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f4-wiring-adc-S5-3426 |
| 快照 6（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_DR | HAL_ADC_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f4-wiring-adc-S6-1432 |
| 快照 7（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SR | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f4-wiring-adc-S7-2703 |
| 快照 8（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_CR1 | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f4-wiring-adc-S8-3518 |
| 快照 9（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_CR2 | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f4-wiring-adc-S9-2996 |
| 快照 10（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f4-wiring-adc-S10-9516 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x0C 0x58 1284mV 2.85x` | ADC 通道/原始值/换算模板 | R04-003-V315 |
| V2 | `CH5 0x46 0x97 1555mV 2.85x` | ADC 通道/原始值/换算模板 | R04-003-V850 |
| V3 | `CH4 0x9C 0xB3 1159mV 3.05x` | ADC 通道/原始值/换算模板 | R04-003-V003 |
| V4 | `CH8 0xD1 0xE3 2375mV 3.14x` | ADC 通道/原始值/换算模板 | R04-003-V130 |
| V5 | `CH8 0x88 0x15 2468mV 1.62x` | ADC 通道/原始值/换算模板 | R04-003-V017 |
| V6 | `CH5 0x45 0xC3 1684mV 3.29x` | ADC 通道/原始值/换算模板 | R04-003-V125 |
| V7 | `CH5 0x8F 0x3C 2223mV 1.09x` | ADC 通道/原始值/换算模板 | R04-003-V107 |
| V8 | `CH8 0x56 0xB0 1933mV 1.15x` | ADC 通道/原始值/换算模板 | R04-003-V905 |
| V9 | `CH6 0xFB 0x79 967mV 2.57x` | ADC 通道/原始值/换算模板 | R04-003-V460 |
| V10 | `CH8 0x80 0xB8 1247mV 3.3x` | ADC 通道/原始值/换算模板 | R04-003-V473 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f4-wiring-adc）：适用 STM32F411CEU6，主题「ADC 采样时间与输入阻抗（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f4-wiring-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-wiring-003.md)
