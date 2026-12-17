---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-007）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：编码器 A/B 相输入（定位与恢复）；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：编码器 A/B 相输入（定位与恢复）（STM32F4 ↔ STM32L4/L4+ · R04-007）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-peripheral-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F4 ↔ STM32L4/L4+：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；STM32L4/L4+：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-peripheral-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（定位与恢复）**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「编码器 A/B 相输入（定位与恢复）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-peripheral-error-motor。
2. **编码器 A/B 相输入（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）在 STM32CubeF4 v1.28.x 下排查「编码器 A/B 相输入（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32L4/L4+：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
3. **编码器 A/B 相输入（定位与恢复）｜典型错误与触发条件**：STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **编码器 A/B 相输入（定位与恢复）｜状态与寄存器定位**：实板测试重点 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 的状态/错误标志；STM32F4：TIM1_CCR1、STM32L4/L4+：TIM1_CR1 需回读；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。
5. **编码器 A/B 相输入（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；相电流采样可用 ADC1/ADC2 与 TIM1 触发同步。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **编码器 A/B 相输入（定位与恢复）｜时钟/分频/采样时间比对**：STM32L4/L4+：TIM1_CCMR1 与 STM32F4：HAL_TIM_Encoder_Start() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 常由时钟误差、预分频或晶振负载电容引起。
7. **编码器 A/B 相输入（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **编码器 A/B 相输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；PWM/定时输出：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电池/充电管理：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **编码器 A/B 相输入（定位与恢复）｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **编码器 A/B 相输入（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **编码器 A/B 相输入（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；SDK/芯片升级后重新复验 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **编码器 A/B 相输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 通道/参考配置不匹配（编码器 A/B 相输入（定位与恢复）） | 查 STM32F4：TIM1_CCR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先查接线与电平；STM32F4：PA6/PA7（TIM3_CH1/2） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 供电/去耦/地回流问题（编码器 A/B 相输入（定位与恢复）） | 查 STM32L4/L4+：TIM1_CR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 回读状态寄存器；STM32L4/L4+：PA8–PA11（TIM1_CH1–4） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 时钟/预分频/采样时间误差（编码器 A/B 相输入（定位与恢复）） | 查 STM32L4/L4+：TIM1_CCMR1 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 标志未清/FIFO 溢出（编码器 A/B 相输入（定位与恢复）） | 查 STM32L4/L4+：TIM1_CCER 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） |
| STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（编码器 A/B 相输入（定位与恢复）） | 查 STM32L4/L4+：TIM1_CCR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 对照勘误与手册；STM32L4/L4+：PA6/PA7（TIM3_CH1/2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: 编码器 A/B 相输入（定位与恢复） | 适用: STM32F4 ↔ STM32L4/L4+ | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL 电机 PWM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-007
 * 主题: 编码器 A/B 相输入（定位与恢复） | 适用: STM32F4 ↔ STM32L4/L4+ | 互补 PWM + 死区 + 刹车 */
#include "stm32l4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32F4 ↔ STM32L4/L4+ 的「编码器 A/B 相输入（定位与恢复）」，先在实板或仿真中测试 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），再对照 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-cross-peripheral-error-motor）。

## 易错点与边界条件

- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-cross-peripheral-error-motor 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-cross-peripheral-error-motor 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-007-cross-peripheral-error-motor 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-cross-peripheral-error-motor）
- 版本边界：R04-007-cross-peripheral-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；本篇 R04-007-cross-peripheral-error-motor 迁移前先查验「编码器 A/B 相输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「编码器 A/B 相输入（定位与恢复）」在 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `STM32F4：TIM1_CCER` 的读回值。
- 任务 B：以 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 作交叉查验，对照 `STM32F4：TIM1_CCR1` 与 `STM32F4：PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-peripheral-error-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 编码器 A/B 相输入（定位与恢复） | 域: 电机/执行器 | 焦点: STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA8–PA11（TIM1_CH1–4）；STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） / STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 复用与电平/量程核对 | R04-007-P754 |
| 寄存器与标志 | STM32F4：TIM1_CR1 / STM32F4：TIM1_CCER | 示例配置值 0x5F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R247 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 87%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T119 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2759 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-007-E909 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-007-C868 |

- 本篇查验顺序：STM32L4/L4+：PA8–PA11（TIM1_CH1–4） → STM32F4：TIM1_CR1 → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-peripheral-motor-0525；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-peripheral-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-peripheral-error-motor-S1-3581 |
| 快照 2（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32L4/L4+：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-peripheral-error-motor-S2-5204 |
| 快照 3（电机/执行器） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_CCER | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-peripheral-error-motor-S3-4667 |
| 快照 4（电机/执行器） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCR1 | STM32F4：HAL_TIMEx_PWMN_Start() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-peripheral-error-motor-S4-5684 |
| 快照 5（电机/执行器） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-peripheral-error-motor-S5-3546 |
| 快照 6（电机/执行器） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-peripheral-error-motor-S6-3561 |
| 快照 7（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-peripheral-error-motor-S7-6711 |
| 快照 8（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | STM32L4/L4+：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-peripheral-error-motor-S8-3308 |
| 快照 9（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-peripheral-error-motor-S9-7867 |
| 快照 10（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32L4/L4+：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_Encoder_Start() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-peripheral-error-motor-S10-1369 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7255Hz DUTY 46% I 2668mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-007-V630 |
| V2 | `PWM 1231Hz DUTY 43% I 259mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-007-V372 |
| V3 | `PWM 18568Hz DUTY 34% I 2944mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-007-V306 |
| V4 | `PWM 16459Hz DUTY 79% I 2306mA 0xC9` | 电机 PWM/占空比/电流记录模板 | R04-007-V798 |
| V5 | `PWM 544Hz DUTY 81% I 1654mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-007-V525 |
| V6 | `PWM 9906Hz DUTY 79% I 1932mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-007-V786 |
| V7 | `PWM 7354Hz DUTY 7% I 689mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-007-V403 |
| V8 | `PWM 6532Hz DUTY 74% I 2159mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-007-V687 |
| V9 | `PWM 9989Hz DUTY 64% I 722mA 0xF1` | 电机 PWM/占空比/电流记录模板 | R04-007-V012 |
| V10 | `PWM 5659Hz DUTY 77% I 2493mA 0x20` | 电机 PWM/占空比/电流记录模板 | R04-007-V933 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-007-cross-peripheral-error-motor）：适用 STM32F4 ↔ STM32L4/L4+，主题「编码器 A/B 相输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-peripheral-error-008.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-error-007.md)
