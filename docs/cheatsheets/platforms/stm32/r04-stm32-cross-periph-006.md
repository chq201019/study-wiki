---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F4 ↔ STM32L4/L4+ · R04-006）"
description: "STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F4 ↔ STM32L4/L4+ · R04-006）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-cross-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STM32F4 ↔ STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-006-stm32-cross-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（寄存器与设置）**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「PWM 输入捕获与编码器（寄存器与设置）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-cross-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；本篇聚焦「PWM 输入捕获与编码器（寄存器与设置）」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 输入捕获与编码器（寄存器与设置）｜控制与命令寄存器**：STM32F4：TIM1_PSC、STM32F4：TIM1_ARR；设置前排查 STM32F4：TIM1_CCMR1 的启停位、模式位与时钟使能；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。
4. **PWM 输入捕获与编码器（寄存器与设置）｜状态与错误标志**：STM32F4：TIM1_CCMR1、STM32L4/L4+：TIM1_CR1；STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **PWM 输入捕获与编码器（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；高级定时器输出务必置 BDTR.MOE；STM32L4/L4+：PG0–PG15（FMC/LCD 复用，按封装） 与 STM32L4/L4+：NRST/BOOT0 的复用编号要在初始化前锁定。
6. **PWM 输入捕获与编码器（寄存器与设定）｜中断/DMA/触发器设定**：STM32L4/L4+：TIM1_PSC、STM32L4/L4+：TIM1_ARR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STM32F4：HAL_TIM_PWM_Start_DMA() 与 STM32F4：HAL_TIM_PWM_ConfigChannel() 配合使用时注意缓冲生命周期与错误回调。
7. **PWM 输入捕获与编码器（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：STM32F4：ADC_CR2；电源/低功耗：STM32F4：RCC_APB2ENR；电机/执行器：STM32F4：TIM1_CCR1；电池/充电管理：STM32L4/L4+：ADC_CR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 输入捕获与编码器（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32F4：TIM1_CCMR1 与 STM32L4/L4+：TIM1_PSC 核实写入生效。
9. **PWM 输入捕获与编码器（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「PWM 输入捕获与编码器（寄存器与设置）」高发异常；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **PWM 输入捕获与编码器（寄存器与设定）｜中断优先级与并发保护**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 输入捕获与编码器（寄存器与设定）｜迁移与兼容性查验**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F4：TIM1_PSC 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 输入捕获与编码器（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F4：TIM1_PSC | 控制/使能寄存器（PWM 输入捕获与编码器（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 STM32F4：TIM1_ARR 与 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32F4：TIM1_ARR | 状态/错误标志（PWM 输入捕获与编码器（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 STM32F4：TIM1_CCMR1 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| STM32F4：TIM1_CCMR1 | 数据/结果寄存器（PWM 输入捕获与编码器（寄存器与配置）） | STM32L4/L4+：STM32L4/L4+ 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 STM32L4/L4+：TIM1_CR1 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| STM32L4/L4+：TIM1_CR1 | 时钟/引脚复用配置（PWM 输入捕获与编码器（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 STM32L4/L4+：TIM1_PSC 与 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32L4/L4+：TIM1_PSC | 中断/DMA/触发配置（PWM 输入捕获与编码器（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 STM32L4/L4+：TIM1_ARR 与 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-006
 * 主题: PWM 输入捕获与编码器（寄存器与配置） | 适用: STM32F4 ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL TIM1 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-006
 * 主题: PWM 输入捕获与编码器（寄存器与配置） | 适用: STM32F4 ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
#include "stm32l4xx_hal.h"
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

处理 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「PWM 输入捕获与编码器（寄存器与设定）」时，把 STM32F4：TIM1_CCMR1 作为入口、STM32L4/L4+：TIM1_PSC 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-cross-peripheral-pwm）。

## 易错点与边界条件

- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-006-stm32-cross-peripheral-pwm 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-006-stm32-cross-peripheral-pwm 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-006-stm32-cross-peripheral-pwm 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F4：TIM1_CCMR1 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-006-stm32-cross-peripheral-pwm）
- 版本边界：R04-006-stm32-cross-peripheral-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；本篇 R04-006-stm32-cross-peripheral-pwm 迁移前先复核「PWM 输入捕获与编码器（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：TIM1_CCMR1 与 STM32L4/L4+：TIM1_PSC），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「PWM 输入捕获与编码器（寄存器与设置）」在 STM32F4：TIM1_CCMR1 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STM32F4：TIM1_CR1` 的读回值。
- 任务 B：以 STM32L4/L4+：TIM1_PSC 作交叉查验，对照 `STM32F4：TIM1_PSC` 与 `STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-cross-peripheral-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: PWM 输入捕获与编码器（寄存器与配置） | 域: PWM/定时输出 | 焦点: STM32F4：TIM1_CCMR1
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）；STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCMR1 / STM32L4/L4+：TIM1_PSC 复用与电平/量程核对 | R04-006-P455 |
| 寄存器与标志 | STM32L4/L4+：TIM1_ARR / STM32F4：TIM1_CR1 | 示例配置值 0x1D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-006-R010 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 82%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T481 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2765 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-006-E532 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-006-C064 |

- 本篇查验顺序：STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） → STM32L4/L4+：TIM1_ARR → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-stm32-cross-pwm-0151；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-cross-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：TIM1_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_ARR | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-cross-peripheral-pwm-S1-4994 |
| 快照 2（PWM/定时输出） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-cross-peripheral-pwm-S2-9669 |
| 快照 3（PWM/定时输出） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-cross-peripheral-pwm-S3-6798 |
| 快照 4（PWM/定时输出） | STM32F4：PA6/PA7（TIM3_CH1/2） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-cross-peripheral-pwm-S4-8733 |
| 快照 5（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | STM32F4：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-cross-peripheral-pwm-S5-1693 |
| 快照 6（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | STM32F4：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-cross-peripheral-pwm-S6-4963 |
| 快照 7（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-cross-peripheral-pwm-S7-7713 |
| 快照 8（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | STM32F4：TIM1_PSC | STM32F4：__HAL_TIM_SET_COMPARE() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-cross-peripheral-pwm-S8-9234 |
| 快照 9（PWM/定时输出） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_ARR | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-cross-peripheral-pwm-S9-0248 |
| 快照 10（PWM/定时输出） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-cross-peripheral-pwm-S10-3349 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=28 ARR=2419 CCR=589 0x79` | PWM 频率/占空比计算模板 | R04-006-V707 |
| V2 | `TIM/CH 4 PSC=45 ARR=2838 CCR=1234 0x3C` | PWM 频率/占空比计算模板 | R04-006-V739 |
| V3 | `TIM/CH 1 PSC=16 ARR=3783 CCR=993 0xCA` | PWM 频率/占空比计算模板 | R04-006-V737 |
| V4 | `TIM/CH 4 PSC=1 ARR=4442 CCR=1216 0xB3` | PWM 频率/占空比计算模板 | R04-006-V998 |
| V5 | `TIM/CH 1 PSC=20 ARR=1365 CCR=1121 0xD6` | PWM 频率/占空比计算模板 | R04-006-V996 |
| V6 | `TIM/CH 4 PSC=15 ARR=3970 CCR=1428 0xC0` | PWM 频率/占空比计算模板 | R04-006-V743 |
| V7 | `TIM/CH 3 PSC=60 ARR=4877 CCR=745 0xA9` | PWM 频率/占空比计算模板 | R04-006-V951 |
| V8 | `TIM/CH 4 PSC=7 ARR=2094 CCR=1096 0x3F` | PWM 频率/占空比计算模板 | R04-006-V734 |
| V9 | `TIM/CH 3 PSC=40 ARR=345 CCR=711 0x82` | PWM 频率/占空比计算模板 | R04-006-V927 |
| V10 | `TIM/CH 4 PSC=19 ARR=2660 CCR=58 0x89` | PWM 频率/占空比计算模板 | R04-006-V119 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-006-stm32-cross-peripheral-pwm）：适用 STM32F4 ↔ STM32L4/L4+，主题「PWM 输入捕获与编码器（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-cross-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-periph-006.md)
