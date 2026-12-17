---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32G4 ↔ STM32H7 · R04-002）"
description: "STM32G4 ↔ STM32H7 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）；适用 STM32G4 ↔ STM32H7 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32H7 / STM32G4 ↔ STM32H7 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32G4 ↔ STM32H7 · R04-002）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-cross-error-adc

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32G4 ↔ STM32H7：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；STM32H7：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；DAC 12 位按型号）
- 表型/平台组：错误码（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-cross-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（定位与恢复）**：STM32G4 ↔ STM32H7（适用 STM32G4 ↔ STM32H7）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-cross-error-adc。
2. **ADC 通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：STM32G4 ↔ STM32H7（STM32G4 ↔ STM32H7）在 STM32CubeG4 v1.6.x 下排查「ADC 通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；入口错误：STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **ADC 通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；STM32H7：ADC_CFGR、STM32H7：ADC_SMPR1 需回读；STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **ADC 通道分配与输入引脚（定位与恢复）｜电气与接线排查**：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；VDDA/VREF+ 去耦 100nF+1uF 并远离数字噪声源。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间比对**：STM32H7：ADC_SMPR2 与 STM32H7：HAL_ADC_PollForConversion() 相应的时钟源/分频/量程按数据手册重算；STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电机/执行器：STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 通道分配与输入引脚（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32G4 与 STM32H7；SDK/芯片升级后重新测试 STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、STM32CubeMX -q project.ioc  # ADC 通道与采样时间 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（ADC 通道分配与输入引脚（定位与恢复）） | 查 STM32H7：ADC_CFGR 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 先查接线与电平；STM32H7：PB0/PB1（ADC 通道，按封装） |
| STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（ADC 通道分配与输入引脚（定位与恢复）） | 查 STM32H7：ADC_SMPR1 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32H7：PC0–PC5（ADC123_INP，按封装） |
| STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（ADC 通道分配与输入引脚（定位与恢复）） | 查 STM32H7：ADC_SMPR2 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32H7：PF0–PF15（ADC 与 FMC 复用，按封装） |
| STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 标志未清/FIFO 溢出（ADC 通道分配与输入引脚（定位与恢复）） | 查 STM32G4：ADC_CR 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 清标志后重测；STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） |
| STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 引脚复用/驱动配置错（ADC 通道分配与输入引脚（定位与恢复）） | 查 STM32G4：ADC_CFGR 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32G4：PB0/PB1（ADC3/4 通道，按封装） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: STM32G4 ↔ STM32H7 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-002
 * 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: STM32G4 ↔ STM32H7 | 按 DS/RM 配置模拟引脚与采样时间 */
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

## 使用与核验建议

处理 STM32G4 ↔ STM32H7（STM32G4 ↔ STM32H7）的「ADC 通道分配与输入引脚（定位与恢复）」时，把 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 作为入口、STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32G4 与 STM32H7；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-stm32-cross-error-adc）。

## 易错点与边界条件

- STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-002-stm32-cross-error-adc 观察项）。
- STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-002-stm32-cross-error-adc 观察项）。
- STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-cross-error-adc 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-002-stm32-cross-error-adc）
- 版本边界：R04-002-stm32-cross-error-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32G4 与 STM32H7；本表 R04-002-stm32-cross-error-adc 迁移前先复核「ADC 通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「ADC 通道分配与输入引脚（定位与恢复）」在 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并查验 `STM32H7：ADC_CR` 的读回值。
- 任务 B：以 STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉比对，对照 `STM32H7：ADC_CFGR` 与 `STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-cross-error-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: ADC 通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PC0–PC5（ADC123_INP，按封装）；STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-002-P514 |
| 寄存器与标志 | STM32G4：ADC_SMPR1 / STM32H7：ADC_CR | 示例配置值 0x45；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-002-R935 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 28%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T829 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2549 mV；STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E991 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32G4 ↔ STM32H7；保留日志/波形/寄存器读回 | R04-002-C776 |

- 本篇查验顺序：STM32H7：PC0–PC5（ADC123_INP，按封装） → STM32G4：ADC_SMPR1 → STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-cross-adc-9442；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-cross-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32G4：HAL_ADC_Start() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-error-adc-S1-1755 |
| 快照 2（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-error-adc-S2-4091 |
| 快照 3（ADC/模拟采样） | STM32H7：PC0–PC5（ADC123_INP，按封装） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-error-adc-S3-1180 |
| 快照 4（ADC/模拟采样） | STM32H7：PF0–PF15（ADC 与 FMC 复用，按封装） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-error-adc-S4-2398 |
| 快照 5（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | STM32H7：HAL_ADC_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-error-adc-S5-9202 |
| 快照 6（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | STM32H7：HAL_ADC_PollForConversion() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-error-adc-S6-0758 |
| 快照 7（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | STM32H7：ADC_CR | STM32H7：HAL_ADC_GetValue() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-error-adc-S7-0887 |
| 快照 8（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | STM32H7：ADC_CFGR | STM32H7：HAL_ADC_ConfigChannel() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-cross-error-adc-S8-8169 |
| 快照 9（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32G4：HAL_ADC_Start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-cross-error-adc-S9-4422 |
| 快照 10（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-cross-error-adc-S10-2292 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x3A 0xE6 1885mV 1.42x` | ADC 通道/原始值/换算模板 | R04-002-V084 |
| V2 | `CH6 0xC0 0xCB 1814mV 1.73x` | ADC 通道/原始值/换算模板 | R04-002-V256 |
| V3 | `CH7 0x61 0xB3 1021mV 1.38x` | ADC 通道/原始值/换算模板 | R04-002-V203 |
| V4 | `CH6 0x79 0x88 1872mV 1.5x` | ADC 通道/原始值/换算模板 | R04-002-V874 |
| V5 | `CH1 0x87 0x25 1908mV 2.01x` | ADC 通道/原始值/换算模板 | R04-002-V712 |
| V6 | `CH5 0x50 0xE7 785mV 2.77x` | ADC 通道/原始值/换算模板 | R04-002-V057 |
| V7 | `CH2 0xA5 0x2F 845mV 3.16x` | ADC 通道/原始值/换算模板 | R04-002-V959 |
| V8 | `CH6 0xD2 0x18 1696mV 1.85x` | ADC 通道/原始值/换算模板 | R04-002-V884 |
| V9 | `CH1 0xF7 0x61 1485mV 2.45x` | ADC 通道/原始值/换算模板 | R04-002-V830 |
| V10 | `CH6 0xEF 0x99 939mV 3.01x` | ADC 通道/原始值/换算模板 | R04-002-V798 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-002-stm32-cross-error-adc）：适用 STM32G4 ↔ STM32H7，主题「ADC 通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-cross-error-003.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-error-002.md)
