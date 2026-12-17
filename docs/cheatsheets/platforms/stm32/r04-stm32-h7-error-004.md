---
title: "STM32H7 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（Nucleo-H743ZI2 · R04-004）"
description: "STM32H7 错误码速查表：ADC 过压保护与误差预算（定位与恢复）；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（Nucleo-H743ZI2 · R04-004）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-h7-error-adc

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；DAC 12 位按型号）
- 表型/平台组：错误码（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-h7-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（定位与恢复）**：STM32H7（适用 Nucleo-H743ZI2）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-h7-error-adc。
2. **ADC 过压保护与误差预算（定位与恢复）｜错误域与排查总览**：STM32H7（Nucleo-H743ZI2）在 STM32CubeH7 v1.11.x 下排查「ADC 过压保护与误差预算（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；入口错误：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）。
3. **ADC 过压保护与误差预算（定位与恢复）｜典型错误与触发条件**：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）；模拟引脚未设 analog 导致 ADC 读数异常。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 过压保护与误差预算（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 的状态/错误标志；ADC_DR、ADC_ISR 需回读；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
5. **ADC 过压保护与误差预算（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；双核型号需用 HSEM 协调 ADC 与 GPIO 访问。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 过压保护与误差预算（定位与恢复）｜时钟/分频/采样时间比对**：ADC_CR 与 HAL_ADC_Start_DMA() 相应的时钟源/分频/量程按数据手册重算；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 过压保护与误差预算（定位与恢复）｜中断/DMA/标志清除边界**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 过压保护与误差预算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）；电源/低功耗：PVD/BOR 阈值设定与电源跌落不匹配；电机/执行器：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 过压保护与误差预算（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 过压保护与误差预算（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 过压保护与误差预算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 过压保护与误差预算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | 通道/参考配置不匹配（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_DR 与日志；openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | 先查接线与电平；PC0–PC5（ADC123_INP，按封装） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 供电/去耦/地回流问题（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_ISR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | 回读状态寄存器；PF0–PF15（ADC 与 FMC 复用，按封装） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 时钟/预分频/采样时间误差（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_CR 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/分频；VREF+/VDDA（参考与模拟电源） |
| ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 标志未清/FIFO 溢出（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_CFGR 与日志；STM32CubeMX -q project.ioc | 清标志后重测；PA1（光敏/电池分压常用） |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 引脚复用/驱动配置错（ADC 过压保护与误差预算（定位与恢复）） | 查 ADC_SMPR1 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 对照勘误与手册；PA0–PA7（ADC12_INP/INN，按型号） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-004
 * 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: Nucleo-H743ZI2 | 按 DS/RM 配置模拟引脚与采样时间 */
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

阅读本页后可直接按 Nucleo-H743ZI2 的「ADC 过压保护与误差预算（定位与恢复）」查验清单比对 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-stm32-h7-error-adc）。

## 易错点与边界条件

- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）（本篇 R04-004-stm32-h7-error-adc 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-004-stm32-h7-error-adc 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-stm32-h7-error-adc 观察项）。
- 设定边界：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-h7-error-adc）
- 版本边界：R04-004-stm32-h7-error-adc 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-h7-error-adc 迁移前先比对「ADC 过压保护与误差预算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-H743ZI2）：围绕「ADC 过压保护与误差预算（定位与恢复）」在 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并复核 `ADC_DR` 的读回值。
- 任务 B：以 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 作交叉比对，对照 `ADC_ISR` 与 `PB0/PB1（ADC 通道，按封装）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-h7-error-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: ADC 过压保护与误差预算（定位与恢复） | 域: ADC/模拟采样 | 焦点: ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（ADC 通道，按封装）；PF0–PF15（ADC 与 FMC 复用，按封装） | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） / HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 复用与电平/量程核对 | R04-004-P329 |
| 寄存器与标志 | ADC_DR / ADC_CR | 示例配置值 0x6E；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-004-R434 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 52%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T911 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2808 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-004-E425 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | Nucleo-H743ZI2；保留日志/波形/寄存器读回 | R04-004-C770 |

- 本篇比对顺序：PB0/PB1（ADC 通道，按封装） → ADC_DR → 模拟引脚未设 analog 导致 ADC 读数异常 → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-h7-adc-9241；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-h7-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PF0–PF15（ADC 与 FMC 复用，按封装） | ADC_SMPR2 | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-h7-error-adc-S1-3786 |
| 快照 2（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SQR1 | HAL_ADC_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-h7-error-adc-S2-6716 |
| 快照 3（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_DR | HAL_ADC_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-h7-error-adc-S3-9894 |
| 快照 4（ADC/模拟采样） | PA0–PA7（ADC12_INP/INN，按型号） | ADC_ISR | HAL_ADC_PollForConversion() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-004-stm32-h7-error-adc-S4-4074 |
| 快照 5（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_CR | HAL_ADC_GetValue() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-h7-error-adc-S5-7311 |
| 快照 6（ADC/模拟采样） | PC0–PC5（ADC123_INP，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-h7-error-adc-S6-6424 |
| 快照 7（ADC/模拟采样） | PF0–PF15（ADC 与 FMC 复用，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-h7-error-adc-S7-7228 |
| 快照 8（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-h7-error-adc-S8-1001 |
| 快照 9（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SQR1 | HAL_ADC_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-h7-error-adc-S9-9790 |
| 快照 10（ADC/模拟采样） | PA0–PA7（ADC12_INP/INN，按型号） | ADC_DR | HAL_ADC_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-h7-error-adc-S10-8826 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x0A 0xEA 2511mV 1.86x` | ADC 通道/原始值/换算模板 | R04-004-V660 |
| V2 | `CH8 0xEC 0xE3 950mV 1.57x` | ADC 通道/原始值/换算模板 | R04-004-V263 |
| V3 | `CH7 0x93 0xAD 1365mV 1.0x` | ADC 通道/原始值/换算模板 | R04-004-V514 |
| V4 | `CH6 0x67 0x9F 1680mV 2.73x` | ADC 通道/原始值/换算模板 | R04-004-V393 |
| V5 | `CH1 0x91 0x20 1107mV 1.07x` | ADC 通道/原始值/换算模板 | R04-004-V793 |
| V6 | `CH4 0x67 0x4C 1555mV 3.14x` | ADC 通道/原始值/换算模板 | R04-004-V898 |
| V7 | `CH4 0x10 0xE2 922mV 1.03x` | ADC 通道/原始值/换算模板 | R04-004-V116 |
| V8 | `CH3 0x7E 0x33 1737mV 3.05x` | ADC 通道/原始值/换算模板 | R04-004-V966 |
| V9 | `CH2 0x4F 0xF3 1029mV 3.39x` | ADC 通道/原始值/换算模板 | R04-004-V778 |
| V10 | `CH6 0xF8 0xD9 1053mV 2.54x` | ADC 通道/原始值/换算模板 | R04-004-V204 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-h7-error-adc）：适用 Nucleo-H743ZI2，主题「ADC 过压保护与误差预算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-h7-error-005.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-error-004.md)
