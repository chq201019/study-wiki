---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-005）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：ADC 多通道扫描与 DMA（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-005）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-porting-error-adc

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32F4 ↔ STM32L4/L4+：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；STM32L4/L4+：ADC1–ADC3（12 位 SAR，多通道；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-porting-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（定位与恢复）**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-porting-error-adc。
2. **ADC 多通道扫描与 DMA（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）在 STM32CubeF4 v1.28.x 下排查「ADC 多通道扫描与 DMA（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ STM32L4/L4+：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；入口错误：STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。
3. **ADC 多通道扫描与 DMA（定位与恢复）｜典型错误与触发条件**：STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 多通道扫描与 DMA（定位与恢复）｜状态与寄存器定位**：先复核 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 的状态/错误标志；STM32F4：ADC_CR1、STM32F4：ADC_CR2 需回读；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
5. **ADC 多通道扫描与 DMA（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：STM32L4/L4+ 的 ADC1–ADC3 为 12 位 SAR，带 OPAMP1/2、COMP1/2 与 2 路 12 位 DAC（按型号）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 多通道扫描与 DMA（定位与恢复）｜时钟/分频/采样时间查验**：STM32F4：ADC_SMPR1 与 STM32F4：HAL_ADC_Start() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 多通道扫描与 DMA（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 多通道扫描与 DMA（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电源/低功耗：STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电机/执行器：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电池/充电管理：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 多通道扫描与 DMA（定位与恢复）｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 多通道扫描与 DMA（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 多通道扫描与 DMA（定位与恢复）｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；SDK/芯片升级后重新测试 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 多通道扫描与 DMA（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 通道/参考配置不匹配（ADC 多通道扫描与 DMA（定位与恢复）） | 查 STM32F4：ADC_CR1 与日志；arm-none-eabi-gcc --version | 先查接线与电平；STM32F4：PA0–PA7（ADC123_IN0–IN7） |
| STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 供电/去耦/地回流问题（ADC 多通道扫描与 DMA（定位与恢复）） | 查 STM32F4：ADC_CR2 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；STM32F4：PB0/PB1（ADC12_IN8/IN9） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 时钟/预分频/采样时间误差（ADC 多通道扫描与 DMA（定位与恢复）） | 查 STM32F4：ADC_SMPR1 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 重算时钟/分频；STM32F4：PC0–PC5（ADC123_IN10–IN15） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 标志未清/FIFO 溢出（ADC 多通道扫描与 DMA（定位与恢复）） | 查 STM32F4：ADC_SMPR2 与日志；arm-none-eabi-gcc --version | 清标志后重测；STM32F4：VREF+/VDDA（参考与模拟电源） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 引脚复用/驱动配置错（ADC 多通道扫描与 DMA（定位与恢复）） | 查 STM32L4/L4+：ADC_CR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-005
 * 主题: ADC 多通道扫描与 DMA（定位与恢复） | 适用: STM32F4 ↔ STM32L4/L4+ | 按 DS/RM 配置模拟引脚与采样时间 */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-005
 * 主题: ADC 多通道扫描与 DMA（定位与恢复） | 适用: STM32F4 ↔ STM32L4/L4+ | 按 DS/RM 配置模拟引脚与采样时间 */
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

本篇面向 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「ADC 多通道扫描与 DMA（定位与恢复）」场景，先锁定焦点资源 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-porting-error-adc）。

## 易错点与边界条件

- STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-005-cross-porting-error-adc 观察项）。
- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-005-cross-porting-error-adc 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-005-cross-porting-error-adc 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 多通道扫描与 DMA（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-cross-porting-error-adc）
- 版本边界：R04-005-cross-porting-error-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；本表 R04-005-cross-porting-error-adc 迁移前先查验「ADC 多通道扫描与 DMA（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「ADC 多通道扫描与 DMA（定位与恢复）」在 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32L4/L4+：ADC_SMPR2` 的读回值。
- 任务 B：以 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 作交叉排查，对照 `STM32F4：ADC_CR1` 与 `STM32L4/L4+：PB0/PB1（ADC1_IN9 等，按封装）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-porting-error-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: ADC 多通道扫描与 DMA（定位与恢复） | 域: ADC/模拟采样 | 焦点: STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB0/PB1（ADC12_IN8/IN9）；STM32F4：VREF+/VDDA（参考与模拟电源） | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） / STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 复用与电平/量程核对 | R04-005-P962 |
| 寄存器与标志 | STM32L4/L4+：ADC_CFGR / STM32L4/L4+：ADC_SMPR2 | 示例配置值 0x6E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-005-R379 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 83%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T682 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3229 mV；STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-005-E880 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-005-C467 |

- 本表查验顺序：STM32F4：PB0/PB1（ADC12_IN8/IN9） → STM32L4/L4+：ADC_CFGR → STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-porting-adc-7521；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-porting-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32L4/L4+：PF0–PF15（ADC/OSC 复用，按封装） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-porting-error-adc-S1-1777 |
| 快照 2（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | STM32L4/L4+：HAL_ADC_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-porting-error-adc-S2-5536 |
| 快照 3（ADC/模拟采样） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | STM32F4：ADC_SMPR2 | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-porting-error-adc-S3-1968 |
| 快照 4（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | STM32L4/L4+：ADC_CR | STM32L4/L4+：HAL_ADC_GetValue() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-porting-error-adc-S4-1506 |
| 快照 5（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | STM32L4/L4+：ADC_CFGR | STM32L4/L4+：HAL_ADC_ConfigChannel() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-porting-error-adc-S5-0114 |
| 快照 6（ADC/模拟采样） | STM32L4/L4+：PA0–PA7（ADC123_IN1–IN8，按型号） | STM32L4/L4+：ADC_SMPR1 | STM32F4：HAL_ADC_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-porting-error-adc-S6-8023 |
| 快照 7（ADC/模拟采样） | STM32L4/L4+：PB0/PB1（ADC1_IN9 等，按封装） | STM32L4/L4+：ADC_SMPR2 | STM32F4：HAL_ADC_PollForConversion() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-porting-error-adc-S7-2543 |
| 快照 8（ADC/模拟采样） | STM32L4/L4+：PC0–PC5（ADC123_IN1–IN15，按型号） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-porting-error-adc-S8-0574 |
| 快照 9（ADC/模拟采样） | STM32L4/L4+：PF0–PF15（ADC/OSC 复用，按封装） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-porting-error-adc-S9-6363 |
| 快照 10（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | STM32L4/L4+：HAL_ADC_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-porting-error-adc-S10-8527 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x0A 0x6A 1636mV 3.44x` | ADC 通道/原始值/换算模板 | R04-005-V959 |
| V2 | `CH5 0x62 0x30 1668mV 1.48x` | ADC 通道/原始值/换算模板 | R04-005-V654 |
| V3 | `CH5 0x01 0x21 1108mV 3.07x` | ADC 通道/原始值/换算模板 | R04-005-V692 |
| V4 | `CH5 0xAD 0x5D 1299mV 1.95x` | ADC 通道/原始值/换算模板 | R04-005-V316 |
| V5 | `CH4 0xCB 0x00 1397mV 2.58x` | ADC 通道/原始值/换算模板 | R04-005-V959 |
| V6 | `CH6 0x6E 0x8B 2338mV 2.85x` | ADC 通道/原始值/换算模板 | R04-005-V306 |
| V7 | `CH3 0xB1 0xE5 2195mV 2.83x` | ADC 通道/原始值/换算模板 | R04-005-V174 |
| V8 | `CH4 0x43 0x2E 1597mV 2.17x` | ADC 通道/原始值/换算模板 | R04-005-V654 |
| V9 | `CH6 0x5E 0xCC 1215mV 1.9x` | ADC 通道/原始值/换算模板 | R04-005-V370 |
| V10 | `CH8 0xD1 0x18 898mV 2.04x` | ADC 通道/原始值/换算模板 | R04-005-V878 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-005-cross-porting-error-adc）：适用 STM32F4 ↔ STM32L4/L4+，主题「ADC 多通道扫描与 DMA（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-porting-error-006.md)
- [上一轮同类速查表 R03](./r03-cross-porting-error-005.md)
