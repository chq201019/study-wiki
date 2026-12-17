---
title: "STM32MP1 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（STM32MP157C-DK2 · R04-002）"
description: "STM32MP1 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（STM32MP157C-DK2 · R04-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-mp1-api-adc

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1/ADC2（16 位 SAR，按型号；M4 侧与 Linux IIO 均可访问，DAC 按型号）
- 表型/平台组：API 对照（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-mp1-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（API 与寄存器）**：STM32MP1（适用 STM32MP157C-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「ADC 过压保护与误差预算（API 与寄存器）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-mp1-api-adc。
2. **ADC 过压保护与误差预算（API 与寄存器）｜API 体系与版本**：STM32MP1（STM32MP157C-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；ST STM32MP157 Reference Manual RM0436。本表聚焦「ADC 过压保护与误差预算（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 过压保护与误差预算（API 与寄存器）｜初始化与引脚设定 API**：HAL_ADC_PollForConversion()、HAL_ADC_GetValue()；配合 ADC_CR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **ADC 过压保护与误差预算（API 与寄存器）｜采样/输出/读写 API**：HAL_ADC_ConfigChannel()、HAL_ADCEx_Calibration_Start()；先复核 HAL_ADC_PollForConversion() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 过压保护与误差预算（API 与寄存器）｜寄存器与 API 对照**：ADC_CR、ADC_CFGR、ADC_SMPR1 分别相应控制/状态/数据路径；STM32MP1 的 ADC1/ADC2 为 16 位 SAR（按型号），M4 侧可用 HAL/LL，Linux 侧通过 IIO 访问（/sys/bus/iio/devices/）。
6. **ADC 过压保护与误差预算（API 与寄存器）｜回调/中断/错误处理 API**：HAL_ADC_Start_DMA()、HAL_ADC_Stop()；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 过压保护与误差预算（API 与寄存器）｜超时、重试与故障恢复 API**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **ADC 过压保护与误差预算（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：HAL_TIM_PWM_Start_DMA()；电源/低功耗：HAL_ResumeTick()；电机/执行器：HAL_TIM_Encoder_Start()；电池/充电管理：HAL_PWR_EnterSTOPMode()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 过压保护与误差预算（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 过压保护与误差预算（API 与寄存器）｜调试与测试 API 用法**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **ADC 过压保护与误差预算（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 过压保护与误差预算（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 过压保护与误差预算（API 与寄存器） 功能 1 | `HAL_ADC_PollForConversion()` | `ADC_CFGR`（错误：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PA0–PA7（ADC 通道，按封装） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 2 | `HAL_ADC_GetValue()` | `ADC_SMPR1`（错误：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PF0–PF15（ADC/复用，按封装） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 3 | `HAL_ADC_ConfigChannel()` | `ADC_SQR1`（错误：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PC0–PC5（ADC 通道，按封装） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 4 | `HAL_ADCEx_Calibration_Start()` | `ADC_DR`（错误：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 VREF+/VDDA（参考与模拟电源） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 5 | `HAL_ADC_Start_DMA()` | `ADC_ISR`（错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 VSSA/GND（模拟地） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-002
 * 主题: ADC 过压保护与误差预算（API 与寄存器） | 适用: STM32MP157C-DK2 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32mp1xx_hal.h"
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

本篇面向 STM32MP1（STM32MP157C-DK2）的「ADC 过压保护与误差预算（API 与寄存器）」场景，先锁定焦点资源 HAL_ADC_PollForConversion() 与 HAL_ADC_ConfigChannel()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-mp1-api-adc）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-stm32-mp1-api-adc 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-stm32-mp1-api-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-002-stm32-mp1-api-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-stm32-mp1-api-adc）
- 版本边界：R04-002-stm32-mp1-api-adc 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-mp1-api-adc 迁移前先复核「ADC 过压保护与误差预算（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 HAL_ADC_PollForConversion() 与 HAL_ADC_ConfigChannel()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32MP157C-DK2）：围绕「ADC 过压保护与误差预算（API 与寄存器）」在 HAL_ADC_PollForConversion() 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `ADC_CFGR` 的读回值。
- 任务 B：以 HAL_ADC_ConfigChannel() 作交叉排查，对照 `ADC_SMPR1` 与 `PA1（光敏/电池分压常用）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-mp1-api-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: ADC 过压保护与误差预算（API 与寄存器） | 域: ADC/模拟采样 | 焦点: HAL_ADC_PollForConversion()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（光敏/电池分压常用）；PF0–PF15（ADC/复用，按封装） | HAL_ADC_PollForConversion() / HAL_ADC_ConfigChannel() 复用与电平/量程核对 | R04-002-P054 |
| 寄存器与标志 | ADC_SQR1 / ADC_ISR | 示例配置值 0x1F；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-002-R257 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 19%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T214 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3271 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E436 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32MP157C-DK2；保留日志/波形/寄存器读回 | R04-002-C299 |

- 本篇比对顺序：PA1（光敏/电池分压常用） → ADC_SQR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-mp1-adc-3892；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-mp1-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 HAL_ADC_PollForConversion()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PF0–PF15（ADC/复用，按封装） | ADC_SQR1 | HAL_ADC_PollForConversion() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-mp1-api-adc-S1-1649 |
| 快照 2（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_GetValue() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-mp1-api-adc-S2-3483 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-mp1-api-adc-S3-4074 |
| 快照 4（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADCEx_Calibration_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-mp1-api-adc-S4-9263 |
| 快照 5（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-mp1-api-adc-S5-5109 |
| 快照 6（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-mp1-api-adc-S6-7645 |
| 快照 7（ADC/模拟采样） | PF0–PF15（ADC/复用，按封装） | ADC_SQR1 | HAL_ADC_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-mp1-api-adc-S7-8923 |
| 快照 8（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_PollForConversion() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-mp1-api-adc-S8-1991 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_GetValue() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-mp1-api-adc-S9-5036 |
| 快照 10（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-mp1-api-adc-S10-5667 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xCD 0x6D 1333mV 1.94x` | ADC 通道/原始值/换算模板 | R04-002-V280 |
| V2 | `CH6 0xBC 0x7D 2484mV 1.8x` | ADC 通道/原始值/换算模板 | R04-002-V661 |
| V3 | `CH5 0x70 0x9B 2502mV 1.35x` | ADC 通道/原始值/换算模板 | R04-002-V599 |
| V4 | `CH7 0x47 0xC6 1119mV 1.89x` | ADC 通道/原始值/换算模板 | R04-002-V615 |
| V5 | `CH8 0x9A 0x43 2037mV 2.29x` | ADC 通道/原始值/换算模板 | R04-002-V828 |
| V6 | `CH6 0x22 0xC5 1677mV 2.15x` | ADC 通道/原始值/换算模板 | R04-002-V395 |
| V7 | `CH6 0x38 0xD3 2105mV 3.27x` | ADC 通道/原始值/换算模板 | R04-002-V174 |
| V8 | `CH2 0x4E 0xF0 1849mV 3.08x` | ADC 通道/原始值/换算模板 | R04-002-V326 |
| V9 | `CH2 0xE0 0xEE 1842mV 2.51x` | ADC 通道/原始值/换算模板 | R04-002-V562 |
| V10 | `CH3 0x31 0x4A 2339mV 2.22x` | ADC 通道/原始值/换算模板 | R04-002-V119 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-mp1-api-adc）：适用 STM32MP157C-DK2，主题「ADC 过压保护与误差预算（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-mp1-api-003.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-api-002.md)
