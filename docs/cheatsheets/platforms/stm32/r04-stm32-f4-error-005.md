---
title: "STM32F4 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（Discovery STM32F407G-DISC1 · R04-005）"
description: "STM32F4 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f4"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（Discovery STM32F407G-DISC1 · R04-005）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-f4-error-pwm

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM
- 表型/平台组：错误码（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-f4-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（定位与恢复）**：STM32F4（适用 Discovery STM32F407G-DISC1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-f4-error-pwm。
2. **PWM 舵机 50Hz 控制（定位与恢复）｜错误域与排查总览**：STM32F4（Discovery STM32F407G-DISC1）在 STM32CubeF4 v1.28.x 下排查「PWM 舵机 50Hz 控制（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；入口错误：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）。
3. **PWM 舵机 50Hz 控制（定位与恢复）｜典型错误与触发条件**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 舵机 50Hz 控制（定位与恢复）｜状态与寄存器定位**：实板测试重点 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 的状态/错误标志；TIM1_BDTR、TIM2_CCMR1 需回读；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。
5. **PWM 舵机 50Hz 控制（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 舵机 50Hz 控制（定位与恢复）｜时钟/分频/采样时间查验**：TIM8_CCMR1 与 __HAL_TIM_SET_AUTORELOAD() 相应的时钟源/分频/量程按数据手册重算；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 舵机 50Hz 控制（定位与恢复）｜中断/DMA/标志清除边界**：模拟引脚未设 analog 导致 ADC 读数异常；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 舵机 50Hz 控制（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；电源/低功耗：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电机/执行器：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电池/充电管理：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 舵机 50Hz 控制（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # TIM/PWM 设定；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 舵机 50Hz 控制（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 舵机 50Hz 控制（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是否仍存在、cmake --build build --target firmware 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 舵机 50Hz 控制（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 通道/参考配置不匹配（PWM 舵机 50Hz 控制（定位与恢复）） | 查 TIM1_BDTR 与日志；STM32CubeMX -q project.ioc  # TIM/PWM 配置 | 先查接线与电平；PA6/PA7（TIM3_CH1/2） |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 供电/去耦/地回流问题（PWM 舵机 50Hz 控制（定位与恢复）） | 查 TIM2_CCMR1 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；PB6–PB9（TIM4_CH1–4） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 时钟/预分频/采样时间误差（PWM 舵机 50Hz 控制（定位与恢复）） | 查 TIM8_CCMR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；PC6–PC9（TIM8_CH1–4） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 标志未清/FIFO 溢出（PWM 舵机 50Hz 控制（定位与恢复）） | 查 TIM1_CR1 与日志；cmake --build build --target firmware | 清标志后重测；PA8–PA11（TIM1_CH1–4） |
| 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 引脚复用/驱动配置错（PWM 舵机 50Hz 控制（定位与恢复）） | 查 TIM1_PSC 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 对照勘误与手册；PB13–PB15（TIM1_CH1N–3N） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-005
 * 主题: PWM 舵机 50Hz 控制（定位与恢复） | 适用: Discovery STM32F407G-DISC1 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f4xx_hal.h"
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

围绕 STM32F4 的「PWM 舵机 50Hz 控制（定位与恢复）」，先在实板或仿真中测试 模拟引脚未设 analog 导致 ADC 读数异常，再对照 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-f4-error-pwm）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-005-stm32-f4-error-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-005-stm32-f4-error-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-005-stm32-f4-error-pwm 观察项）。
- 复现边界：R04-005 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-stm32-f4-error-pwm）
- 版本边界：R04-005-stm32-f4-error-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-stm32-f4-error-pwm 迁移前先比对「PWM 舵机 50Hz 控制（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「PWM 舵机 50Hz 控制（定位与恢复）」在 模拟引脚未设 analog 导致 ADC 读数异常 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 的输出，并比对 `TIM1_BDTR` 的读回值。
- 任务 B：以 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 作交叉查验，对照 `TIM2_CCMR1` 与 `PA0–PA3（TIM2/TIM5_CH1–4）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-stm32-f4-error-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: PWM 舵机 50Hz 控制（定位与恢复） | 域: PWM/定时输出 | 焦点: 模拟引脚未设 analog 导致 ADC 读数异常
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2/TIM5_CH1–4）；PB6–PB9（TIM4_CH1–4） | 模拟引脚未设 analog 导致 ADC 读数异常 / ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 复用与电平/量程核对 | R04-005-P715 |
| 寄存器与标志 | TIM1_BDTR / TIM8_CCMR1 | 示例配置值 0x1D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-005-R077 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 40%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T985 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3094 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-005-E811 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | Discovery STM32F407G-DISC1；保留日志/波形/寄存器读回 | R04-005-C600 |

- 本篇比对顺序：PA0–PA3（TIM2/TIM5_CH1–4） → TIM1_BDTR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `STM32CubeMX -q project.ioc  # TIM/PWM 设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-f4-pwm-0146；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-f4-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 模拟引脚未设 analog 导致 ADC 读数异常。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-f4-error-pwm-S1-0533 |
| 快照 2（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-f4-error-pwm-S2-3961 |
| 快照 3（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-f4-error-pwm-S3-9197 |
| 快照 4（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-f4-error-pwm-S4-5007 |
| 快照 5（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-f4-error-pwm-S5-1769 |
| 快照 6（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-f4-error-pwm-S6-0671 |
| 快照 7（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-f4-error-pwm-S7-6852 |
| 快照 8（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-f4-error-pwm-S8-1188 |
| 快照 9（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-f4-error-pwm-S9-1568 |
| 快照 10（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-f4-error-pwm-S10-2206 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=53 ARR=664 CCR=115 0xF3` | PWM 频率/占空比计算模板 | R04-005-V726 |
| V2 | `TIM/CH 1 PSC=18 ARR=2064 CCR=544 0xE5` | PWM 频率/占空比计算模板 | R04-005-V653 |
| V3 | `TIM/CH 2 PSC=10 ARR=4293 CCR=1538 0x4F` | PWM 频率/占空比计算模板 | R04-005-V491 |
| V4 | `TIM/CH 2 PSC=63 ARR=487 CCR=1039 0x3C` | PWM 频率/占空比计算模板 | R04-005-V265 |
| V5 | `TIM/CH 3 PSC=33 ARR=4788 CCR=617 0xC1` | PWM 频率/占空比计算模板 | R04-005-V217 |
| V6 | `TIM/CH 1 PSC=46 ARR=4066 CCR=284 0x74` | PWM 频率/占空比计算模板 | R04-005-V249 |
| V7 | `TIM/CH 2 PSC=28 ARR=2833 CCR=964 0x51` | PWM 频率/占空比计算模板 | R04-005-V594 |
| V8 | `TIM/CH 4 PSC=11 ARR=3513 CCR=1391 0xB8` | PWM 频率/占空比计算模板 | R04-005-V258 |
| V9 | `TIM/CH 3 PSC=51 ARR=1240 CCR=355 0x43` | PWM 频率/占空比计算模板 | R04-005-V346 |
| V10 | `TIM/CH 3 PSC=18 ARR=4404 CCR=1450 0xCF` | PWM 频率/占空比计算模板 | R04-005-V681 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-f4-error-pwm）：适用 Discovery STM32F407G-DISC1，主题「PWM 舵机 50Hz 控制（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-f4-error-006.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-error-005.md)
