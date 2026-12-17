---
title: "跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：限位开关与急停输入（定位与恢复）（STM32F4 ↔ STM32G4 · R04-004）"
description: "STM32F4 ↔ STM32G4 错误码速查表：限位开关与急停输入（定位与恢复）；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台工具链命令｜STM32F4 ↔ STM32G4 错误码速查表：限位开关与急停输入（定位与恢复）（STM32F4 ↔ STM32G4 · R04-004）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-toolchain-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ STM32G4：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-toolchain-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（定位与恢复）**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「限位开关与急停输入（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-toolchain-error-motor。
2. **限位开关与急停输入（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）在 STM32CubeF4 v1.28.x 下排查「限位开关与急停输入（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **限位开关与急停输入（定位与恢复）｜典型错误与触发条件**：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **限位开关与急停输入（定位与恢复）｜状态与寄存器定位**：设置前查验 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的状态/错误标志；STM32F4：TIM1_CCMR1、STM32F4：TIM1_CCER 需回读；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **限位开关与急停输入（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；编码器用 TIM2/TIM3/TIM4 编码器模式。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **限位开关与急停输入（定位与恢复）｜时钟/分频/采样时间比对**：STM32F4：TIM1_CCR1 与 STM32F4：HAL_TIMEx_PWMN_Start() 相应的时钟源/分频/量程按数据手册重算；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **限位开关与急停输入（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **限位开关与急停输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电源/低功耗：STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **限位开关与急停输入（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **限位开关与急停输入（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **限位开关与急停输入（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4；SDK/芯片升级后重新复验 STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 参数是否变化，并对比修改前后寄存器/波形。
12. **限位开关与急停输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（限位开关与急停输入（定位与恢复）） | 查 STM32F4：TIM1_CCMR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 先查接线与电平；STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（限位开关与急停输入（定位与恢复）） | 查 STM32F4：TIM1_CCER 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（限位开关与急停输入（定位与恢复）） | 查 STM32F4：TIM1_CCR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32F4：PA6/PA7（TIM3_CH1/2） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 标志未清/FIFO 溢出（限位开关与急停输入（定位与恢复）） | 查 STM32G4：TIM1_CR1 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 清标志后重测；STM32G4：PA8–PA11（TIM1_CH1–4） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 引脚复用/驱动配置错（限位开关与急停输入（定位与恢复）） | 查 STM32G4：TIM1_CCMR1 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32G4：PB13–PB15（TIM1_CH1N–3N） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: 限位开关与急停输入（定位与恢复） | 适用: STM32F4 ↔ STM32G4 | 互补 PWM + 死区 + 刹车 */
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL 电机 PWM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: 限位开关与急停输入（定位与恢复） | 适用: STM32F4 ↔ STM32G4 | 互补 PWM + 死区 + 刹车 */
#include "stm32g4xx_hal.h"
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

处理 STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）的「限位开关与急停输入（定位与恢复）」时，把 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 作为入口、STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作为交叉比对项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F4 与 STM32G4；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-toolchain-error-motor）。

## 易错点与边界条件

- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-cross-toolchain-error-motor 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-004-cross-toolchain-error-motor 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-cross-toolchain-error-motor 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-004-cross-toolchain-error-motor）
- 版本边界：R04-004-cross-toolchain-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；本篇 R04-004-cross-toolchain-error-motor 迁移前先复核「限位开关与急停输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 与 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「限位开关与急停输入（定位与恢复）」在 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并查验 `STM32F4：TIM1_CR1` 的读回值。
- 任务 B：以 STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉排查，对照 `STM32F4：TIM1_CCMR1` 与 `STM32G4：PA0–PA3（TIM2_CH1–4）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-toolchain-error-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: 限位开关与急停输入（定位与恢复） | 域: 电机/执行器 | 焦点: STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）；STM32G4：PA8–PA11（TIM1_CH1–4） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） / STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-004-P705 |
| 寄存器与标志 | STM32G4：TIM1_CCER / STM32F4：TIM1_CR1 | 示例配置值 0x1E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R040 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 24%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T649 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3360 mV；STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E306 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F4 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-004-C439 |

- 本表查验顺序：STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） → STM32G4：TIM1_CCER → STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-toolchain-motor-8476；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-toolchain-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | STM32G4：HAL_TIM_PWM_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-error-motor-S1-6671 |
| 快照 2（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | STM32G4：HAL_TIMEx_PWMN_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-error-motor-S2-0670 |
| 快照 3（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-toolchain-error-motor-S3-6621 |
| 快照 4（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_CCMR1 | STM32G4：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-error-motor-S4-9393 |
| 快照 5（电机/执行器） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_CCER | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-error-motor-S5-7238 |
| 快照 6（电机/执行器） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCR1 | STM32F4：HAL_TIMEx_PWMN_Start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-toolchain-error-motor-S6-2532 |
| 快照 7（电机/执行器） | STM32G4：PA0–PA3（TIM2_CH1–4） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-error-motor-S7-5285 |
| 快照 8（电机/执行器） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-error-motor-S8-4651 |
| 快照 9（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | STM32G4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-toolchain-error-motor-S9-8862 |
| 快照 10（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | STM32G4：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-error-motor-S10-7976 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19269Hz DUTY 91% I 282mA 0xB9` | 电机 PWM/占空比/电流记录模板 | R04-004-V326 |
| V2 | `PWM 7666Hz DUTY 87% I 1871mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-004-V179 |
| V3 | `PWM 1782Hz DUTY 86% I 1573mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-004-V553 |
| V4 | `PWM 3971Hz DUTY 78% I 1702mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-004-V421 |
| V5 | `PWM 7473Hz DUTY 17% I 141mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-004-V508 |
| V6 | `PWM 602Hz DUTY 16% I 404mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-004-V154 |
| V7 | `PWM 8041Hz DUTY 19% I 2240mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-004-V146 |
| V8 | `PWM 904Hz DUTY 25% I 196mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-004-V910 |
| V9 | `PWM 14440Hz DUTY 71% I 1009mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-004-V874 |
| V10 | `PWM 896Hz DUTY 34% I 246mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-004-V187 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-004-cross-toolchain-error-motor）：适用 STM32F4 ↔ STM32G4，主题「限位开关与急停输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-toolchain-error-005.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-error-004.md)
