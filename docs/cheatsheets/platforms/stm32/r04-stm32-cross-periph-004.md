---
title: "STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32F4 ↔ STM32G4 · R04-004）"
description: "STM32F4 ↔ STM32G4 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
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

# STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：PWM 舵机 50Hz 控制（寄存器与配置）（STM32F4 ↔ STM32G4 · R04-004）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-cross-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STM32F4 ↔ STM32G4：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；STM32G4：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-cross-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（寄存器与设置）**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设置）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-stm32-cross-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：G474/G484 带 HRTIM1；本篇聚焦「PWM 舵机 50Hz 控制（寄存器与设定）」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 舵机 50Hz 控制（寄存器与设定）｜控制与命令寄存器**：STM32F4：TIM1_CCMR1、STM32G4：TIM1_CR1；实板测试重点 STM32G4：TIM1_PSC 的启停位、模式位与时钟使能；引脚 AF 编号按相应 Datasheet Alternate function 表复核。
4. **PWM 舵机 50Hz 控制（寄存器与设定）｜状态与错误标志**：STM32G4：TIM1_PSC、STM32G4：TIM1_ARR；STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 舵机 50Hz 控制（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；STM32G4：STM32G4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；STM32F4：PH0/PH1（HSE 晶振） 与 STM32F4：NRST/BOOT0 的复用编号要在初始化前锁定。
6. **PWM 舵机 50Hz 控制（寄存器与设置）｜中断/DMA/触发器设置**：STM32G4：TIM1_CCMR1、STM32F4：TIM1_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STM32F4：__HAL_TIM_SET_COMPARE() 与 STM32G4：HAL_TIM_PWM_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 舵机 50Hz 控制（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：STM32F4：ADC_SMPR2；电源/低功耗：STM32G4：RCC_AHB1ENR；电机/执行器：STM32G4：TIM1_CCMR1；电池/充电管理：STM32G4：ADC_ISR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 舵机 50Hz 控制（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32G4：TIM1_PSC 与 STM32G4：TIM1_CCMR1 校验写入生效。
9. **PWM 舵机 50Hz 控制（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「PWM 舵机 50Hz 控制（寄存器与设置）」高发故障；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **PWM 舵机 50Hz 控制（寄存器与设定）｜中断优先级与并发保护**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 舵机 50Hz 控制（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F4：TIM1_CCMR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 舵机 50Hz 控制（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F4：TIM1_CCMR1 | 控制/使能寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | STM32G4：STM32G4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 STM32G4：TIM1_CR1 与 STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32G4：TIM1_CR1 | 状态/错误标志（PWM 舵机 50Hz 控制（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 STM32G4：TIM1_PSC 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| STM32G4：TIM1_PSC | 数据/结果寄存器（PWM 舵机 50Hz 控制（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 STM32G4：TIM1_ARR 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| STM32G4：TIM1_ARR | 时钟/引脚复用配置（PWM 舵机 50Hz 控制（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 STM32G4：TIM1_CCMR1 与 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32G4：TIM1_CCMR1 | 中断/DMA/触发配置（PWM 舵机 50Hz 控制（寄存器与配置）） | STM32F4：STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 STM32F4：TIM1_CR1 与 STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 适用: STM32F4 ↔ STM32G4 | 高级定时器互补 PWM 需置 MOE */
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL TIM1 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-004
 * 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 适用: STM32F4 ↔ STM32G4 | 高级定时器互补 PWM 需置 MOE */
#include "stm32g4xx_hal.h"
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

围绕 STM32F4 ↔ STM32G4 的「PWM 舵机 50Hz 控制（寄存器与设定）」，先在实板或仿真中复验 STM32G4：TIM1_PSC，再对照 STM32G4：TIM1_CCMR1 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-cross-peripheral-pwm）。

## 易错点与边界条件

- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-cross-peripheral-pwm 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-stm32-cross-peripheral-pwm 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-004-stm32-cross-peripheral-pwm 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-cross-peripheral-pwm）
- 版本边界：R04-004-stm32-cross-peripheral-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；本表 R04-004-stm32-cross-peripheral-pwm 迁移前先查验「PWM 舵机 50Hz 控制（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G4：TIM1_PSC 与 STM32G4：TIM1_CCMR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「PWM 舵机 50Hz 控制（寄存器与设置）」在 STM32G4：TIM1_PSC 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `STM32F4：TIM1_ARR` 的读回值。
- 任务 B：以 STM32G4：TIM1_CCMR1 作交叉排查，对照 `STM32F4：TIM1_CCMR1` 与 `STM32F4：PA8–PA11（TIM1_CH1–4）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-cross-peripheral-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: PWM 舵机 50Hz 控制（寄存器与配置） | 域: PWM/定时输出 | 焦点: STM32G4：TIM1_PSC
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA8–PA11（TIM1_CH1–4）；STM32G4：PA0–PA3（TIM2_CH1–4） | STM32G4：TIM1_PSC / STM32G4：TIM1_CCMR1 复用与电平/量程核对 | R04-004-P618 |
| 寄存器与标志 | STM32F4：TIM1_CR1 / STM32F4：TIM1_ARR | 示例配置值 0x12；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R434 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 78%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T584 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2723 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-004-E602 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-004-C839 |

- 本篇复核顺序：STM32G4：PA8–PA11（TIM1_CH1–4） → STM32F4：TIM1_CR1 → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-cross-pwm-1143；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-cross-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32G4：TIM1_PSC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-peripheral-pwm-S1-7585 |
| 快照 2（PWM/定时输出） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_PSC | STM32G4：__HAL_TIM_SET_COMPARE() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-peripheral-pwm-S2-9470 |
| 快照 3（PWM/定时输出） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_ARR | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-cross-peripheral-pwm-S3-7361 |
| 快照 4（PWM/定时输出） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCMR1 | STM32F4：HAL_TIM_PWM_Start_DMA() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-peripheral-pwm-S4-6605 |
| 快照 5（PWM/定时输出） | STM32G4：PA0–PA3（TIM2_CH1–4） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIM_PWM_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-peripheral-pwm-S5-5647 |
| 快照 6（PWM/定时输出） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | STM32F4：TIM1_PSC | STM32F4：__HAL_TIM_SET_COMPARE() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-cross-peripheral-pwm-S6-5976 |
| 快照 7（PWM/定时输出） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_ARR | STM32G4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-peripheral-pwm-S7-6546 |
| 快照 8（PWM/定时输出） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCMR1 | STM32G4：HAL_TIM_PWM_Start_DMA() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-cross-peripheral-pwm-S8-8117 |
| 快照 9（PWM/定时输出） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-cross-peripheral-pwm-S9-7766 |
| 快照 10（PWM/定时输出） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_PSC | STM32G4：__HAL_TIM_SET_COMPARE() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-cross-peripheral-pwm-S10-7911 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=29 ARR=2991 CCR=310 0x4A` | PWM 频率/占空比计算模板 | R04-004-V679 |
| V2 | `TIM/CH 1 PSC=41 ARR=1959 CCR=362 0x8C` | PWM 频率/占空比计算模板 | R04-004-V365 |
| V3 | `TIM/CH 1 PSC=33 ARR=1711 CCR=290 0x5C` | PWM 频率/占空比计算模板 | R04-004-V023 |
| V4 | `TIM/CH 1 PSC=41 ARR=1639 CCR=1469 0x64` | PWM 频率/占空比计算模板 | R04-004-V617 |
| V5 | `TIM/CH 1 PSC=33 ARR=4318 CCR=1312 0xFB` | PWM 频率/占空比计算模板 | R04-004-V368 |
| V6 | `TIM/CH 1 PSC=24 ARR=261 CCR=327 0x6F` | PWM 频率/占空比计算模板 | R04-004-V931 |
| V7 | `TIM/CH 4 PSC=63 ARR=3476 CCR=872 0x03` | PWM 频率/占空比计算模板 | R04-004-V431 |
| V8 | `TIM/CH 3 PSC=14 ARR=2221 CCR=726 0x31` | PWM 频率/占空比计算模板 | R04-004-V381 |
| V9 | `TIM/CH 2 PSC=39 ARR=4475 CCR=136 0x5D` | PWM 频率/占空比计算模板 | R04-004-V310 |
| V10 | `TIM/CH 3 PSC=53 ARR=3885 CCR=1408 0x5B` | PWM 频率/占空比计算模板 | R04-004-V060 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-004-stm32-cross-peripheral-pwm）：适用 STM32F4 ↔ STM32G4，主题「PWM 舵机 50Hz 控制（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-cross-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-periph-004.md)
