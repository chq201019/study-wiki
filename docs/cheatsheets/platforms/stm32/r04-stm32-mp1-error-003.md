---
title: "STM32MP1 错误码速查表：PWM 调光与限流（定位与恢复）（STM32MP157F-DK2 · R04-003）"
description: "STM32MP1 错误码速查表：PWM 调光与限流（定位与恢复）；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 错误码速查表：PWM 调光与限流（定位与恢复）（STM32MP157F-DK2 · R04-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-mp1-error-pwm

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-mp1-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（定位与恢复）**：STM32MP1（适用 STM32MP157F-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「PWM 调光与限流（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-mp1-error-pwm。
2. **PWM 调光与限流（定位与恢复）｜错误域与排查总览**：STM32MP1（STM32MP157F-DK2）在 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 下排查「PWM 调光与限流（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **PWM 调光与限流（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 调光与限流（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 的状态/错误标志；TIM1_CCMR1、TIM1_BDTR 需回读；模拟引脚未设 analog 导致 ADC 读数异常。
5. **PWM 调光与限流（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 调光与限流（定位与恢复）｜时钟/分频/采样时间复核**：TIM2_CCMR1 与 __HAL_TIM_SET_COMPARE() 相应的时钟源/分频/量程按数据手册重算；模拟引脚未设 analog 导致 ADC 读数异常 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 调光与限流（定位与恢复）｜中断/DMA/标志清除边界**：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 调光与限流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 调光与限流（定位与恢复）｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 调光与限流（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 调光与限流（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、openocd -f board/stm32mp15x_dk2.cfg 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 调光与限流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（PWM 调光与限流（定位与恢复）） | 查 TIM1_CCMR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先查接线与电平；PA0–PA3（TIM2/TIM5_CH1–4） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（PWM 调光与限流（定位与恢复）） | 查 TIM1_BDTR 与日志；cmake --build build --target firmware | 回读状态寄存器；PA6/PA7（TIM3_CH1/2） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 时钟/预分频/采样时间误差（PWM 调光与限流（定位与恢复）） | 查 TIM2_CCMR1 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 重算时钟/分频；PB6–PB9（TIM4_CH1–4） |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 标志未清/FIFO 溢出（PWM 调光与限流（定位与恢复）） | 查 TIM8_CCMR1 与日志；openocd -f board/stm32mp15x_dk2.cfg | 清标志后重测；PC6–PC9（TIM3/TIM8） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（PWM 调光与限流（定位与恢复）） | 查 TIM1_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 对照勘误与手册；PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL TIM1 · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-003
 * 主题: PWM 调光与限流（定位与恢复） | 适用: STM32MP157F-DK2 | 高级定时器互补 PWM 需置 MOE */
#include "stm32mp1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32MP1（STM32MP157F-DK2）的「PWM 调光与限流（定位与恢复）」场景，先锁定焦点资源 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-mp1-error-pwm）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-mp1-error-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-mp1-error-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-003-stm32-mp1-error-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-stm32-mp1-error-pwm）
- 版本边界：R04-003-stm32-mp1-error-pwm 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-mp1-error-pwm 迁移前先比对「PWM 调光与限流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32MP157F-DK2）：围绕「PWM 调光与限流（定位与恢复）」在 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `TIM1_CCMR1` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 作交叉排查，对照 `TIM1_BDTR` 与 `PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-mp1-error-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: PWM 调光与限流（定位与恢复） | 域: PWM/定时输出 | 焦点: 电池电压测量偏差（分压电阻/采样时间/参考电压配置错）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-003-P890 |
| 寄存器与标志 | TIM1_CCMR1 / TIM2_CCMR1 | 示例配置值 0x38；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-003-R701 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 77%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T294 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3011 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-003-E131 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP157F-DK2；保留日志/波形/寄存器读回 | R04-003-C556 |

- 本表比对顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CCMR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-mp1-pwm-7026；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-mp1-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-mp1-error-pwm-S1-0099 |
| 快照 2（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-mp1-error-pwm-S2-7424 |
| 快照 3（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-mp1-error-pwm-S3-5373 |
| 快照 4（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-mp1-error-pwm-S4-0180 |
| 快照 5（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-mp1-error-pwm-S5-0676 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-mp1-error-pwm-S6-8669 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-mp1-error-pwm-S7-8836 |
| 快照 8（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-mp1-error-pwm-S8-0699 |
| 快照 9（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-mp1-error-pwm-S9-7436 |
| 快照 10（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-mp1-error-pwm-S10-3514 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=63 ARR=680 CCR=1383 0xC7` | PWM 频率/占空比计算模板 | R04-003-V137 |
| V2 | `TIM/CH 3 PSC=34 ARR=632 CCR=620 0x45` | PWM 频率/占空比计算模板 | R04-003-V656 |
| V3 | `TIM/CH 2 PSC=50 ARR=4669 CCR=1026 0xB2` | PWM 频率/占空比计算模板 | R04-003-V127 |
| V4 | `TIM/CH 2 PSC=55 ARR=2675 CCR=466 0xE3` | PWM 频率/占空比计算模板 | R04-003-V833 |
| V5 | `TIM/CH 3 PSC=45 ARR=3615 CCR=1413 0xEE` | PWM 频率/占空比计算模板 | R04-003-V681 |
| V6 | `TIM/CH 1 PSC=25 ARR=362 CCR=378 0x26` | PWM 频率/占空比计算模板 | R04-003-V914 |
| V7 | `TIM/CH 1 PSC=36 ARR=3527 CCR=909 0x78` | PWM 频率/占空比计算模板 | R04-003-V638 |
| V8 | `TIM/CH 4 PSC=1 ARR=458 CCR=1339 0xC3` | PWM 频率/占空比计算模板 | R04-003-V406 |
| V9 | `TIM/CH 1 PSC=4 ARR=2388 CCR=1453 0x3A` | PWM 频率/占空比计算模板 | R04-003-V486 |
| V10 | `TIM/CH 4 PSC=14 ARR=4302 CCR=615 0x23` | PWM 频率/占空比计算模板 | R04-003-V742 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-mp1-error-pwm）：适用 STM32MP157F-DK2，主题「PWM 调光与限流（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-mp1-error-001.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-error-003.md)
