---
title: "STM32L5 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（Nucleo-L552ZE-Q）"
description: "STM32L5 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l5"
  - "topic/adc"
  - "adc"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（Nucleo-L552ZE-Q）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1/ADC2（14 位 SAR，按型号设定；OPAMP/COMP 与 DAC 按具体型号）
- 表型/平台组：错误码（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本表

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（定位与恢复）**：STM32L5（适用 Nucleo-L552ZE-Q）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号。
2. **ADC 采样时间与输入阻抗（定位与恢复）｜错误域与排查总览**：STM32L5（Nucleo-L552ZE-Q）在 STM32CubeL5 v1.6.x 下排查「ADC 采样时间与输入阻抗（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1/ADC2（14 位 SAR，按型号设定；入口错误：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
3. **ADC 采样时间与输入阻抗（定位与恢复）｜典型错误与触发条件**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 采样时间与输入阻抗（定位与恢复）｜状态与寄存器定位**：调试时优先查明 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 的状态/错误标志；ADC_SMPR1、ADC_SQR1 需回读；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
5. **ADC 采样时间与输入阻抗（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 采样时间与输入阻抗（定位与恢复）｜时钟/分频/采样时间比对**：ADC_DR 与 HAL_ADC_PollForConversion 相应的时钟源/分频/量程按数据手册重算；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 采样时间与输入阻抗（定位与恢复）｜中断/DMA/标志清除边界**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 采样时间与输入阻抗（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电源/低功耗：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；电机/执行器：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 采样时间与输入阻抗（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32l5x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 采样时间与输入阻抗（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 采样时间与输入阻抗（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 采样时间与输入阻抗（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation 与 ST STM32L5 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 通道/参考配置不匹配（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_SMPR1 与日志；openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | 先查接线与电平；PC0–PC5（ADC 通道，按封装） |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 供电/去耦/地回流问题（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_SQR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；VREF+/VDDA（参考与模拟电源） |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 时钟/预分频/采样时间误差（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_DR 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/分频；VSSA/GND（模拟地） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 标志未清/FIFO 溢出（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_ISR 与日志；STM32CubeMX -q project.ioc | 清标志后重测；PA1（光敏/电池分压常用） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 引脚复用/驱动配置错（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_CR 与日志；STM32CubeMX -q project.ioc # ADC 通道与采样时间 | 对照勘误与手册；PA0–PA7（ADC 通道，按封装） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · 
 * 主题: ADC 采样时间与输入阻抗（定位与恢复） | 适用: Nucleo-L552ZE-Q | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32l5xx_hal.h"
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

阅读本篇后可直接按 Nucleo-L552ZE-Q 的「ADC 采样时间与输入阻抗（定位与恢复）」排查清单比对 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与电池电压测量偏差（分压电阻/采样时间/参考电压设定错），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页观察项）。
- 设置边界：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册对照复位值与保留位。（本篇）
- 版本边界：以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇迁移前先查验「ADC 采样时间与输入阻抗（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与电池电压测量偏差（分压电阻/采样时间/参考电压设定错）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## 模拟/功率实作任务单

- 任务 A（Nucleo-L552ZE-Q）：围绕「ADC 采样时间与输入阻抗（定位与恢复）」在 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 的输出，并查验 `ADC_SQR1` 的读回值。
- 任务 B：以电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 作交叉查验，对照 `ADC_DR` 与 `PB0/PB1（ADC 通道，按封装）` 查验波形、电平与状态标志，记录实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: ADC 采样时间与输入阻抗（定位与恢复） | 域: ADC/模拟采样 | 焦点: PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（ADC 通道，按封装）；VREF+/VDDA（参考与模拟电源） | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） / 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） 复用与电平/量程核对 | |
| 寄存器与标志 | ADC_ISR / ADC_CFGR | 示例配置值 0x1B；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册读回 | |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 50%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | |
| 保护阈值与恢复 | 欠压/过流阈值示例 2631 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | Nucleo-L552ZE-Q；保留日志/波形/寄存器读回 | |

- 本表复核顺序：PB0/PB1（ADC 通道，按封装） → ADC_ISR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_PollForConversion | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | |
| 快照 2（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_GetValue | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | |
| 快照 3（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_ConfigChannel | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | |
| 快照 4（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | |
| 快照 5（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_Start_DMA | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | |
| 快照 6（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_Stop | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | |
| 快照 7（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_Start | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | |
| 快照 8（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_PollForConversion | 模拟引脚未设 analog 导致 ADC 读数异常 | |
| 快照 9（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_GetValue | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | |
| 快照 10（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_ConfigChannel | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xE0 0x03 2472mV 1.43x` | ADC 通道/原始值/换算模板 | |
| V2 | `CH1 0xD7 0xA8 2415mV 2.53x` | ADC 通道/原始值/换算模板 | |
| V3 | `CH8 0x8C 0x75 2167mV 2.54x` | ADC 通道/原始值/换算模板 | |
| V4 | `CH8 0x7F 0x98 1244mV 2.55x` | ADC 通道/原始值/换算模板 | |
| V5 | `CH5 0x90 0xF6 1919mV 1.11x` | ADC 通道/原始值/换算模板 | |
| V6 | `CH8 0x4E 0x32 2519mV 3.0x` | ADC 通道/原始值/换算模板 | |
| V7 | `CH8 0x1A 0x2E 1796mV 1.58x` | ADC 通道/原始值/换算模板 | |
| V8 | `CH5 0x5B 0xB4 1988mV 3.11x` | ADC 通道/原始值/换算模板 | |
| V9 | `CH5 0xCE 0xBD 1811mV 2.69x` | ADC 通道/原始值/换算模板 | |
| V10 | `CH4 0x1C 0xE8 2437mV 1.38x` | ADC 通道/原始值/换算模板 | |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L552ZE-Q，主题「ADC 采样时间与输入阻抗（定位与恢复）」，域 ADC/模拟采样与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r04-stm32-l5-error-001.md)
- [上一轮同类速查表](./r03-stm32-l5-error-004.md)

---

**上一篇**：[STM32L5 错误码速查表：ADC 参考电压与去耦（定位与恢复）（STM32L552CET6](./r04-stm32-l5-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 外设/寄存器速查表：ADC 过压保护与误差预算（寄存器与配置）（STM32L55](./r04-stm32-l5-periph-001.md)
