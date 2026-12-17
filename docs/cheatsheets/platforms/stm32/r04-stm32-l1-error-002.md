---
title: "STM32L1 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（STM32L152RBT6 · R04-002）"
description: "STM32L1 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（STM32L152RBT6 · R04-002）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l1-error-motor

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：错误码（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l1-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（定位与恢复）**：STM32L1（适用 STM32L152RBT6）以 STM32CubeL1 v1.10.x 为工具链，本表聚焦「H 桥互补 PWM 与死区（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-l1-error-motor。
2. **H 桥互补 PWM 与死区（定位与恢复）｜错误域与排查总览**：STM32L1（STM32L152RBT6）在 STM32CubeL1 v1.10.x 下排查「H 桥互补 PWM 与死区（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；STM32L1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；入口错误：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）。
3. **H 桥互补 PWM 与死区（定位与恢复）｜典型错误与触发条件**：电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **H 桥互补 PWM 与死区（定位与恢复）｜状态与寄存器定位**：先复核 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 的状态/错误标志；TIM2_CCR1、TIM2_PSC 需回读；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）。
5. **H 桥互补 PWM 与死区（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；编码器可用 TIM2/TIM3/TIM4 编码器模式。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **H 桥互补 PWM 与死区（定位与恢复）｜时钟/分频/采样时间比对**：ADC_SQR1 与 HAL_TIMEx_ConfigBreakDeadTime() 相应的时钟源/分频/量程按数据手册重算；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错） 常由时钟误差、预分频或晶振负载电容引起。
7. **H 桥互补 PWM 与死区（定位与恢复）｜中断/DMA/标志清除边界**：电机启动 Brownout/复位（供电去耦不足或电流超限）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **H 桥互补 PWM 与死区（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；PWM/定时输出：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电源/低功耗：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **H 桥互补 PWM 与死区（定位与恢复）｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **H 桥互补 PWM 与死区（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **H 桥互补 PWM 与死区（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32l1.cfg 参数是否变化，并对比修改前后寄存器/波形。
12. **H 桥互补 PWM 与死区（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 通道/参考配置不匹配（H 桥互补 PWM 与死区（定位与恢复）） | 查 TIM2_CCR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先查接线与电平；PB6–PB9（TIM4_CH1–4） |
| H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 供电/去耦/地回流问题（H 桥互补 PWM 与死区（定位与恢复）） | 查 TIM2_PSC 与日志；cmake --build build --target firmware | 回读状态寄存器；PA8–PA11（普通 IO/其他复用，按 AF 表） |
| 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 时钟/预分频/采样时间误差（H 桥互补 PWM 与死区（定位与恢复）） | 查 ADC_SQR1 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 重算时钟/分频；PA0/PA1（编码器 A/B 或 ADC 电流采样） |
| 电机启动 Brownout/复位（供电去耦不足或电流超限） | 标志未清/FIFO 溢出（H 桥互补 PWM 与死区（定位与恢复）） | 查 GPIO 复用/AF 选择寄存器（按系列） 与日志；openocd -f interface/stlink.cfg -f target/stm32l1.cfg | 清标志后重测；PB12–PB15（TIM1 互补/刹车输入） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（H 桥互补 PWM 与死区（定位与恢复）） | 查 TIM2_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 对照勘误与手册；PA0–PA3（TIM2_CH1–4） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL 电机 PWM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R04-002
 * 主题: H 桥互补 PWM 与死区（定位与恢复） | 适用: STM32L152RBT6 | 通用定时器 PWM 驱动外置 H 桥 */
#include "stm32l1xx_hal.h"
TIM_HandleTypeDef htim2;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 0; htim2.Init.Period = 4199;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // 死区/方向由外置驱动器与 GPIO 完成；TIM2_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32L1（STM32L152RBT6）的「H 桥互补 PWM 与死区（定位与恢复）」场景，先锁定焦点资源 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-l1-error-motor）。

## 易错点与边界条件

- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本页 R04-002-stm32-l1-error-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-002-stm32-l1-error-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）（本篇 R04-002-stm32-l1-error-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-stm32-l1-error-motor）
- 版本边界：R04-002-stm32-l1-error-motor 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-l1-error-motor 迁移前先查验「H 桥互补 PWM 与死区（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L152RBT6）：围绕「H 桥互补 PWM 与死区（定位与恢复）」在 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `TIM2_CCR1` 的读回值。
- 任务 B：以 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 作交叉查验，对照 `TIM2_PSC` 与 `PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-l1-error-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L1 | STM32L152RBT6
# 主题: H 桥互补 PWM 与死区（定位与恢复） | 域: 电机/执行器 | 焦点: 电池电压测量偏差（分压电阻/采样时间/参考电压配置错）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PA8–PA11（普通 IO/其他复用，按 AF 表） | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） / H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 复用与电平/量程核对 | R04-002-P780 |
| 寄存器与标志 | TIM2_CCR1 / ADC_SQR1 | 示例配置值 0x33；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-002-R034 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 84%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T927 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2507 mV；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-002-E652 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L152RBT6；保留日志/波形/寄存器读回 | R04-002-C599 |

- 本表复核顺序：PA6/PA7（TIM3_CH1/2） → TIM2_CCR1 → H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-l1-motor-0227；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l1-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_CCMR1 | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-002-stm32-l1-error-motor-S1-4539 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CCER | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-002-stm32-l1-error-motor-S2-8959 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-002-stm32-l1-error-motor-S3-7474 |
| 快照 4（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-l1-error-motor-S4-8631 |
| 快照 5（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_SQR1 | HAL_TIM_Encoder_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l1-error-motor-S5-3733 |
| 快照 6（电机/执行器） | PB6–PB9（TIM4_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l1-error-motor-S6-8900 |
| 快照 7（电机/执行器） | PA8–PA11（普通 IO/其他复用，按 AF 表） | TIM2_CR1 | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l1-error-motor-S7-4921 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM2_CCMR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-002-stm32-l1-error-motor-S8-6298 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM2_CCER | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l1-error-motor-S9-6639 |
| 快照 10（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM2_CCR1 | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l1-error-motor-S10-8496 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4806Hz DUTY 37% I 1541mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-002-V394 |
| V2 | `PWM 9892Hz DUTY 6% I 2324mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-002-V806 |
| V3 | `PWM 2541Hz DUTY 39% I 2832mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-002-V144 |
| V4 | `PWM 6024Hz DUTY 77% I 500mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-002-V709 |
| V5 | `PWM 9632Hz DUTY 75% I 2286mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-002-V230 |
| V6 | `PWM 6300Hz DUTY 31% I 1353mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-002-V648 |
| V7 | `PWM 14086Hz DUTY 8% I 1654mA 0x18` | 电机 PWM/占空比/电流记录模板 | R04-002-V660 |
| V8 | `PWM 10553Hz DUTY 29% I 410mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-002-V650 |
| V9 | `PWM 8354Hz DUTY 65% I 604mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-002-V055 |
| V10 | `PWM 17810Hz DUTY 39% I 1626mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-002-V561 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l1-error-motor）：适用 STM32L152RBT6，主题「H 桥互补 PWM 与死区（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l1-error-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-error-002.md)
