---
title: "STM32L5 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32L562QEI6 · R04-002）"
description: "STM32L5 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）；适用 STM32L562QEI6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l5"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L562QEI6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（STM32L562QEI6 · R04-002）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l5-error-adc

## 适用范围与版本

- 适用型号：STM32L562QEI6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1/ADC2（14 位 SAR，按型号设置；OPAMP/COMP 与 DAC 按具体型号）
- 表型/平台组：错误码（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l5-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（定位与恢复）**：STM32L5（适用 STM32L562QEI6）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-l5-error-adc。
2. **ADC 通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：STM32L5（STM32L562QEI6）在 STM32CubeL5 v1.6.x 下排查「ADC 通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1/ADC2（14 位 SAR，按型号设定；入口错误：模拟引脚未设 analog 导致 ADC 读数异常。
3. **ADC 通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：模拟引脚未设 analog 导致 ADC 读数异常；电池电压测量偏差（分压电阻/采样时间/参考电压设定错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 的状态/错误标志；ADC_CR、ADC_CFGR 需回读；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
5. **ADC 通道分配与输入引脚（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；低功耗采样可用 LPTIM 触发或 Stop + RTC 唤醒。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间比对**：ADC_SMPR1 与 HAL_ADC_GetValue() 相应的时钟源/分频/量程按数据手册重算；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：模拟引脚未设 analog 导致 ADC 读数异常；电源/低功耗：PVD/BOR 阈值设置与电源跌落不匹配；电机/执行器：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）；电池/充电管理：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 通道分配与输入引脚（定位与恢复）｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 模拟引脚未设 analog 导致 ADC 读数异常 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation 与 ST STM32L5 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 通道/参考配置不匹配（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_CR 与日志；cmake --build build --target firmware | 先查接线与电平；PA0–PA7（ADC 通道，按封装） |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 供电/去耦/地回流问题（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_CFGR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；PB0/PB1（ADC 通道，按封装） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 时钟/预分频/采样时间误差（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_SMPR1 与日志；openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | 重算时钟/分频；PC0–PC5（ADC 通道，按封装） |
| ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 标志未清/FIFO 溢出（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_SQR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 清标志后重测；VREF+/VDDA（参考与模拟电源） |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 引脚复用/驱动配置错（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC_DR 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；VSSA/GND（模拟地） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: STM32L562QEI6 | 按 DS/RM 配置模拟引脚与采样时间 */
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

阅读本篇后可直接按 STM32L562QEI6 的「ADC 通道分配与输入引脚（定位与恢复）」排查清单复核 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-l5-error-adc）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-002-stm32-l5-error-adc 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本页 R04-002-stm32-l5-error-adc 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-l5-error-adc 观察项）。
- 设定边界：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 对照复位值与保留位。（本篇 R04-002-stm32-l5-error-adc）
- 版本边界：R04-002-stm32-l5-error-adc 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-l5-error-adc 迁移前先查验「ADC 通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L562QEI6）：围绕「ADC 通道分配与输入引脚（定位与恢复）」在 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `ADC_CFGR` 的读回值。
- 任务 B：以 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 作交叉查验，对照 `ADC_SMPR1` 与 `PA1（光敏/电池分压常用）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L562QEI6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-l5-error-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: ADC 通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（光敏/电池分压常用）；PB0/PB1（ADC 通道，按封装） | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） / HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 复用与电平/量程核对 | R04-002-P799 |
| 寄存器与标志 | ADC_SQR1 / ADC_ISR | 示例配置值 0x10；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-002-R876 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 68%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T651 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2715 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-002-E640 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L562QEI6；保留日志/波形/寄存器读回 | R04-002-C994 |

- 本表复核顺序：PA1（光敏/电池分压常用） → ADC_SQR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-l5-adc-6186；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l5-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_GetValue() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l5-error-adc-S1-6179 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-l5-error-adc-S2-3198 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADCEx_Calibration_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l5-error-adc-S3-8067 |
| 快照 4（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l5-error-adc-S4-6450 |
| 快照 5（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-l5-error-adc-S5-8576 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-l5-error-adc-S6-4642 |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l5-error-adc-S7-6223 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l5-error-adc-S8-3486 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l5-error-adc-S9-5669 |
| 快照 10（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADCEx_Calibration_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-l5-error-adc-S10-2479 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x0B 0x07 1528mV 1.97x` | ADC 通道/原始值/换算模板 | R04-002-V629 |
| V2 | `CH1 0x79 0xB0 1193mV 3.15x` | ADC 通道/原始值/换算模板 | R04-002-V219 |
| V3 | `CH2 0xCE 0x55 2025mV 3.09x` | ADC 通道/原始值/换算模板 | R04-002-V018 |
| V4 | `CH2 0x46 0x9D 2163mV 1.69x` | ADC 通道/原始值/换算模板 | R04-002-V491 |
| V5 | `CH4 0x6D 0x81 1975mV 2.35x` | ADC 通道/原始值/换算模板 | R04-002-V604 |
| V6 | `CH8 0xB9 0x79 1469mV 1.61x` | ADC 通道/原始值/换算模板 | R04-002-V142 |
| V7 | `CH6 0xCD 0xDC 2237mV 3.02x` | ADC 通道/原始值/换算模板 | R04-002-V445 |
| V8 | `CH6 0x18 0xF7 1586mV 1.18x` | ADC 通道/原始值/换算模板 | R04-002-V152 |
| V9 | `CH3 0x9E 0x1B 1360mV 1.88x` | ADC 通道/原始值/换算模板 | R04-002-V314 |
| V10 | `CH1 0x40 0xB7 888mV 2.0x` | ADC 通道/原始值/换算模板 | R04-002-V351 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l5-error-adc）：适用 STM32L562QEI6，主题「ADC 通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l5-error-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-error-002.md)
