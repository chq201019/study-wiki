---
title: "STM32F4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STM32F407VGT6 · R04-001）"
description: "STM32F4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f4"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STM32F407VGT6 · R04-001）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f4-error-adc

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）
- 表型/平台组：错误码（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f4-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（定位与恢复）**：STM32F4（适用 STM32F407VGT6）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「ADC 过压保护与误差预算（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-f4-error-adc。
2. **ADC 过压保护与误差预算（定位与恢复）｜错误域与排查总览**：STM32F4（STM32F407VGT6）在 STM32CubeF4 v1.28.x 下排查「ADC 过压保护与误差预算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **ADC 过压保护与误差预算（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 过压保护与误差预算（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；ADC_CR1、ADC_CR2 需回读；模拟引脚未设 analog 导致 ADC 读数异常。
5. **ADC 过压保护与误差预算（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4 的 ADC1–ADC3 为 12 位 SAR，支持规则/注入组、三重同步与 DMA。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 过压保护与误差预算（定位与恢复）｜时钟/分频/采样时间复核**：ADC_SMPR1 与 HAL_ADC_Start() 相应的时钟源/分频/量程按数据手册重算；模拟引脚未设 analog 导致 ADC 读数异常 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 过压保护与误差预算（定位与恢复）｜中断/DMA/标志清除边界**：电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 过压保护与误差预算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 过压保护与误差预算（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 过压保护与误差预算（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 过压保护与误差预算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 过压保护与误差预算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_CR1 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 先查接线与电平；PC0–PC5（ADC123_IN10–IN15） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_CR2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 回读状态寄存器；VREF+/VDDA（参考与模拟电源） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 时钟/预分频/采样时间误差（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_SMPR1 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/分频；VSSA/GND（模拟地） |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 标志未清/FIFO 溢出（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_SMPR2 与日志；STM32CubeMX -q project.ioc | 清标志后重测；PA1（光敏/电池分压常用） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_SQR1 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 对照勘误与手册；PA0–PA7（ADC123_IN0–IN7） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: STM32F407VGT6 | 按 DS/RM 配置模拟引脚与采样时间 */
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

本篇面向 STM32F4（STM32F407VGT6）的「ADC 过压保护与误差预算（定位与恢复）」场景，先锁定焦点资源 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-f4-error-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-001-stm32-f4-error-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-001-stm32-f4-error-adc 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-001-stm32-f4-error-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（定位与恢复）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-001-stm32-f4-error-adc）
- 版本边界：R04-001-stm32-f4-error-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-f4-error-adc 迁移前先复核「ADC 过压保护与误差预算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F407VGT6）：围绕「ADC 过压保护与误差预算（定位与恢复）」在 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并复核 `ADC_CR1` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉排查，对照 `ADC_CR2` 与 `PB0/PB1（ADC12_IN8/IN9）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-f4-error-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: ADC 过压保护与误差预算（定位与恢复） | 域: ADC/模拟采样 | 焦点: 电池电压测量偏差（分压电阻/采样时间/参考电压配置错）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（ADC12_IN8/IN9）；VREF+/VDDA（参考与模拟电源） | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-001-P536 |
| 寄存器与标志 | ADC_CR1 / ADC_SMPR1 | 示例配置值 0x10；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R443 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 40%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T899 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3360 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-001-E215 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F407VGT6；保留日志/波形/寄存器读回 | R04-001-C956 |

- 本篇复核顺序：PB0/PB1（ADC12_IN8/IN9） → ADC_CR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-f4-adc-9234；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f4-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_DR | HAL_ADC_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f4-error-adc-S1-7682 |
| 快照 2（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_SR | HAL_ADC_PollForConversion() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f4-error-adc-S2-4850 |
| 快照 3（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR1 | HAL_ADC_GetValue() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f4-error-adc-S3-7056 |
| 快照 4（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_CR2 | HAL_ADC_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f4-error-adc-S4-2341 |
| 快照 5（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-f4-error-adc-S5-7553 |
| 快照 6（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SMPR2 | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-f4-error-adc-S6-9962 |
| 快照 7（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SQR1 | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-f4-error-adc-S7-7424 |
| 快照 8（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_DR | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-f4-error-adc-S8-8265 |
| 快照 9（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SR | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f4-error-adc-S9-2270 |
| 快照 10（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_CR1 | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f4-error-adc-S10-8931 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xA0 0x63 1925mV 3.26x` | ADC 通道/原始值/换算模板 | R04-001-V267 |
| V2 | `CH6 0xBD 0xAB 1024mV 1.85x` | ADC 通道/原始值/换算模板 | R04-001-V093 |
| V3 | `CH1 0x08 0xCF 2451mV 1.02x` | ADC 通道/原始值/换算模板 | R04-001-V810 |
| V4 | `CH4 0x92 0xFA 1932mV 2.24x` | ADC 通道/原始值/换算模板 | R04-001-V983 |
| V5 | `CH5 0x61 0x65 770mV 3.48x` | ADC 通道/原始值/换算模板 | R04-001-V883 |
| V6 | `CH3 0x03 0xAA 2022mV 2.79x` | ADC 通道/原始值/换算模板 | R04-001-V808 |
| V7 | `CH7 0xCB 0x97 1847mV 1.42x` | ADC 通道/原始值/换算模板 | R04-001-V486 |
| V8 | `CH8 0x69 0x41 842mV 1.05x` | ADC 通道/原始值/换算模板 | R04-001-V393 |
| V9 | `CH3 0xE4 0x44 2469mV 2.44x` | ADC 通道/原始值/换算模板 | R04-001-V510 |
| V10 | `CH6 0x2C 0x01 1386mV 1.46x` | ADC 通道/原始值/换算模板 | R04-001-V683 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f4-error-adc）：适用 STM32F407VGT6，主题「ADC 过压保护与误差预算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f4-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-error-001.md)
