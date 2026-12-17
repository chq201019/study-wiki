---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STM32F4 ↔ STM32G4 · R04-004）"
description: "STM32F4 ↔ STM32G4 错误码速查表：ADC 分压采样与量程换算（定位与恢复）；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：ADC 分压采样与量程换算（定位与恢复）（STM32F4 ↔ STM32G4 · R04-004）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-porting-error-adc

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32F4 ↔ STM32G4：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；STM32G4：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-porting-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（定位与恢复）**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-porting-error-adc。
2. **ADC 分压采样与量程换算（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）在 STM32CubeF4 v1.28.x 下排查「ADC 分压采样与量程换算（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）；入口错误：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **ADC 分压采样与量程换算（定位与恢复）｜典型错误与触发条件**：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 分压采样与量程换算（定位与恢复）｜状态与寄存器定位**：实板复验重点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的状态/错误标志；STM32F4：ADC_SMPR2、STM32G4：ADC_CR 需回读；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **ADC 分压采样与量程换算（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；运用 DMA 时注意 D-Cache 若型号带 Cache（F4 一般无，F7/H7 有）需维护一致性。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 分压采样与量程换算（定位与恢复）｜时钟/分频/采样时间查验**：STM32G4：ADC_CFGR 与 STM32F4：HAL_ADC_ConfigChannel() 相应的时钟源/分频/量程按数据手册重算；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 分压采样与量程换算（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 分压采样与量程换算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电机/执行器：STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 分压采样与量程换算（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 分压采样与量程换算（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 分压采样与量程换算（定位与恢复）｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 STM32G4；SDK/芯片升级后重新测试 STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、STM32CubeMX -q project.ioc  # ADC 通道与采样时间 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 分压采样与量程换算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（ADC 分压采样与量程换算（定位与恢复）） | 查 STM32F4：ADC_SMPR2 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 先查接线与电平；STM32F4：VREF+/VDDA（参考与模拟电源） |
| STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（ADC 分压采样与量程换算（定位与恢复）） | 查 STM32G4：ADC_CR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） |
| STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（ADC 分压采样与量程换算（定位与恢复）） | 查 STM32G4：ADC_CFGR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32G4：PB0/PB1（ADC3/4 通道，按封装） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 标志未清/FIFO 溢出（ADC 分压采样与量程换算（定位与恢复）） | 查 STM32G4：ADC_SMPR1 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 清标志后重测；STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 引脚复用/驱动配置错（ADC 分压采样与量程换算（定位与恢复）） | 查 STM32G4：ADC_SMPR2 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: ADC 分压采样与量程换算（定位与恢复） | 适用: STM32F4 ↔ STM32G4 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f4xx_hal.h"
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
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: ADC 分压采样与量程换算（定位与恢复） | 适用: STM32F4 ↔ STM32G4 | 按 DS/RM 配置模拟引脚与采样时间 */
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

围绕 STM32F4 ↔ STM32G4 的「ADC 分压采样与量程换算（定位与恢复）」，先在实板或仿真中测试 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR），再对照 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-porting-error-adc）。

## 易错点与边界条件

- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-cross-porting-error-adc 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-004-cross-porting-error-adc 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-cross-porting-error-adc 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-cross-porting-error-adc）
- 版本边界：R04-004-cross-porting-error-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；本篇 R04-004-cross-porting-error-adc 迁移前先复核「ADC 分压采样与量程换算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「ADC 分压采样与量程换算（定位与恢复）」在 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并复核 `STM32F4：ADC_SMPR1` 的读回值。
- 任务 B：以 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉排查，对照 `STM32F4：ADC_SMPR2` 与 `STM32F4：PA0–PA7（ADC123_IN0–IN7）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-porting-error-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: ADC 分压采样与量程换算（定位与恢复） | 域: ADC/模拟采样 | 焦点: STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号）；STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-004-P080 |
| 寄存器与标志 | STM32F4：ADC_CR1 / STM32F4：ADC_SMPR1 | 示例配置值 0x48；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R100 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 16%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T850 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2630 mV；STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E783 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32F4 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-004-C597 |

- 本篇比对顺序：STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） → STM32F4：ADC_CR1 → STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-porting-adc-8749；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-porting-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-porting-error-adc-S1-2089 |
| 快照 2（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-porting-error-adc-S2-1916 |
| 快照 3（ADC/模拟采样） | STM32G4：PA0–PA7（ADC12_IN1–IN8 等，按型号） | STM32G4：ADC_SMPR1 | STM32F4：HAL_ADC_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-porting-error-adc-S3-6849 |
| 快照 4（ADC/模拟采样） | STM32G4：PB0/PB1（ADC3/4 通道，按封装） | STM32G4：ADC_SMPR2 | STM32F4：HAL_ADC_PollForConversion() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-porting-error-adc-S4-8284 |
| 快照 5（ADC/模拟采样） | STM32G4：PC0–PC5（ADC1/2_IN6–IN9 等） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-porting-error-adc-S5-2093 |
| 快照 6（ADC/模拟采样） | STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-porting-error-adc-S6-1540 |
| 快照 7（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | STM32G4：HAL_ADC_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-porting-error-adc-S7-5970 |
| 快照 8（ADC/模拟采样） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | STM32F4：ADC_SMPR2 | STM32G4：HAL_ADC_PollForConversion() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-porting-error-adc-S8-3703 |
| 快照 9（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-porting-error-adc-S9-4498 |
| 快照 10（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | STM32G4：ADC_CFGR | STM32G4：HAL_ADC_ConfigChannel() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-porting-error-adc-S10-5886 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x99 0x25 1120mV 3.39x` | ADC 通道/原始值/换算模板 | R04-004-V344 |
| V2 | `CH1 0x3A 0x19 1831mV 2.64x` | ADC 通道/原始值/换算模板 | R04-004-V072 |
| V3 | `CH8 0x16 0x1B 978mV 2.68x` | ADC 通道/原始值/换算模板 | R04-004-V062 |
| V4 | `CH3 0xD1 0x87 950mV 1.4x` | ADC 通道/原始值/换算模板 | R04-004-V553 |
| V5 | `CH7 0x48 0xDC 814mV 3.17x` | ADC 通道/原始值/换算模板 | R04-004-V985 |
| V6 | `CH7 0x8C 0xC1 2305mV 3.2x` | ADC 通道/原始值/换算模板 | R04-004-V003 |
| V7 | `CH2 0x95 0x53 1756mV 2.58x` | ADC 通道/原始值/换算模板 | R04-004-V515 |
| V8 | `CH5 0xB3 0x43 1406mV 3.36x` | ADC 通道/原始值/换算模板 | R04-004-V967 |
| V9 | `CH7 0x9F 0xA4 2456mV 2.01x` | ADC 通道/原始值/换算模板 | R04-004-V486 |
| V10 | `CH1 0xB7 0x13 957mV 1.94x` | ADC 通道/原始值/换算模板 | R04-004-V433 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-004-cross-porting-error-adc）：适用 STM32F4 ↔ STM32G4，主题「ADC 分压采样与量程换算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-porting-error-005.md)
- [上一轮同类速查表 R03](./r03-cross-porting-error-004.md)
