---
title: "跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ STM32F1 · R04-003）"
description: "STM32F4 ↔ STM32F1 错误码速查表：电机电流采样（定位与恢复）；适用 STM32F4 ↔ STM32F1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32F1 / STM32F4 ↔ STM32F1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台工具链命令｜STM32F4 ↔ STM32F1 错误码速查表：电机电流采样（定位与恢复）（STM32F4 ↔ STM32F1 · R04-003）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-toolchain-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F4 ↔ STM32F1：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；STM32F1：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-toolchain-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（定位与恢复）**：STM32F4 ↔ STM32F1（适用 STM32F4 ↔ STM32F1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「电机电流采样（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-toolchain-error-motor。
2. **电机电流采样（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）在 STM32CubeF4 v1.28.x 下排查「电机电流采样（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32F4 ↔ STM32F1：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **电机电流采样（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电机电流采样（定位与恢复）｜状态与寄存器定位**：调试时优先校验 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；STM32F4：TIM1_CCER、STM32F4：TIM1_CCR1 需回读；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **电机电流采样（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；相电流采样可用 ADC1/ADC2 与 TIM1 触发同步。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电机电流采样（定位与恢复）｜时钟/分频/采样时间比对**：STM32F1：TIM1_CR1 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **电机电流采样（定位与恢复）｜中断/DMA/标志清除边界**：STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电机电流采样（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电源/低功耗：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电机电流采样（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电机电流采样（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电机电流采样（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32F1；SDK/芯片升级后重新测试 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 参数是否变化，并对比修改前后寄存器/波形。
12. **电机电流采样（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（电机电流采样（定位与恢复）） | 查 STM32F4：TIM1_CCER 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 先查接线与电平；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（电机电流采样（定位与恢复）） | 查 STM32F4：TIM1_CCR1 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32F4：PA6/PA7（TIM3_CH1/2） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（电机电流采样（定位与恢复）） | 查 STM32F1：TIM1_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32F1：PA8–PA11（TIM1_CH1–4） |
| STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 标志未清/FIFO 溢出（电机电流采样（定位与恢复）） | 查 STM32F1：TIM1_CCMR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 清标志后重测；STM32F1：PB13–PB15（TIM1_CH1N–3N） |
| STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 引脚复用/驱动配置错（电机电流采样（定位与恢复）） | 查 STM32F1：TIM1_CCER 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32F1：PA0–PA3（TIM2_CH1–4） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: 电机电流采样（定位与恢复） | 适用: STM32F4 ↔ STM32F1 | 互补 PWM + 死区 + 刹车 */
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

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: 电机电流采样（定位与恢复） | 适用: STM32F4 ↔ STM32F1 | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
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

阅读本篇后可直接按 STM32F4 ↔ STM32F1 的「电机电流采样（定位与恢复）」排查清单查验 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32F1；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-toolchain-error-motor）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-cross-toolchain-error-motor 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-cross-toolchain-error-motor 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-cross-toolchain-error-motor 观察项）。
- 设置边界：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-003-cross-toolchain-error-motor）
- 版本边界：R04-003-cross-toolchain-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32F1；本篇 R04-003-cross-toolchain-error-motor 迁移前先查验「电机电流采样（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「电机电流采样（定位与恢复）」在 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `STM32F4：TIM1_CCMR1` 的读回值。
- 任务 B：以 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉查验，对照 `STM32F4：TIM1_CCER` 与 `STM32F1：PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-toolchain-error-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: 电机电流采样（定位与恢复） | 域: 电机/执行器 | 焦点: STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA6/PA7（TIM3_CH1/2）；STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-003-P878 |
| 寄存器与标志 | STM32F1：TIM1_CCR1 / STM32F4：TIM1_CCMR1 | 示例配置值 0x36；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R482 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 59%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T049 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2792 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-003-E006 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F4 ↔ STM32F1；保留日志/波形/寄存器读回 | R04-003-C135 |

- 本表比对顺序：STM32F4：PA6/PA7（TIM3_CH1/2） → STM32F1：TIM1_CCR1 → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-toolchain-motor-8884；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-toolchain-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-error-motor-S1-2375 |
| 快照 2（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-error-motor-S2-4911 |
| 快照 3（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-error-motor-S3-1097 |
| 快照 4（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | STM32F4：HAL_TIM_PWM_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-error-motor-S4-0331 |
| 快照 5（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | STM32F4：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-error-motor-S5-7302 |
| 快照 6（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-error-motor-S6-1327 |
| 快照 7（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-error-motor-S7-2776 |
| 快照 8（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | STM32F1：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-error-motor-S8-0050 |
| 快照 9（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-error-motor-S9-0438 |
| 快照 10（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-error-motor-S10-9397 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4185Hz DUTY 38% I 1106mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-003-V012 |
| V2 | `PWM 8693Hz DUTY 81% I 2273mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-003-V438 |
| V3 | `PWM 9606Hz DUTY 58% I 1846mA 0x86` | 电机 PWM/占空比/电流记录模板 | R04-003-V744 |
| V4 | `PWM 19873Hz DUTY 71% I 2137mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-003-V432 |
| V5 | `PWM 18146Hz DUTY 42% I 2107mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-003-V728 |
| V6 | `PWM 14037Hz DUTY 62% I 328mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-003-V925 |
| V7 | `PWM 16007Hz DUTY 23% I 1997mA 0xE9` | 电机 PWM/占空比/电流记录模板 | R04-003-V437 |
| V8 | `PWM 10028Hz DUTY 22% I 1638mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-003-V089 |
| V9 | `PWM 15397Hz DUTY 13% I 2222mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-003-V413 |
| V10 | `PWM 9238Hz DUTY 17% I 2398mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-003-V017 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-003-cross-toolchain-error-motor）：适用 STM32F4 ↔ STM32F1，主题「电机电流采样（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-toolchain-error-004.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-error-003.md)
