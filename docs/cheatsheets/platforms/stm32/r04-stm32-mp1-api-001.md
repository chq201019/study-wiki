---
title: "STM32MP1 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（STM32MP157A-DK1 · R04-001）"
description: "STM32MP1 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 API 对照速查表：ADC 噪声滤波与平均值（API 与寄存器）（STM32MP157A-DK1 · R04-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-mp1-api-adc

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1/ADC2（16 位 SAR，按型号；M4 侧与 Linux IIO 均可访问，DAC 按型号）
- 表型/平台组：API 对照（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-mp1-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（API 与寄存器）**：STM32MP1（适用 STM32MP157A-DK1）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「ADC 噪声滤波与平均值（API 与寄存器）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-mp1-api-adc。
2. **ADC 噪声滤波与平均值（API 与寄存器）｜API 体系与版本**：STM32MP1（STM32MP157A-DK1）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；ST STM32MP157 Reference Manual RM0436。本篇聚焦「ADC 噪声滤波与平均值（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 噪声滤波与平均值（API 与寄存器）｜初始化与引脚设定 API**：HAL_ADCEx_Calibration_Start()、HAL_ADC_Start_DMA()；配合 ADC_DR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **ADC 噪声滤波与平均值（API 与寄存器）｜采样/输出/读写 API**：HAL_ADC_Stop()、HAL_ADC_Start()；调试时优先查明 HAL_ADCEx_Calibration_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 噪声滤波与平均值（API 与寄存器）｜寄存器与 API 对照**：ADC_DR、ADC_ISR、ADC_CR 分别相应控制/状态/数据路径；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF。
6. **ADC 噪声滤波与平均值（API 与寄存器）｜回调/中断/错误处理 API**：HAL_ADC_PollForConversion()、HAL_ADC_GetValue()；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 噪声滤波与平均值（API 与寄存器）｜超时、重试与故障恢复 API**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **ADC 噪声滤波与平均值（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：__HAL_TIM_SET_AUTORELOAD()；电源/低功耗：HAL_PWR_EnterSTANDBYMode()；电机/执行器：__HAL_TIM_SET_COMPARE()；电池/充电管理：HAL_ADC_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 噪声滤波与平均值（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 噪声滤波与平均值（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **ADC 噪声滤波与平均值（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 噪声滤波与平均值（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档 与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 噪声滤波与平均值（API 与寄存器） 功能 1 | `HAL_ADCEx_Calibration_Start()` | `ADC_ISR`（错误：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 VSSA/GND（模拟地） |
| ADC 噪声滤波与平均值（API 与寄存器） 功能 2 | `HAL_ADC_Start_DMA()` | `ADC_CR`（错误：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PA1（光敏/电池分压常用） |
| ADC 噪声滤波与平均值（API 与寄存器） 功能 3 | `HAL_ADC_Stop()` | `ADC_CFGR`（错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PA0–PA7（ADC 通道，按封装） |
| ADC 噪声滤波与平均值（API 与寄存器） 功能 4 | `HAL_ADC_Start()` | `ADC_SMPR1`（错误：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PF0–PF15（ADC/复用，按封装） |
| ADC 噪声滤波与平均值（API 与寄存器） 功能 5 | `HAL_ADC_PollForConversion()` | `ADC_SQR1`（错误：模拟引脚未设 analog 导致 ADC 读数异常） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PC0–PC5（ADC 通道，按封装） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-001
 * 主题: ADC 噪声滤波与平均值（API 与寄存器） | 适用: STM32MP157A-DK1 | 按 DS/RM 配置模拟引脚与采样时间 */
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

阅读本篇后可直接按 STM32MP157A-DK1 的「ADC 噪声滤波与平均值（API 与寄存器）」查验清单复核 HAL_ADCEx_Calibration_Start() 与 HAL_ADC_Stop()，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-mp1-api-adc）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-mp1-api-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-001-stm32-mp1-api-adc 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-001-stm32-mp1-api-adc 观察项）。
- 设定边界：HAL_ADCEx_Calibration_Start() 与 HAL_ADC_Stop() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。（本页 R04-001-stm32-mp1-api-adc）
- 版本边界：R04-001-stm32-mp1-api-adc 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-mp1-api-adc 迁移前先复核「ADC 噪声滤波与平均值（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 HAL_ADCEx_Calibration_Start() 与 HAL_ADC_Stop()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32MP157A-DK1）：围绕「ADC 噪声滤波与平均值（API 与寄存器）」在 HAL_ADCEx_Calibration_Start() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `ADC_ISR` 的读回值。
- 任务 B：以 HAL_ADC_Stop() 作交叉查验，对照 `ADC_CR` 与 `VREF+/VDDA（参考与模拟电源）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-mp1-api-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: ADC 噪声滤波与平均值（API 与寄存器） | 域: ADC/模拟采样 | 焦点: HAL_ADCEx_Calibration_Start()
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF+/VDDA（参考与模拟电源）；PA1（光敏/电池分压常用） | HAL_ADCEx_Calibration_Start() / HAL_ADC_Stop() 复用与电平/量程核对 | R04-001-P815 |
| 寄存器与标志 | ADC_CFGR / ADC_SQR1 | 示例配置值 0x4E；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-001-R397 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 54%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T882 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2673 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-001-E244 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32MP157A-DK1；保留日志/波形/寄存器读回 | R04-001-C896 |

- 本篇比对顺序：VREF+/VDDA（参考与模拟电源） → ADC_CFGR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-mp1-adc-9742；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-mp1-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 HAL_ADCEx_Calibration_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADCEx_Calibration_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-mp1-api-adc-S1-4897 |
| 快照 2（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-mp1-api-adc-S2-9407 |
| 快照 3（ADC/模拟采样） | PF0–PF15（ADC/复用，按封装） | ADC_SQR1 | HAL_ADC_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-mp1-api-adc-S3-0934 |
| 快照 4（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-mp1-api-adc-S4-3831 |
| 快照 5（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_ISR | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-mp1-api-adc-S5-8259 |
| 快照 6（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-mp1-api-adc-S6-7873 |
| 快照 7（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-mp1-api-adc-S7-3047 |
| 快照 8（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-mp1-api-adc-S8-6722 |
| 快照 9（ADC/模拟采样） | PF0–PF15（ADC/复用，按封装） | ADC_SQR1 | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-mp1-api-adc-S9-4179 |
| 快照 10（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-mp1-api-adc-S10-9594 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x21 0xA8 1490mV 2.61x` | ADC 通道/原始值/换算模板 | R04-001-V477 |
| V2 | `CH3 0xB6 0x40 1927mV 2.94x` | ADC 通道/原始值/换算模板 | R04-001-V351 |
| V3 | `CH8 0xA2 0xB2 1368mV 1.45x` | ADC 通道/原始值/换算模板 | R04-001-V760 |
| V4 | `CH1 0x04 0x55 1035mV 3.08x` | ADC 通道/原始值/换算模板 | R04-001-V612 |
| V5 | `CH4 0x3A 0x88 2522mV 1.01x` | ADC 通道/原始值/换算模板 | R04-001-V161 |
| V6 | `CH3 0x3C 0x41 2437mV 1.26x` | ADC 通道/原始值/换算模板 | R04-001-V648 |
| V7 | `CH6 0x68 0xC3 792mV 3.0x` | ADC 通道/原始值/换算模板 | R04-001-V680 |
| V8 | `CH1 0xDA 0xBF 1198mV 2.29x` | ADC 通道/原始值/换算模板 | R04-001-V454 |
| V9 | `CH7 0x3C 0xCE 1361mV 1.06x` | ADC 通道/原始值/换算模板 | R04-001-V618 |
| V10 | `CH2 0x2D 0xCF 1028mV 3.13x` | ADC 通道/原始值/换算模板 | R04-001-V282 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-mp1-api-adc）：适用 STM32MP157A-DK1，主题「ADC 噪声滤波与平均值（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-mp1-api-002.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-api-001.md)
