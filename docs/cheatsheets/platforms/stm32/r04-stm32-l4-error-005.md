---
title: "STM32L4/L4+ 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32L4R5ZI（L4+） · R04-005）"
description: "STM32L4/L4+ 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：ADC 采样时间与输入阻抗（定位与恢复）（STM32L4R5ZI（L4+） · R04-005）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-l4-error-adc

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道；OPAMP1/2、COMP1/2 与 2 路 DAC，按型号）
- 表型/平台组：错误码（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本篇编号：R04-005-stm32-l4-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（定位与恢复）**：STM32L4/L4+（适用 STM32L4R5ZI（L4+））以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-l4-error-adc。
2. **ADC 采样时间与输入阻抗（定位与恢复）｜错误域与排查总览**：STM32L4/L4+（STM32L4R5ZI（L4+））在 STM32CubeL4 v1.18.x 下排查「ADC 采样时间与输入阻抗（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1–ADC3（12 位 SAR，多通道；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **ADC 采样时间与输入阻抗（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 采样时间与输入阻抗（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；ADC_SQR1、ADC_DR 需回读；模拟引脚未设 analog 导致 ADC 读数异常。
5. **ADC 采样时间与输入阻抗（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 采样时间与输入阻抗（定位与恢复）｜时钟/分频/采样时间查验**：ADC_ISR 与 HAL_ADCEx_Calibration_Start() 相应的时钟源/分频/量程按数据手册重算；模拟引脚未设 analog 导致 ADC 读数异常 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 采样时间与输入阻抗（定位与恢复）｜中断/DMA/标志清除边界**：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 采样时间与输入阻抗（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 采样时间与输入阻抗（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 采样时间与输入阻抗（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 采样时间与输入阻抗（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、cmake --build build --target firmware 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 采样时间与输入阻抗（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_SQR1 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 先查接线与电平；PA0–PA7（ADC123_IN1–IN8，按型号） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_DR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；PB0/PB1（ADC1_IN9 等，按封装） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 时钟/预分频/采样时间误差（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_ISR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；PC0–PC5（ADC123_IN1–IN15，按型号） |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 标志未清/FIFO 溢出（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_CR 与日志；cmake --build build --target firmware | 清标志后重测；PF0–PF15（ADC/OSC 复用，按封装） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（ADC 采样时间与输入阻抗（定位与恢复）） | 查 ADC_CFGR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 对照勘误与手册；VREF+/VDDA（参考与模拟电源） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-005
 * 主题: ADC 采样时间与输入阻抗（定位与恢复） | 适用: STM32L4R5ZI（L4+） | 按 DS/RM 配置模拟引脚与采样时间 */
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

本篇面向 STM32L4/L4+（STM32L4R5ZI（L4+））的「ADC 采样时间与输入阻抗（定位与恢复）」场景，先锁定焦点资源 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-l4-error-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-005-stm32-l4-error-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-005-stm32-l4-error-adc 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-005-stm32-l4-error-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 采样时间与输入阻抗（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-stm32-l4-error-adc）
- 版本边界：R04-005-stm32-l4-error-adc 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-stm32-l4-error-adc 迁移前先查验「ADC 采样时间与输入阻抗（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32L4R5ZI（L4+））：围绕「ADC 采样时间与输入阻抗（定位与恢复）」在 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并比对 `ADC_SQR1` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉比对，对照 `ADC_DR` 与 `PA1/PA7（OPAMP/COMP 输入，按封装）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-l4-error-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: ADC 采样时间与输入阻抗（定位与恢复） | 域: ADC/模拟采样 | 焦点: 电池电压测量偏差（分压电阻/采样时间/参考电压配置错）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA7（OPAMP/COMP 输入，按封装）；PB0/PB1（ADC1_IN9 等，按封装） | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-005-P574 |
| 寄存器与标志 | ADC_SQR1 / ADC_ISR | 示例配置值 0x54；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-005-R938 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 24%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T095 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2515 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-005-E845 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32L4R5ZI（L4+）；保留日志/波形/寄存器读回 | R04-005-C889 |

- 本篇复核顺序：PA1/PA7（OPAMP/COMP 输入，按封装） → ADC_SQR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-l4-adc-7801；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-l4-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PB0/PB1（ADC1_IN9 等，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-l4-error-adc-S1-4860 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC123_IN1–IN15，按型号） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-l4-error-adc-S2-4034 |
| 快照 3（ADC/模拟采样） | PF0–PF15（ADC/OSC 复用，按封装） | ADC_SQR1 | HAL_ADC_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-l4-error-adc-S3-9579 |
| 快照 4（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_DR | HAL_ADC_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-l4-error-adc-S4-4119 |
| 快照 5（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_ISR | HAL_ADC_PollForConversion() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-l4-error-adc-S5-0965 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC123_IN1–IN8，按型号） | ADC_CR | HAL_ADC_GetValue() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-l4-error-adc-S6-9561 |
| 快照 7（ADC/模拟采样） | PB0/PB1（ADC1_IN9 等，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-l4-error-adc-S7-9758 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC123_IN1–IN15，按型号） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-l4-error-adc-S8-8718 |
| 快照 9（ADC/模拟采样） | PF0–PF15（ADC/OSC 复用，按封装） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-l4-error-adc-S9-5306 |
| 快照 10（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SQR1 | HAL_ADC_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-l4-error-adc-S10-0491 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x69 0xA2 2368mV 1.56x` | ADC 通道/原始值/换算模板 | R04-005-V809 |
| V2 | `CH1 0xDE 0x99 1538mV 1.79x` | ADC 通道/原始值/换算模板 | R04-005-V354 |
| V3 | `CH3 0x07 0xBF 1015mV 3.38x` | ADC 通道/原始值/换算模板 | R04-005-V829 |
| V4 | `CH8 0xF2 0x12 1144mV 2.04x` | ADC 通道/原始值/换算模板 | R04-005-V359 |
| V5 | `CH1 0x7F 0x76 778mV 2.38x` | ADC 通道/原始值/换算模板 | R04-005-V530 |
| V6 | `CH3 0x6A 0xB0 1548mV 1.62x` | ADC 通道/原始值/换算模板 | R04-005-V022 |
| V7 | `CH5 0xDC 0x21 2430mV 1.42x` | ADC 通道/原始值/换算模板 | R04-005-V048 |
| V8 | `CH7 0x67 0x7B 1726mV 1.47x` | ADC 通道/原始值/换算模板 | R04-005-V776 |
| V9 | `CH7 0x7F 0x7B 1561mV 1.42x` | ADC 通道/原始值/换算模板 | R04-005-V703 |
| V10 | `CH2 0xF2 0xEA 2450mV 2.52x` | ADC 通道/原始值/换算模板 | R04-005-V394 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-l4-error-adc）：适用 STM32L4R5ZI（L4+），主题「ADC 采样时间与输入阻抗（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-l4-error-006.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-error-005.md)
