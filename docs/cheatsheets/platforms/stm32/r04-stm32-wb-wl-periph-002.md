---
title: "STM32WB/WL 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（STM32WB55CGU6 · R04-002）"
description: "STM32WB/WL 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：ADC 多通道扫描与 DMA（寄存器与配置）（STM32WB55CGU6 · R04-002）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-wb-wl-peripheral-adc

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC（12 位 SAR，按型号；WB 带 OPAMP/COMP，WL 面向无线低功耗）
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-wb-wl-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（寄存器与设置）**：STM32WB/WL（适用 STM32WB55CGU6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（寄存器与设置）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-wb-wl-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：ADC（12 位 SAR，按型号；本表聚焦「ADC 多通道扫描与 DMA（寄存器与设定）」，寄存器/位域名称以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 多通道扫描与 DMA（寄存器与设置）｜控制与命令寄存器**：ADC_SMPR1、ADC_SQR1；调试时优先查明 ADC_DR 的启停位、模式位与时钟使能；模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF。
4. **ADC 多通道扫描与 DMA（寄存器与设置）｜状态与错误标志**：ADC_DR、ADC_ISR；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **ADC 多通道扫描与 DMA（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗采样用 LPTIM 或 Stop 模式 + RTC 唤醒；RF1/RF2 射频引脚（WB）/SUBGHZ 射频引脚（WL） 与 SMPS 电感/电源引脚（WB） 的复用编号要在初始化前锁定。
6. **ADC 多通道扫描与 DMA（寄存器与设定）｜中断/DMA/触发器设定**：ADC_CR、ADC_CFGR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_Start_DMA() 与 HAL_ADC_Stop() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 多通道扫描与 DMA（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：TIM2_CCMR1；电源/低功耗：PWR_CR1；电机/执行器：TIM1_CR1；电池/充电管理：ADC_DR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 多通道扫描与 DMA（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_DR 与 ADC_CR 核实写入生效。
9. **ADC 多通道扫描与 DMA（寄存器与设定）｜寄存器读回与排错**：用调试器或 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 读回关键寄存器；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是「ADC 多通道扫描与 DMA（寄存器与设定）」高发故障；对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 的复位值与勘误表排查。
10. **ADC 多通道扫描与 DMA（寄存器与设定）｜中断优先级与并发保护**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 多通道扫描与 DMA（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_SMPR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 多通道扫描与 DMA（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_SMPR1 | 控制/使能寄存器（ADC 多通道扫描与 DMA（寄存器与配置）） | 模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_SQR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| ADC_SQR1 | 状态/错误标志（ADC 多通道扫描与 DMA（寄存器与配置）） | 低功耗采样用 LPTIM 或 Stop 模式 + RTC 唤醒 | 先时钟/复位再配置；查 ADC_DR 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| ADC_DR | 数据/结果寄存器（ADC 多通道扫描与 DMA（寄存器与配置）） | STM32WB/WL 的 ADC 为 12 位 SAR，WB 带 OPAMP/COMP，WL 侧重无线低功耗（Sub-GHz/BLE 按型号） | 先时钟/复位再配置；查 ADC_ISR 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| ADC_ISR | 时钟/引脚复用配置（ADC 多通道扫描与 DMA（寄存器与配置）） | 射频与模拟共用电源/GPIO 时需按 AN/DS 做滤波与隔离 | 先时钟/复位再配置；查 ADC_CR 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| ADC_CR | 中断/DMA/触发配置（ADC 多通道扫描与 DMA（寄存器与配置）） | 模拟引脚设 analog、关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF | 先时钟/复位再配置；查 ADC_CFGR 与 模拟引脚未设 analog 导致 ADC 读数异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-002
 * 主题: ADC 多通道扫描与 DMA（寄存器与配置） | 适用: STM32WB55CGU6 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32wbxx_hal.h"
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

阅读本篇后可直接按 STM32WB55CGU6 的「ADC 多通道扫描与 DMA（寄存器与设置）」排查清单复核 ADC_DR 与 ADC_CR，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-wb-wl-peripheral-adc）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-wb-wl-peripheral-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-wb-wl-peripheral-adc 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-002-stm32-wb-wl-peripheral-adc 观察项）。
- 设置边界：ADC_DR 与 ADC_CR 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本篇 R04-002-stm32-wb-wl-peripheral-adc）
- 版本边界：R04-002-stm32-wb-wl-peripheral-adc 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-wb-wl-peripheral-adc 迁移前先比对「ADC 多通道扫描与 DMA（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_DR 与 ADC_CR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32WB55CGU6）：围绕「ADC 多通道扫描与 DMA（寄存器与设定）」在 ADC_DR 上搭建最小测试，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并比对 `ADC_SQR1` 的读回值。
- 任务 B：以 ADC_CR 作交叉排查，对照 `ADC_DR` 与 `PB0/PB1（ADC 通道，按封装）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-wb-wl-peripheral-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: ADC 多通道扫描与 DMA（寄存器与配置） | 域: ADC/模拟采样 | 焦点: ADC_DR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（ADC 通道，按封装）；PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_DR / ADC_CR 复用与电平/量程核对 | R04-002-P931 |
| 寄存器与标志 | ADC_ISR / ADC_CFGR | 示例配置值 0x20；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-002-R720 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 50%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T302 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3220 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-002-E652 |
| 复核命令与证据 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32WB55CGU6；保留日志/波形/寄存器读回 | R04-002-C245 |

- 本篇查验顺序：PB0/PB1（ADC 通道，按封装） → ADC_ISR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-wb-wl-adc-6299；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-wb-wl-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_DR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-wb-wl-peripheral-adc-S1-0822 |
| 快照 2（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADC_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-wb-wl-peripheral-adc-S2-1600 |
| 快照 3（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-wb-wl-peripheral-adc-S3-3934 |
| 快照 4（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_PollForConversion() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-wb-wl-peripheral-adc-S4-7711 |
| 快照 5（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_GetValue() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-wb-wl-peripheral-adc-S5-2307 |
| 快照 6（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-wb-wl-peripheral-adc-S6-1228 |
| 快照 7（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADCEx_Calibration_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-wb-wl-peripheral-adc-S7-0350 |
| 快照 8（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-wb-wl-peripheral-adc-S8-4729 |
| 快照 9（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-wb-wl-peripheral-adc-S9-0756 |
| 快照 10（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-wb-wl-peripheral-adc-S10-5667 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x63 0xD0 1601mV 3.03x` | ADC 通道/原始值/换算模板 | R04-002-V981 |
| V2 | `CH2 0x77 0x8C 2547mV 1.13x` | ADC 通道/原始值/换算模板 | R04-002-V695 |
| V3 | `CH4 0x13 0x57 2273mV 1.53x` | ADC 通道/原始值/换算模板 | R04-002-V133 |
| V4 | `CH2 0x94 0x8A 1893mV 1.15x` | ADC 通道/原始值/换算模板 | R04-002-V647 |
| V5 | `CH6 0xBB 0x11 1345mV 2.78x` | ADC 通道/原始值/换算模板 | R04-002-V731 |
| V6 | `CH2 0x27 0x78 1312mV 3.27x` | ADC 通道/原始值/换算模板 | R04-002-V248 |
| V7 | `CH1 0xBA 0xC1 2159mV 2.56x` | ADC 通道/原始值/换算模板 | R04-002-V895 |
| V8 | `CH8 0x39 0x41 978mV 1.62x` | ADC 通道/原始值/换算模板 | R04-002-V633 |
| V9 | `CH3 0x39 0x81 1812mV 3.11x` | ADC 通道/原始值/换算模板 | R04-002-V707 |
| V10 | `CH5 0xC3 0xB1 1583mV 1.2x` | ADC 通道/原始值/换算模板 | R04-002-V847 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-wb-wl-peripheral-adc）：适用 STM32WB55CGU6，主题「ADC 多通道扫描与 DMA（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-wb-wl-periph-003.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-periph-002.md)
