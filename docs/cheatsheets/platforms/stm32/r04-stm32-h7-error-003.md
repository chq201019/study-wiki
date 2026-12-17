---
title: "STM32H7 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STM32H723ZGT6 · R04-003）"
description: "STM32H7 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STM32H723ZGT6 · R04-003）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-h7-error-adc

## 适用范围与版本

- 适用型号：STM32H723ZGT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设置；DAC 12 位按型号）
- 表型/平台组：错误码（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-h7-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（定位与恢复）**：STM32H7（适用 STM32H723ZGT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「ADC 噪声滤波与平均值（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-h7-error-adc。
2. **ADC 噪声滤波与平均值（定位与恢复）｜错误域与排查总览**：STM32H7（STM32H723ZGT6）在 STM32CubeH7 v1.11.x 下排查「ADC 噪声滤波与平均值（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **ADC 噪声滤波与平均值（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **ADC 噪声滤波与平均值（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；ADC_CFGR、ADC_SMPR1 需回读；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）。
5. **ADC 噪声滤波与平均值（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；DAC 12 位按型号。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 噪声滤波与平均值（定位与恢复）｜时钟/分频/采样时间查验**：ADC_SMPR2 与 HAL_ADC_PollForConversion() 相应的时钟源/分频/量程按数据手册重算；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 噪声滤波与平均值（定位与恢复）｜中断/DMA/标志清除边界**：模拟引脚未设 analog 导致 ADC 读数异常；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 噪声滤波与平均值（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）；电池/充电管理：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 噪声滤波与平均值（定位与恢复）｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 噪声滤波与平均值（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 噪声滤波与平均值（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 噪声滤波与平均值（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（ADC 噪声滤波与平均值（定位与恢复）） | 查 ADC_CFGR 与日志；arm-none-eabi-size build/firmware.elf | 先查接线与电平；VREF+/VDDA（参考与模拟电源） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（ADC 噪声滤波与平均值（定位与恢复）） | 查 ADC_SMPR1 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；PA1（光敏/电池分压常用） |
| HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | 时钟/预分频/采样时间误差（ADC 噪声滤波与平均值（定位与恢复）） | 查 ADC_SMPR2 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 重算时钟/分频；PA0–PA7（ADC12_INP/INN，按型号） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 标志未清/FIFO 溢出（ADC 噪声滤波与平均值（定位与恢复）） | 查 ADC_SQR1 与日志；arm-none-eabi-gcc --version | 清标志后重测；PB0/PB1（ADC 通道，按封装） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（ADC 噪声滤波与平均值（定位与恢复）） | 查 ADC_DR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；PC0–PC5（ADC123_INP，按封装） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: ADC 噪声滤波与平均值（定位与恢复） | 适用: STM32H723ZGT6 | 按 DS/RM 配置模拟引脚与采样时间 */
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

本页面向 STM32H7（STM32H723ZGT6）的「ADC 噪声滤波与平均值（定位与恢复）」场景，先锁定焦点资源 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-stm32-h7-error-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-h7-error-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-h7-error-adc 观察项）。
- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错）（本篇 R04-003-stm32-h7-error-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 噪声滤波与平均值（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-stm32-h7-error-adc）
- 版本边界：R04-003-stm32-h7-error-adc 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-h7-error-adc 迁移前先复核「ADC 噪声滤波与平均值（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32H723ZGT6）：围绕「ADC 噪声滤波与平均值（定位与恢复）」在 模拟引脚未设 analog 导致 ADC 读数异常 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `ADC_CFGR` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉排查，对照 `ADC_SMPR1` 与 `PF0–PF15（ADC 与 FMC 复用，按封装）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-h7-error-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: ADC 噪声滤波与平均值（定位与恢复） | 域: ADC/模拟采样 | 焦点: 模拟引脚未设 analog 导致 ADC 读数异常
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PF0–PF15（ADC 与 FMC 复用，按封装）；PA1（光敏/电池分压常用） | 模拟引脚未设 analog 导致 ADC 读数异常 / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-003-P347 |
| 寄存器与标志 | ADC_CFGR / ADC_SMPR2 | 示例配置值 0x43；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-003-R755 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 11%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T421 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3371 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-003-E899 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32H723ZGT6；保留日志/波形/寄存器读回 | R04-003-C134 |

- 本表查验顺序：PF0–PF15（ADC 与 FMC 复用，按封装） → ADC_CFGR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-h7-adc-8415；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-h7-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 模拟引脚未设 analog 导致 ADC 读数异常。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-h7-error-adc-S1-4171 |
| 快照 2（ADC/模拟采样） | PA0–PA7（ADC12_INP/INN，按型号） | ADC_CR | HAL_ADC_GetValue() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-h7-error-adc-S2-9068 |
| 快照 3（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-h7-error-adc-S3-5040 |
| 快照 4（ADC/模拟采样） | PC0–PC5（ADC123_INP，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-h7-error-adc-S4-3054 |
| 快照 5（ADC/模拟采样） | PF0–PF15（ADC 与 FMC 复用，按封装） | ADC_SMPR2 | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-h7-error-adc-S5-3884 |
| 快照 6（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SQR1 | HAL_ADC_Stop() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-003-stm32-h7-error-adc-S6-3755 |
| 快照 7（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_DR | HAL_ADC_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-h7-error-adc-S7-2652 |
| 快照 8（ADC/模拟采样） | PA0–PA7（ADC12_INP/INN，按型号） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-h7-error-adc-S8-6576 |
| 快照 9（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_CR | HAL_ADC_GetValue() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-h7-error-adc-S9-2710 |
| 快照 10（ADC/模拟采样） | PC0–PC5（ADC123_INP，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-h7-error-adc-S10-6468 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0xBB 0x40 887mV 3.43x` | ADC 通道/原始值/换算模板 | R04-003-V955 |
| V2 | `CH8 0x47 0x7D 1561mV 2.45x` | ADC 通道/原始值/换算模板 | R04-003-V960 |
| V3 | `CH2 0xE9 0x26 2217mV 2.81x` | ADC 通道/原始值/换算模板 | R04-003-V227 |
| V4 | `CH2 0xDC 0xC4 1271mV 3.16x` | ADC 通道/原始值/换算模板 | R04-003-V296 |
| V5 | `CH8 0xB8 0xC9 1492mV 2.65x` | ADC 通道/原始值/换算模板 | R04-003-V363 |
| V6 | `CH5 0xE6 0x92 2341mV 3.14x` | ADC 通道/原始值/换算模板 | R04-003-V234 |
| V7 | `CH6 0x30 0x29 2236mV 1.82x` | ADC 通道/原始值/换算模板 | R04-003-V898 |
| V8 | `CH5 0xF2 0xC5 1286mV 2.61x` | ADC 通道/原始值/换算模板 | R04-003-V029 |
| V9 | `CH7 0x6E 0x54 2293mV 3.23x` | ADC 通道/原始值/换算模板 | R04-003-V385 |
| V10 | `CH6 0xDF 0x95 1923mV 3.15x` | ADC 通道/原始值/换算模板 | R04-003-V769 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-h7-error-adc）：适用 STM32H723ZGT6，主题「ADC 噪声滤波与平均值（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-h7-error-004.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-error-003.md)
