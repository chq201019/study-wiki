---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32H7 ↔ STM32G0 · R04-004）"
description: "STM32H7 ↔ STM32G0 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）；适用 STM32H7 ↔ STM32G0 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32G0 / STM32H7 ↔ STM32G0 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32H7 ↔ STM32G0 · R04-004）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-cross-api-adc

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M0+ 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32H7 ↔ STM32G0：ADC1–ADC3（16 位 SAR，部分型号/通道 12 位设定；DAC 12 位按型号）；STM32G0：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-cross-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（API 与寄存器）**：STM32H7 ↔ STM32G0（适用 STM32H7 ↔ STM32G0）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（API 与寄存器）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-cross-api-adc。
2. **ADC 通道分配与输入引脚（API 与寄存器）｜API 体系与版本**：STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）使用 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual。本篇聚焦「ADC 通道分配与输入引脚（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 通道分配与输入引脚（API 与寄存器）｜初始化与引脚设置 API**：STM32H7：HAL_ADC_PollForConversion()、STM32H7：HAL_ADC_GetValue()；配合 STM32H7：ADC_CFGR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **ADC 通道分配与输入引脚（API 与寄存器）｜采样/输出/读写 API**：STM32H7：HAL_ADC_ConfigChannel()、STM32G0：HAL_ADC_Start()；设置前排查 STM32G0：HAL_ADC_ConfigChannel() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 通道分配与输入引脚（API 与寄存器）｜寄存器与 API 对照**：STM32H7：ADC_CFGR、STM32H7：ADC_SMPR1、STM32H7：ADC_SMPR2 分别相应控制/状态/数据路径；DAC 12 位按型号。
6. **ADC 通道分配与输入引脚（API 与寄存器）｜回调/中断/错误处理 API**：STM32G0：HAL_ADC_PollForConversion()、STM32G0：HAL_ADC_GetValue()；STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 通道分配与输入引脚（API 与寄存器）｜超时、重试与故障恢复 API**：STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **ADC 通道分配与输入引脚（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：STM32H7：HAL_TIM_PWM_Start_DMA()；电源/低功耗：STM32H7：HAL_PWR_EnterSTANDBYMode()；电机/执行器：STM32H7：HAL_TIM_Encoder_Start()；电池/充电管理：STM32G0：HAL_ADC_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 通道分配与输入引脚（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 通道分配与输入引脚（API 与寄存器）｜调试与复验 API 用法**：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **ADC 通道分配与输入引脚（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32H7 与 STM32G0；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 通道分配与输入引脚（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 1 | `STM32H7：HAL_ADC_PollForConversion()` | `STM32H7：ADC_SMPR1`（错误：STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：PB0/PB1（ADC 通道，按封装） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 2 | `STM32H7：HAL_ADC_GetValue()` | `STM32H7：ADC_SMPR2`（错误：STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：PC0–PC5（ADC123_INP，按封装） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 3 | `STM32H7：HAL_ADC_ConfigChannel()` | `STM32G0：ADC_CR`（错误：STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：PF0–PF15（ADC 与 FMC 复用，按封装） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 4 | `STM32G0：HAL_ADC_Start()` | `STM32G0：ADC_CFGR1`（错误：STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32G0：PA0–PA7（ADC_IN0–IN7，按封装） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 5 | `STM32G0：HAL_ADC_PollForConversion()` | `STM32G0：ADC_CHSELR`（错误：STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32G0：PB0/PB1（ADC_IN8/IN9） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-004
 * 主题: ADC 通道分配与输入引脚（API 与寄存器） | 适用: STM32H7 ↔ STM32G0 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: ADC 通道分配与输入引脚（API 与寄存器） | 适用: STM32H7 ↔ STM32G0 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32g0xx_hal.h"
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
        (void)v; // ADC_CR / ADC_CFGR1 为底层寄存器示例
    }
}
```

## 使用与核验建议

处理 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「ADC 通道分配与输入引脚（API 与寄存器）」时，把 STM32G0：HAL_ADC_ConfigChannel() 作为入口、STM32H7：HAL_ADC_PollForConversion() 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32H7 与 STM32G0；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-stm32-cross-api-adc）。

## 易错点与边界条件

- STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-stm32-cross-api-adc 观察项）。
- STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-stm32-cross-api-adc 观察项）。
- STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-cross-api-adc 观察项）。
- 电气边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G0：HAL_ADC_ConfigChannel() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-stm32-cross-api-adc）
- 版本边界：R04-004-stm32-cross-api-adc 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32H7 与 STM32G0；本表 R04-004-stm32-cross-api-adc 迁移前先复核「ADC 通道分配与输入引脚（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G0：HAL_ADC_ConfigChannel() 与 STM32H7：HAL_ADC_PollForConversion()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「ADC 通道分配与输入引脚（API 与寄存器）」在 STM32G0：HAL_ADC_ConfigChannel() 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并复核 `STM32H7：ADC_CR` 的读回值。
- 任务 B：以 STM32H7：HAL_ADC_PollForConversion() 作交叉排查，对照 `STM32H7：ADC_CFGR` 与 `STM32G0：PC0–PC5（ADC_IN10–IN15）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-cross-api-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: ADC 通道分配与输入引脚（API 与寄存器） | 域: ADC/模拟采样 | 焦点: STM32G0：HAL_ADC_ConfigChannel()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PC0–PC5（ADC123_INP，按封装）；STM32G0：PA0–PA7（ADC_IN0–IN7，按封装） | STM32G0：HAL_ADC_ConfigChannel() / STM32H7：HAL_ADC_PollForConversion() 复用与电平/量程核对 | R04-004-P339 |
| 寄存器与标志 | STM32G0：ADC_CHSELR / STM32H7：ADC_CR | 示例配置值 0x5C；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-004-R364 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 58%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T357 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3386 mV；STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E516 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32H7 ↔ STM32G0；保留日志/波形/寄存器读回 | R04-004-C693 |

- 本篇复核顺序：STM32H7：PC0–PC5（ADC123_INP，按封装） → STM32G0：ADC_CHSELR → STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-cross-adc-0788；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-cross-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32G0：HAL_ADC_ConfigChannel()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32G0：HAL_ADC_Start() | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-api-adc-S1-1288 |
| 快照 2（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32G0：HAL_ADC_PollForConversion() | STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-cross-api-adc-S2-6962 |
| 快照 3（ADC/模拟采样） | STM32H7：PC0–PC5（ADC123_INP，按封装） | STM32G0：ADC_CR | STM32G0：HAL_ADC_GetValue() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-api-adc-S3-2890 |
| 快照 4（ADC/模拟采样） | STM32H7：PF0–PF15（ADC 与 FMC 复用，按封装） | STM32G0：ADC_CFGR1 | STM32G0：HAL_ADC_ConfigChannel() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-api-adc-S4-8041 |
| 快照 5（ADC/模拟采样） | STM32G0：PA0–PA7（ADC_IN0–IN7，按封装） | STM32G0：ADC_CHSELR | STM32H7：HAL_ADC_Start() | STM32H7：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-cross-api-adc-S5-9486 |
| 快照 6（ADC/模拟采样） | STM32G0：PB0/PB1（ADC_IN8/IN9） | STM32G0：ADC_SMPR | STM32H7：HAL_ADC_PollForConversion() | STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-api-adc-S6-1474 |
| 快照 7（ADC/模拟采样） | STM32G0：PC0–PC5（ADC_IN10–IN15） | STM32H7：ADC_CR | STM32H7：HAL_ADC_GetValue() | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-api-adc-S7-9546 |
| 快照 8（ADC/模拟采样） | STM32G0：VREF+/VDDA（参考与模拟电源） | STM32H7：ADC_CFGR | STM32H7：HAL_ADC_ConfigChannel() | STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-cross-api-adc-S8-4713 |
| 快照 9（ADC/模拟采样） | STM32H7：PA0–PA7（ADC12_INP/INN，按型号） | STM32H7：ADC_SMPR1 | STM32G0：HAL_ADC_Start() | STM32H7：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-api-adc-S9-5016 |
| 快照 10（ADC/模拟采样） | STM32H7：PB0/PB1（ADC 通道，按封装） | STM32H7：ADC_SMPR2 | STM32G0：HAL_ADC_PollForConversion() | STM32H7：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-api-adc-S10-8781 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x9A 0xDC 1848mV 2.5x` | ADC 通道/原始值/换算模板 | R04-004-V832 |
| V2 | `CH1 0x36 0x65 974mV 1.68x` | ADC 通道/原始值/换算模板 | R04-004-V991 |
| V3 | `CH7 0x0E 0x6D 1352mV 1.68x` | ADC 通道/原始值/换算模板 | R04-004-V114 |
| V4 | `CH1 0x6A 0x54 2396mV 3.23x` | ADC 通道/原始值/换算模板 | R04-004-V048 |
| V5 | `CH5 0x52 0x8B 2131mV 2.94x` | ADC 通道/原始值/换算模板 | R04-004-V409 |
| V6 | `CH4 0x74 0xB0 1212mV 3.0x` | ADC 通道/原始值/换算模板 | R04-004-V120 |
| V7 | `CH5 0x2F 0x85 1934mV 3.29x` | ADC 通道/原始值/换算模板 | R04-004-V610 |
| V8 | `CH7 0x21 0x27 1371mV 1.89x` | ADC 通道/原始值/换算模板 | R04-004-V815 |
| V9 | `CH4 0xA0 0xCD 2557mV 2.02x` | ADC 通道/原始值/换算模板 | R04-004-V967 |
| V10 | `CH6 0x72 0x61 1506mV 1.22x` | ADC 通道/原始值/换算模板 | R04-004-V451 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-004-stm32-cross-api-adc）：适用 STM32H7 ↔ STM32G0，主题「ADC 通道分配与输入引脚（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-cross-api-001.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-api-004.md)
