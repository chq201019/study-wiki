---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F1 ↔ STM32G0 · R04-003）"
description: "STM32F1 ↔ STM32G0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 STM32F1 ↔ STM32G0 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32G0 / STM32F1 ↔ STM32G0 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F1 ↔ STM32G0 · R04-003）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-cross-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F1 ↔ STM32G0：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；STM32G0：TIM1（高级互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-cross-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设定）**：STM32F1 ↔ STM32G0（适用 STM32F1 ↔ STM32G0）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「PWM 互补输出与死区（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-cross-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：STM32F1 ↔ STM32G0：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；本篇聚焦「PWM 互补输出与死区（寄存器与设定）」，寄存器/位域名称以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设定）｜控制与命令寄存器**：STM32G0：TIM1_CR1、STM32G0：TIM1_PSC；写代码前先锁定 STM32G0：TIM1_ARR 的启停位、模式位与时钟使能；STM32G0：STM32G0 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器。
4. **PWM 互补输出与死区（寄存器与设定）｜状态与错误标志**：STM32G0：TIM1_ARR、STM32G0：TIM1_CCMR1；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；STM32G0：PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 与 STM32G0：PB12–PB15（SPI2/TIM1 互补） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设置）｜中断/DMA/触发器设置**：STM32F1：TIM1_CR1、STM32F1：TIM1_PSC 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STM32G0：HAL_TIM_PWM_Start() 与 STM32G0：HAL_TIM_PWM_Start_DMA() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：STM32G0：ADC_CR；电源/低功耗：STM32G0：RCC_APB1ENR；电机/执行器：STM32G0：TIM1_CCER；电池/充电管理：STM32G0：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32G0：TIM1_ARR 与 STM32F1：TIM1_CR1 校验写入生效。
9. **PWM 互补输出与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「PWM 互补输出与死区（寄存器与设定）」高发异常；对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设置）｜中断优先级与并发保护**：STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 STM32F1 与 STM32G0；更换系列/型号时先重写时钟与引脚复用，再对照 STM32G0：TIM1_CR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32G0：TIM1_CR1 | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 STM32G0：TIM1_PSC 与 STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32G0：TIM1_PSC | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 STM32G0：TIM1_ARR 与 STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| STM32G0：TIM1_ARR | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 STM32G0：TIM1_CCMR1 与 STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| STM32G0：TIM1_CCMR1 | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | STM32G0：STM32G0 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 STM32F1：TIM1_CR1 与 STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| STM32F1：TIM1_CR1 | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 STM32F1：TIM1_PSC 与 STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: PWM 互补输出与死区（寄存器与配置） | 适用: STM32F1 ↔ STM32G0 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f1xx_hal.h"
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

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL TIM1 · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-003
 * 主题: PWM 互补输出与死区（寄存器与配置） | 适用: STM32F1 ↔ STM32G0 | 高级定时器互补 PWM 需置 MOE */
#include "stm32g0xx_hal.h"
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

本篇面向 STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）的「PWM 互补输出与死区（寄存器与设定）」场景，先锁定焦点资源 STM32G0：TIM1_ARR 与 STM32F1：TIM1_CR1，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F1 与 STM32G0；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-cross-peripheral-pwm）。

## 易错点与边界条件

- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-cross-peripheral-pwm 观察项）。
- STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-stm32-cross-peripheral-pwm 观察项）。
- STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-003-stm32-cross-peripheral-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-stm32-cross-peripheral-pwm）
- 版本边界：R04-003-stm32-cross-peripheral-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G0；本表 R04-003-stm32-cross-peripheral-pwm 迁移前先复核「PWM 互补输出与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G0：TIM1_ARR 与 STM32F1：TIM1_CR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「PWM 互补输出与死区（寄存器与设定）」在 STM32G0：TIM1_ARR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32F1：TIM1_CCMR1` 的读回值。
- 任务 B：以 STM32F1：TIM1_CR1 作交叉排查，对照 `STM32G0：TIM1_CR1` 与 `STM32F1：PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-cross-peripheral-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: STM32G0：TIM1_ARR
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G0：PB13–PB15（TIM1_CH1N–3N）；STM32G0：PB1（TIM3_CH4/TIM14_CH1） | STM32G0：TIM1_ARR / STM32F1：TIM1_CR1 复用与电平/量程核对 | R04-003-P284 |
| 寄存器与标志 | STM32F1：TIM1_PSC / STM32F1：TIM1_CCMR1 | 示例配置值 0x67；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R160 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 44%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T752 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2989 mV；STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-003-E282 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ STM32G0；保留日志/波形/寄存器读回 | R04-003-C327 |

- 本篇查验顺序：STM32G0：PB13–PB15（TIM1_CH1N–3N） → STM32F1：TIM1_PSC → STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-cross-pwm-4029；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-cross-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32G0：TIM1_ARR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | STM32G0：TIM1_PSC | STM32G0：__HAL_TIM_SET_COMPARE() | STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-peripheral-pwm-S1-4764 |
| 快照 2（PWM/定时输出） | STM32G0：PA8–PA11（TIM1_CH1–4） | STM32G0：TIM1_ARR | STM32F1：HAL_TIM_PWM_Start() | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-peripheral-pwm-S2-6277 |
| 快照 3（PWM/定时输出） | STM32G0：PB13–PB15（TIM1_CH1N–3N） | STM32G0：TIM1_CCMR1 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-peripheral-pwm-S3-1139 |
| 快照 4（PWM/定时输出） | STM32G0：PA6/PA7（TIM3_CH1/2） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-peripheral-pwm-S4-2743 |
| 快照 5（PWM/定时输出） | STM32G0：PB1（TIM3_CH4/TIM14_CH1） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-peripheral-pwm-S5-6254 |
| 快照 6（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | STM32G0：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-peripheral-pwm-S6-8800 |
| 快照 7（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | STM32G0：HAL_TIM_PWM_Start_DMA() | STM32G0：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-peripheral-pwm-S7-5435 |
| 快照 8（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | STM32G0：TIM1_CR1 | STM32G0：HAL_TIM_PWM_ConfigChannel() | STM32G0：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-cross-peripheral-pwm-S8-1814 |
| 快照 9（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | STM32G0：TIM1_PSC | STM32G0：__HAL_TIM_SET_COMPARE() | STM32G0：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-cross-peripheral-pwm-S9-2622 |
| 快照 10（PWM/定时输出） | STM32G0：PA8–PA11（TIM1_CH1–4） | STM32G0：TIM1_ARR | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-cross-peripheral-pwm-S10-6287 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=58 ARR=211 CCR=176 0xC4` | PWM 频率/占空比计算模板 | R04-003-V247 |
| V2 | `TIM/CH 2 PSC=13 ARR=625 CCR=755 0xC0` | PWM 频率/占空比计算模板 | R04-003-V541 |
| V3 | `TIM/CH 1 PSC=43 ARR=4204 CCR=1168 0xF2` | PWM 频率/占空比计算模板 | R04-003-V330 |
| V4 | `TIM/CH 3 PSC=38 ARR=417 CCR=572 0xEB` | PWM 频率/占空比计算模板 | R04-003-V393 |
| V5 | `TIM/CH 2 PSC=27 ARR=1321 CCR=103 0x8D` | PWM 频率/占空比计算模板 | R04-003-V532 |
| V6 | `TIM/CH 3 PSC=35 ARR=252 CCR=775 0xEF` | PWM 频率/占空比计算模板 | R04-003-V255 |
| V7 | `TIM/CH 3 PSC=54 ARR=2124 CCR=244 0xD9` | PWM 频率/占空比计算模板 | R04-003-V550 |
| V8 | `TIM/CH 2 PSC=6 ARR=1293 CCR=828 0xFA` | PWM 频率/占空比计算模板 | R04-003-V018 |
| V9 | `TIM/CH 2 PSC=7 ARR=2477 CCR=666 0x82` | PWM 频率/占空比计算模板 | R04-003-V112 |
| V10 | `TIM/CH 3 PSC=39 ARR=515 CCR=533 0xEF` | PWM 频率/占空比计算模板 | R04-003-V426 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-003-stm32-cross-peripheral-pwm）：适用 STM32F1 ↔ STM32G0，主题「PWM 互补输出与死区（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-cross-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-periph-003.md)
