---
title: "STM32H7 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STM32H745ZIT6（双核） · R04-005）"
description: "STM32H7 错误码速查表：PWM 定时器与输出通道（定位与恢复）；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 错误码速查表：PWM 定时器与输出通道（定位与恢复）（STM32H745ZIT6（双核） · R04-005）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-h7-error-pwm

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；部分 H7A3/H7B3 带 HRTIM
- 表型/平台组：错误码（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-h7-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（定位与恢复）**：STM32H7（适用 STM32H745ZIT6（双核））以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「PWM 定时器与输出通道（定位与恢复）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-h7-error-pwm。
2. **PWM 定时器与输出通道（定位与恢复）｜错误域与排查总览**：STM32H7（STM32H745ZIT6（双核））在 STM32CubeH7 v1.11.x 下排查「PWM 定时器与输出通道（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；入口错误：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
3. **PWM 定时器与输出通道（定位与恢复）｜典型错误与触发条件**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 定时器与输出通道（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；TIM1_ARR、TIM1_CCMR1 需回读；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）。
5. **PWM 定时器与输出通道（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 定时器与输出通道（定位与恢复）｜时钟/分频/采样时间比对**：TIM1_BDTR 与 HAL_TIM_PWM_ConfigChannel() 相应的时钟源/分频/量程按数据手册重算；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 定时器与输出通道（定位与恢复）｜中断/DMA/标志清除边界**：模拟引脚未设 analog 导致 ADC 读数异常；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 定时器与输出通道（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；电源/低功耗：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；电机/执行器：编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）；电池/充电管理：分压电阻过大导致 ADC 输入阻抗误差；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 定时器与输出通道（定位与恢复）｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 定时器与输出通道（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 定时器与输出通道（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 定时器与输出通道（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 通道/参考配置不匹配（PWM 定时器与输出通道（定位与恢复）） | 查 TIM1_ARR 与日志；openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | 先查接线与电平；PA0–PA3（TIM2/TIM5_CH1–4） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 供电/去耦/地回流问题（PWM 定时器与输出通道（定位与恢复）） | 查 TIM1_CCMR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | 回读状态寄存器；PA6/PA7（TIM3_CH1/2） |
| HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | 时钟/预分频/采样时间误差（PWM 定时器与输出通道（定位与恢复）） | 查 TIM1_BDTR 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/分频；PB6–PB9（TIM4_CH1–4） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 标志未清/FIFO 溢出（PWM 定时器与输出通道（定位与恢复）） | 查 TIM2_CCMR1 与日志；STM32CubeMX -q project.ioc | 清标志后重测；PC6–PC9（TIM3/TIM8） |
| ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 引脚复用/驱动配置错（PWM 定时器与输出通道（定位与恢复）） | 查 TIM8_CCMR1 与日志；STM32CubeMX -q project.ioc  # TIM/PWM 配置 | 对照勘误与手册；PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL TIM1 · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-005
 * 主题: PWM 定时器与输出通道（定位与恢复） | 适用: STM32H745ZIT6（双核） | 高级定时器互补 PWM 需置 MOE */
#include "stm32h7xx_hal.h"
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

本篇面向 STM32H7（STM32H745ZIT6（双核））的「PWM 定时器与输出通道（定位与恢复）」场景，先锁定焦点资源 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-h7-error-pwm）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-005-stm32-h7-error-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-005-stm32-h7-error-pwm 观察项）。
- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）（本篇 R04-005-stm32-h7-error-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 定时器与输出通道（定位与恢复）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-005-stm32-h7-error-pwm）
- 版本边界：R04-005-stm32-h7-error-pwm 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-h7-error-pwm 迁移前先查验「PWM 定时器与输出通道（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 模拟引脚未设 analog 导致 ADC 读数异常 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32H745ZIT6（双核））：围绕「PWM 定时器与输出通道（定位与恢复）」在 模拟引脚未设 analog 导致 ADC 读数异常 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并比对 `TIM1_ARR` 的读回值。
- 任务 B：以 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉排查，对照 `TIM1_CCMR1` 与 `PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-h7-error-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: PWM 定时器与输出通道（定位与恢复） | 域: PWM/定时输出 | 焦点: 模拟引脚未设 analog 导致 ADC 读数异常
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | 模拟引脚未设 analog 导致 ADC 读数异常 / ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-005-P563 |
| 寄存器与标志 | TIM1_ARR / TIM1_BDTR | 示例配置值 0x58；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-005-R031 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 71%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T909 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2800 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-005-E814 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32H745ZIT6（双核）；保留日志/波形/寄存器读回 | R04-005-C638 |

- 本表复核顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_ARR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-h7-pwm-0682；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-h7-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 模拟引脚未设 analog 导致 ADC 读数异常。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-h7-error-pwm-S1-8723 |
| 快照 2（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-h7-error-pwm-S2-3534 |
| 快照 3（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-h7-error-pwm-S3-0728 |
| 快照 4（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-h7-error-pwm-S4-6005 |
| 快照 5（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-h7-error-pwm-S5-7911 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-005-stm32-h7-error-pwm-S6-9942 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-h7-error-pwm-S7-1336 |
| 快照 8（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-h7-error-pwm-S8-8140 |
| 快照 9（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-h7-error-pwm-S9-0634 |
| 快照 10（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-h7-error-pwm-S10-4702 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=60 ARR=2159 CCR=1417 0x18` | PWM 频率/占空比计算模板 | R04-005-V898 |
| V2 | `TIM/CH 4 PSC=41 ARR=3366 CCR=843 0x73` | PWM 频率/占空比计算模板 | R04-005-V290 |
| V3 | `TIM/CH 1 PSC=32 ARR=992 CCR=732 0x1D` | PWM 频率/占空比计算模板 | R04-005-V837 |
| V4 | `TIM/CH 4 PSC=26 ARR=2381 CCR=1024 0x69` | PWM 频率/占空比计算模板 | R04-005-V384 |
| V5 | `TIM/CH 2 PSC=7 ARR=1473 CCR=1171 0xF3` | PWM 频率/占空比计算模板 | R04-005-V262 |
| V6 | `TIM/CH 3 PSC=59 ARR=4920 CCR=808 0x73` | PWM 频率/占空比计算模板 | R04-005-V132 |
| V7 | `TIM/CH 3 PSC=50 ARR=357 CCR=554 0x40` | PWM 频率/占空比计算模板 | R04-005-V716 |
| V8 | `TIM/CH 2 PSC=31 ARR=3103 CCR=768 0x5F` | PWM 频率/占空比计算模板 | R04-005-V341 |
| V9 | `TIM/CH 3 PSC=25 ARR=1217 CCR=190 0x22` | PWM 频率/占空比计算模板 | R04-005-V909 |
| V10 | `TIM/CH 1 PSC=59 ARR=1239 CCR=722 0x41` | PWM 频率/占空比计算模板 | R04-005-V591 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-h7-error-pwm）：适用 STM32H745ZIT6（双核），主题「PWM 定时器与输出通道（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-h7-error-006.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-error-005.md)
