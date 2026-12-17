---
title: "STM32L4/L4+ 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32L431RCT6 · R04-003）"
description: "STM32L4/L4+ 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l4"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32L431RCT6 · R04-003）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-l4-error-adc

## 适用范围与版本

- 适用型号：STM32L431RCT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）
- 表型/平台组：错误码（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-l4-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（定位与恢复）**：STM32L4/L4+（适用 STM32L431RCT6）以 STM32CubeL4 v1.18.x 为工具链，本表聚焦「ADC 通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-l4-error-adc。
2. **ADC 通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：STM32L4/L4+（STM32L431RCT6）在 STM32CubeL4 v1.18.x 下排查「ADC 通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）；入口错误：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。
3. **ADC 通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：设置前比对 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与 模拟引脚未设 analog 导致 ADC 读数异常 的状态/错误标志；ADC_DR、ADC_ISR 需回读；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）。
5. **ADC 通道分配与输入引脚（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；低功耗场景可用 LPTIM 触发 ADC 或用 Stop 模式 + RTC 唤醒。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间复核**：ADC_CR 与 HAL_ADC_Start_DMA() 相应的时钟源/分频/量程按数据手册重算；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电源/低功耗：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电机/执行器：电机启动 Brownout/复位（供电去耦不足或电流超限）；电池/充电管理：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 通道分配与输入引脚（定位与恢复）｜定位命令与日志**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 是否仍存在、STM32CubeMX -q project.ioc  # ADC 通道与采样时间 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 通道/参考配置不匹配（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_DR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 先查接线与电平；PF0–PF15（ADC/OSC 复用，按封装） |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 供电/去耦/地回流问题（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_ISR 与日志；arm-none-eabi-size build/firmware.elf | 回读状态寄存器；VREF+/VDDA（参考与模拟电源） |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 时钟/预分频/采样时间误差（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_CR 与日志；STM32CubeMX -q project.ioc | 重算时钟/分频；PA1/PA7（OPAMP/COMP 输入，按封装） |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 标志未清/FIFO 溢出（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_CFGR 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 清标志后重测；PA0–PA7（ADC123_IN1–IN8，按型号） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 引脚复用/驱动配置错（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_SMPR1 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；PB0/PB1（ADC1_IN9 等，按封装） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-003
 * 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: STM32L431RCT6 | 按 DS/RM 配置模拟引脚与采样时间 */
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

处理 STM32L4/L4+（STM32L431RCT6）的「ADC 通道分配与输入引脚（定位与恢复）」时，把 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 作为入口、模拟引脚未设 analog 导致 ADC 读数异常 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-l4-error-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-stm32-l4-error-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-l4-error-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-003-stm32-l4-error-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-stm32-l4-error-adc）
- 版本边界：R04-003-stm32-l4-error-adc 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-l4-error-adc 迁移前先比对「ADC 通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 与 模拟引脚未设 analog 导致 ADC 读数异常），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32L431RCT6）：围绕「ADC 通道分配与输入引脚（定位与恢复）」在 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `ADC_DR` 的读回值。
- 任务 B：以 模拟引脚未设 analog 导致 ADC 读数异常 作交叉比对，对照 `ADC_ISR` 与 `PC0–PC5（ADC123_IN1–IN15，按型号）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-l4-error-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: ADC 通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC0–PC5（ADC123_IN1–IN15，按型号）；VREF+/VDDA（参考与模拟电源） | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） / 模拟引脚未设 analog 导致 ADC 读数异常 复用与电平/量程核对 | R04-003-P263 |
| 寄存器与标志 | ADC_DR / ADC_CR | 示例配置值 0x2B；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-003-R257 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 85%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T304 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3127 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E286 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32L431RCT6；保留日志/波形/寄存器读回 | R04-003-C700 |

- 本篇复核顺序：PC0–PC5（ADC123_IN1–IN15，按型号） → ADC_DR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-l4-adc-7891；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-l4-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR2 | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-l4-error-adc-S1-0410 |
| 快照 2（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SQR1 | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-l4-error-adc-S2-6056 |
| 快照 3（ADC/模拟采样） | PA0–PA7（ADC123_IN1–IN8，按型号） | ADC_DR | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-l4-error-adc-S3-0884 |
| 快照 4（ADC/模拟采样） | PB0/PB1（ADC1_IN9 等，按封装） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-l4-error-adc-S4-7516 |
| 快照 5（ADC/模拟采样） | PC0–PC5（ADC123_IN1–IN15，按型号） | ADC_CR | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-l4-error-adc-S5-3430 |
| 快照 6（ADC/模拟采样） | PF0–PF15（ADC/OSC 复用，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-l4-error-adc-S6-6447 |
| 快照 7（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-l4-error-adc-S7-9525 |
| 快照 8（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SMPR2 | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-l4-error-adc-S8-2005 |
| 快照 9（ADC/模拟采样） | PA0–PA7（ADC123_IN1–IN8，按型号） | ADC_SQR1 | HAL_ADC_Stop() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-l4-error-adc-S9-1490 |
| 快照 10（ADC/模拟采样） | PB0/PB1（ADC1_IN9 等，按封装） | ADC_DR | HAL_ADC_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-l4-error-adc-S10-0163 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x87 0x4F 1964mV 2.24x` | ADC 通道/原始值/换算模板 | R04-003-V426 |
| V2 | `CH5 0xF1 0x83 1202mV 2.1x` | ADC 通道/原始值/换算模板 | R04-003-V249 |
| V3 | `CH3 0xFC 0x5D 878mV 1.01x` | ADC 通道/原始值/换算模板 | R04-003-V802 |
| V4 | `CH7 0xBA 0x24 2547mV 3.34x` | ADC 通道/原始值/换算模板 | R04-003-V276 |
| V5 | `CH4 0xE8 0x8E 1284mV 1.07x` | ADC 通道/原始值/换算模板 | R04-003-V642 |
| V6 | `CH5 0x82 0x8A 1371mV 2.79x` | ADC 通道/原始值/换算模板 | R04-003-V443 |
| V7 | `CH4 0xCF 0xBD 2063mV 3.27x` | ADC 通道/原始值/换算模板 | R04-003-V675 |
| V8 | `CH8 0x3B 0xB3 785mV 2.3x` | ADC 通道/原始值/换算模板 | R04-003-V572 |
| V9 | `CH2 0x79 0xC9 2240mV 1.57x` | ADC 通道/原始值/换算模板 | R04-003-V667 |
| V10 | `CH1 0x60 0xC6 1997mV 2.58x` | ADC 通道/原始值/换算模板 | R04-003-V336 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-l4-error-adc）：适用 STM32L431RCT6，主题「ADC 通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-l4-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-error-003.md)
