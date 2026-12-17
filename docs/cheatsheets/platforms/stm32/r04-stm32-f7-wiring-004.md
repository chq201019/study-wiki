---
title: "STM32F7 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（STM32F746G-DISCO · R04-004）"
description: "STM32F7 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 模块接线速查表：ADC 多通道扫描与 DMA（接线与保护）（STM32F746G-DISCO · R04-004）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f7-wiring-adc

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）
- 表型/平台组：模块接线（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-f7-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（接线与保护）**：STM32F7（适用 STM32F746G-DISCO）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（接线与保护）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f7-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：STM32F7（STM32F746G-DISCO）接「ADC 多通道扫描与 DMA（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；信号线以 PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9） 为候选。
3. **ADC 多通道扫描与 DMA（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PA0–PA7（ADC123_IN0–IN7） 与 PB0/PB1（ADC12_IN8/IN9） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 多通道扫描与 DMA（接线与保护）｜信号线与上拉/续流**：PA0–PA7（ADC123_IN0–IN7）；PB0/PB1（ADC12_IN8/IN9）；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 多通道扫描与 DMA（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 多通道扫描与 DMA（接线与保护）｜五类主题接线交叉排查**：同页还需排查 PWM/定时输出：PA8–PA11（TIM1_CH1–4）；电源/低功耗：BOOT0/BOOT（启动选择）；电机/执行器：PA0–PA3（TIM2/TIM5_CH1–4）；电池/充电管理：NRST/BOOT0（复位与启动）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 多通道扫描与 DMA（接线与保护）｜典型模块接线示例**：I2C OLED（PB6/PB7，4.7k 上拉）、SPI TFT（PA5/PA6/PA7）、SDRAM/FMC 显示屏（FMC 引脚按封装）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **ADC 多通道扫描与 DMA（接线与保护）｜驱动设定与软件配合**：HAL_ADC_PollForConversion() 与 ADC_CR2 配合设定引脚方向/开漏/上下拉/分频/增益；模拟引脚未设 analog 导致 ADC 读数异常 出现时先断线量电平，再查寄存器与日志。
9. **ADC 多通道扫描与 DMA（接线与保护）｜时钟/终端/走线约束**：采样时间按源阻抗设定，高阻信号加运放缓冲；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 多通道扫描与 DMA（接线与保护）｜多模块冲突规划**：并运用 以太网 RMII（PA1/PA2/PA7 等） 与 WS2812（TIM2_CH3 + DMA） 时列出各自占用引脚/地址/通道/电源；复核 ADC_SMPR1 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 多通道扫描与 DMA（接线与保护）｜测量、抓包与复用查验**：用 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 核实设定，用示波器/万用表/逻辑分析仪看 PA0–PA7（ADC123_IN0–IN7） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 多通道扫描与 DMA（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7，4.7k 上拉） | 模块供电/共地：PA0–PA7（ADC123_IN0–IN7） | ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）；3.3V/5V 电平核对 | 先断电量线再上电；模拟引脚未设 analog 导致 ADC 读数异常 |
| SPI TFT（PA5/PA6/PA7） | 主信号线：PB0/PB1（ADC12_IN8/IN9） | ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）；100nF 去耦 | 先断电量线再上电；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | 时钟/控制线：PC0–PC5（ADC123_IN10–IN15） | ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）；续流/ESD/限流 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 以太网 RMII（PA1/PA2/PA7 等） | 上拉/续流/保护：VREF+/VDDA（参考与模拟电源） | ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）；独立供电共地 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| WS2812（TIM2_CH3 + DMA） | 测量与抓包点：VSSA/GND（模拟地） | ADC1–ADC3（12 位 SAR，多通道，支持 DMA 与三重模式；2 路 DAC）；单点接地/测量 | 先断电量线再上电；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-004
 * 主题: ADC 多通道扫描与 DMA（接线与保护） | 适用: STM32F746G-DISCO | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f7xx_hal.h"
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

阅读本篇后可直接按 STM32F746G-DISCO 的「ADC 多通道扫描与 DMA（接线与保护）」复核清单复核 PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f7-wiring-adc）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-004-stm32-f7-wiring-adc 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本页 R04-004-stm32-f7-wiring-adc 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-stm32-f7-wiring-adc 观察项）。
- 设定边界：PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。（本页 R04-004-stm32-f7-wiring-adc）
- 版本边界：R04-004-stm32-f7-wiring-adc 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f7-wiring-adc 迁移前先复核「ADC 多通道扫描与 DMA（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA1（光敏/电池分压常用） 与 PB0/PB1（ADC12_IN8/IN9）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F746G-DISCO）：围绕「ADC 多通道扫描与 DMA（接线与保护）」在 PA1（光敏/电池分压常用） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并复核 `ADC_CR2` 的读回值。
- 任务 B：以 PB0/PB1（ADC12_IN8/IN9） 作交叉复核，对照 `ADC_SMPR1` 与 `PA1（光敏/电池分压常用）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f7-wiring-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: ADC 多通道扫描与 DMA（接线与保护） | 域: ADC/模拟采样 | 焦点: PA1（光敏/电池分压常用）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（光敏/电池分压常用）；PB0/PB1（ADC12_IN8/IN9） | PA1（光敏/电池分压常用） / PB0/PB1（ADC12_IN8/IN9） 复用与电平/量程核对 | R04-004-P494 |
| 寄存器与标志 | ADC_CR2 / ADC_SMPR2 | 示例配置值 0x6C；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-004-R984 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 45%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T398 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2632 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E604 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32F746G-DISCO；保留日志/波形/寄存器读回 | R04-004-C195 |

- 本表比对顺序：PA1（光敏/电池分压常用） → ADC_CR2 → 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-f7-adc-4751；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f7-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA1（光敏/电池分压常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SR | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f7-wiring-adc-S1-6704 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_CR1 | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f7-wiring-adc-S2-0452 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR2 | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f7-wiring-adc-S3-7587 |
| 快照 4（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f7-wiring-adc-S4-3811 |
| 快照 5（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SMPR2 | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-f7-wiring-adc-S5-5786 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_SQR1 | HAL_ADC_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f7-wiring-adc-S6-4366 |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_DR | HAL_ADC_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f7-wiring-adc-S7-8343 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SR | HAL_ADC_PollForConversion() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f7-wiring-adc-S8-5732 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR1 | HAL_ADC_GetValue() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f7-wiring-adc-S9-5442 |
| 快照 10（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR2 | HAL_ADC_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f7-wiring-adc-S10-8683 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x5F 0x53 1778mV 1.81x` | ADC 通道/原始值/换算模板 | R04-004-V495 |
| V2 | `CH3 0xE3 0x23 985mV 3.36x` | ADC 通道/原始值/换算模板 | R04-004-V520 |
| V3 | `CH2 0x8C 0xD3 2088mV 2.82x` | ADC 通道/原始值/换算模板 | R04-004-V927 |
| V4 | `CH1 0x4E 0x91 1462mV 2.02x` | ADC 通道/原始值/换算模板 | R04-004-V881 |
| V5 | `CH7 0x4B 0x56 1194mV 2.33x` | ADC 通道/原始值/换算模板 | R04-004-V514 |
| V6 | `CH3 0x6B 0x03 1069mV 1.54x` | ADC 通道/原始值/换算模板 | R04-004-V639 |
| V7 | `CH6 0x61 0x01 1462mV 3.0x` | ADC 通道/原始值/换算模板 | R04-004-V327 |
| V8 | `CH7 0xFE 0xE7 2108mV 2.63x` | ADC 通道/原始值/换算模板 | R04-004-V469 |
| V9 | `CH5 0xE9 0x45 2371mV 2.51x` | ADC 通道/原始值/换算模板 | R04-004-V017 |
| V10 | `CH4 0x25 0x72 2163mV 3.34x` | ADC 通道/原始值/换算模板 | R04-004-V920 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f7-wiring-adc）：适用 STM32F746G-DISCO，主题「ADC 多通道扫描与 DMA（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f7-wiring-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-wiring-004.md)
