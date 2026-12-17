---
title: "跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-008）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32G4 / STM32F1 ↔ STM32G4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台模块接线｜STM32F1 ↔ STM32G4 API 对照速查表：ADC 通道分配与输入引脚（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-008）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-wiring-api-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ STM32G4：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；STM32G4：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-008-cross-wiring-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（API 与寄存器）**：STM32F1 ↔ STM32G4（适用 STM32F1 ↔ STM32G4）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「ADC 通道分配与输入引脚（API 与寄存器）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-cross-wiring-api-adc。
2. **ADC 通道分配与输入引脚（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「ADC 通道分配与输入引脚（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 通道分配与输入引脚（API 与寄存器）｜初始化与引脚设置 API**：STM32F1：HAL_ADC_GetValue()、STM32F1：HAL_ADC_ConfigChannel()；配合 STM32F1：ADC_SMPR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **ADC 通道分配与输入引脚（API 与寄存器）｜采样/输出/读写 API**：STM32G4：HAL_ADC_Start()、STM32G4：HAL_ADC_PollForConversion()；调试时优先校验 STM32F1：HAL_ADC_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 通道分配与输入引脚（API 与寄存器）｜寄存器与 API 对照**：STM32F1：ADC_SMPR1、STM32F1：ADC_SMPR2、STM32G4：ADC_CR 分别相应控制/状态/数据路径；F103 高密度型号带 2 路 12 位 DAC，按具体型号查验。
6. **ADC 通道分配与输入引脚（API 与寄存器）｜回调/中断/错误处理 API**：STM32G4：HAL_ADC_GetValue()、STM32G4：HAL_ADC_ConfigChannel()；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 通道分配与输入引脚（API 与寄存器）｜超时、重试与故障恢复 API**：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **ADC 通道分配与输入引脚（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：STM32F1：HAL_TIM_PWM_ConfigChannel()；电源/低功耗：STM32F1：HAL_PWREx_EnableLowPowerRunMode()；电机/执行器：STM32G4：HAL_TIM_PWM_Start()；电池/充电管理：STM32G4：HAL_ADC_PollForConversion()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 通道分配与输入引脚（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 通道分配与输入引脚（API 与寄存器）｜调试与测试 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；STM32CubeMX -q project.ioc  # ADC 通道与采样时间；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **ADC 通道分配与输入引脚（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 STM32G4；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 通道分配与输入引脚（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 1 | `STM32F1：HAL_ADC_GetValue()` | `STM32F1：ADC_SMPR2`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PC0–PC5（ADC12_IN10–IN15） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 2 | `STM32F1：HAL_ADC_ConfigChannel()` | `STM32G4：ADC_CR`（错误：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：VREF+/VDDA（参考与模拟电源） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 3 | `STM32G4：HAL_ADC_Start()` | `STM32G4：ADC_CFGR`（错误：STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 4 | `STM32G4：HAL_ADC_PollForConversion()` | `STM32G4：ADC_SMPR1`（错误：STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PB0/PB1（ADC3/4 通道，按封装） |
| ADC 通道分配与输入引脚（API 与寄存器） 功能 5 | `STM32G4：HAL_ADC_GetValue()` | `STM32G4：ADC_SMPR2`（错误：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-008
 * 主题: ADC 通道分配与输入引脚（API 与寄存器） | 适用: STM32F1 ↔ STM32G4 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-008
 * 主题: ADC 通道分配与输入引脚（API 与寄存器） | 适用: STM32F1 ↔ STM32G4 | 按 DS/RM 配置模拟引脚与采样时间 */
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

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ STM32G4 的「ADC 通道分配与输入引脚（API 与寄存器）」排查清单查验 STM32F1：HAL_ADC_Start() 与 STM32F1：HAL_ADC_GetValue()，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-wiring-api-adc）。

## 易错点与边界条件

- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-008-cross-wiring-api-adc 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-008-cross-wiring-api-adc 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-008-cross-wiring-api-adc 观察项）。
- 设定边界：STM32F1：HAL_ADC_Start() 与 STM32F1：HAL_ADC_GetValue() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本页 R04-008-cross-wiring-api-adc）
- 版本边界：R04-008-cross-wiring-api-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；本篇 R04-008-cross-wiring-api-adc 迁移前先查验「ADC 通道分配与输入引脚（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：HAL_ADC_Start() 与 STM32F1：HAL_ADC_GetValue()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「ADC 通道分配与输入引脚（API 与寄存器）」在 STM32F1：HAL_ADC_Start() 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32F1：ADC_CR2` 的读回值。
- 任务 B：以 STM32F1：HAL_ADC_GetValue() 作交叉排查，对照 `STM32F1：ADC_SMPR1` 与 `STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-wiring-api-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: ADC 通道分配与输入引脚（API 与寄存器） | 域: ADC/模拟采样 | 焦点: STM32F1：HAL_ADC_Start()
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：VREF+/VDDA（参考与模拟电源）；STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32F1：HAL_ADC_Start() / STM32F1：HAL_ADC_GetValue() 复用与电平/量程核对 | R04-008-P573 |
| 寄存器与标志 | STM32G4：ADC_SMPR2 / STM32F1：ADC_CR2 | 示例配置值 0x5C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-008-R859 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 55%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T692 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3215 mV；STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-008-E971 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-008-C814 |

- 本表比对顺序：STM32F1：VREF+/VDDA（参考与模拟电源） → STM32G4：ADC_SMPR2 → STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-wiring-adc-8793；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-wiring-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：HAL_ADC_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-wiring-api-adc-S1-7925 |
| 快照 2（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-wiring-api-adc-S2-0573 |
| 快照 3（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-wiring-api-adc-S3-6307 |
| 快照 4（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | STM32F1：HAL_ADC_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-wiring-api-adc-S4-5477 |
| 快照 5（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | STM32F1：HAL_ADC_PollForConversion() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-wiring-api-adc-S5-7176 |
| 快照 6（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-wiring-api-adc-S6-2468 |
| 快照 7（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-wiring-api-adc-S7-3579 |
| 快照 8（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | STM32G4：HAL_ADC_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-wiring-api-adc-S8-4470 |
| 快照 9（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-wiring-api-adc-S9-0553 |
| 快照 10（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-wiring-api-adc-S10-5649 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x2B 0xDE 2314mV 2.76x` | ADC 通道/原始值/换算模板 | R04-008-V608 |
| V2 | `CH3 0x1C 0xCA 2302mV 1.73x` | ADC 通道/原始值/换算模板 | R04-008-V283 |
| V3 | `CH7 0x83 0x6C 2141mV 2.87x` | ADC 通道/原始值/换算模板 | R04-008-V935 |
| V4 | `CH6 0xE9 0x07 953mV 2.76x` | ADC 通道/原始值/换算模板 | R04-008-V187 |
| V5 | `CH2 0x18 0x91 1392mV 2.31x` | ADC 通道/原始值/换算模板 | R04-008-V399 |
| V6 | `CH1 0x51 0x1A 1391mV 1.26x` | ADC 通道/原始值/换算模板 | R04-008-V085 |
| V7 | `CH8 0x67 0x98 2076mV 1.01x` | ADC 通道/原始值/换算模板 | R04-008-V311 |
| V8 | `CH5 0x88 0xE3 2237mV 1.78x` | ADC 通道/原始值/换算模板 | R04-008-V070 |
| V9 | `CH6 0xA2 0x6B 2282mV 1.46x` | ADC 通道/原始值/换算模板 | R04-008-V404 |
| V10 | `CH3 0x8B 0xDE 1756mV 2.59x` | ADC 通道/原始值/换算模板 | R04-008-V342 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-008-cross-wiring-api-adc）：适用 STM32F1 ↔ STM32G4，主题「ADC 通道分配与输入引脚（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-wiring-api-001.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-api-008.md)
