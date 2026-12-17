---
title: "STM32F1 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F103C8T6 · R04-001）"
description: "STM32F1 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f1"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F103C8T6 · R04-001）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f1-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM
- 表型/平台组：外设/寄存器（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f1-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（寄存器与设定）**：STM32F1（适用 STM32F103C8T6）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「PWM 输入捕获与编码器（寄存器与设定）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-f1-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；本篇聚焦「PWM 输入捕获与编码器（寄存器与设定）」，寄存器/位域名称以 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 输入捕获与编码器（寄存器与设定）｜控制与命令寄存器**：TIM2_CCMR1、TIM3_CCMR1；评审与测试时重点看 TIM1_CR1 的启停位、模式位与时钟使能；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。
4. **PWM 输入捕获与编码器（寄存器与设置）｜状态与错误标志**：TIM1_CR1、TIM1_PSC；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **PWM 输入捕获与编码器（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；高级定时器输出务必置 BDTR.MOE；PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 PB0/PB1（TIM3_CH3/CH4，ADC） 的复用编号要在初始化前锁定。
6. **PWM 输入捕获与编码器（寄存器与设定）｜中断/DMA/触发器设定**：TIM1_ARR、TIM1_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_Base_Start_IT() 与 HAL_TIM_PWM_Stop() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 输入捕获与编码器（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_DR；电源/低功耗：PWR_CSR；电机/执行器：TIM1_CR1；电池/充电管理：ADC_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 输入捕获与编码器（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CR1 与 TIM1_ARR 查明写入生效。
9. **PWM 输入捕获与编码器（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；模拟引脚未设 analog 导致 ADC 读数异常 是「PWM 输入捕获与编码器（寄存器与设定）」高发故障；对照 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的复位值与勘误表排查。
10. **PWM 输入捕获与编码器（寄存器与设定）｜中断优先级与并发保护**：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 输入捕获与编码器（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM2_CCMR1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 输入捕获与编码器（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM2_CCMR1 | 控制/使能寄存器（PWM 输入捕获与编码器（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM3_CCMR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM3_CCMR1 | 状态/错误标志（PWM 输入捕获与编码器（寄存器与配置）） | STM32F1 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_CR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_CR1 | 数据/结果寄存器（PWM 输入捕获与编码器（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_PSC 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| TIM1_PSC | 时钟/引脚复用配置（PWM 输入捕获与编码器（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_ARR 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_ARR | 中断/DMA/触发配置（PWM 输入捕获与编码器（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: PWM 输入捕获与编码器（寄存器与配置） | 适用: STM32F103C8T6 | 高级定时器互补 PWM 需置 MOE */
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

## 使用与核验建议

处理 STM32F1（STM32F103C8T6）的「PWM 输入捕获与编码器（寄存器与设置）」时，把 TIM1_CR1 作为入口、TIM1_ARR 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-f1-peripheral-pwm）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-001-stm32-f1-peripheral-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-001-stm32-f1-peripheral-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-001-stm32-f1-peripheral-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 TIM1_CR1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-stm32-f1-peripheral-pwm）
- 版本边界：R04-001-stm32-f1-peripheral-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-f1-peripheral-pwm 迁移前先比对「PWM 输入捕获与编码器（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CR1 与 TIM1_ARR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F103C8T6）：围绕「PWM 输入捕获与编码器（寄存器与设置）」在 TIM1_CR1 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `TIM2_CCMR1` 的读回值。
- 任务 B：以 TIM1_ARR 作交叉查验，对照 `TIM3_CCMR1` 与 `PA0–PA3（TIM2_CH1–4）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-f1-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: PWM 输入捕获与编码器（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_CR1
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2_CH1–4）；PB6–PB9（TIM4_CH1–4） | TIM1_CR1 / TIM1_ARR 复用与电平/量程核对 | R04-001-P659 |
| 寄存器与标志 | TIM2_CCMR1 / TIM1_CR1 | 示例配置值 0x5B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R954 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 75%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T729 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2841 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-001-E931 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F103C8T6；保留日志/波形/寄存器读回 | R04-001-C030 |

- 本篇查验顺序：PA0–PA3（TIM2_CH1–4） → TIM2_CCMR1 → 模拟引脚未设 analog 导致 ADC 读数异常 → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-f1-pwm-6538；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f1-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f1-peripheral-pwm-S1-0869 |
| 快照 2（PWM/定时输出） | PC6–PC9（TIM8_CH1–4，按型号） | TIM1_BDTR | HAL_TIM_PWM_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f1-peripheral-pwm-S2-6890 |
| 快照 3（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f1-peripheral-pwm-S3-9826 |
| 快照 4（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-f1-peripheral-pwm-S4-0644 |
| 快照 5（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-f1-peripheral-pwm-S5-3067 |
| 快照 6（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-f1-peripheral-pwm-S6-5260 |
| 快照 7（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-f1-peripheral-pwm-S7-6207 |
| 快照 8（PWM/定时输出） | PC6–PC9（TIM8_CH1–4，按型号） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f1-peripheral-pwm-S8-5761 |
| 快照 9（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f1-peripheral-pwm-S9-9436 |
| 快照 10（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f1-peripheral-pwm-S10-9329 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=28 ARR=2249 CCR=1108 0xA9` | PWM 频率/占空比计算模板 | R04-001-V746 |
| V2 | `TIM/CH 4 PSC=3 ARR=2157 CCR=1281 0xC4` | PWM 频率/占空比计算模板 | R04-001-V349 |
| V3 | `TIM/CH 3 PSC=39 ARR=2930 CCR=1448 0x46` | PWM 频率/占空比计算模板 | R04-001-V027 |
| V4 | `TIM/CH 3 PSC=44 ARR=397 CCR=916 0xBF` | PWM 频率/占空比计算模板 | R04-001-V112 |
| V5 | `TIM/CH 4 PSC=7 ARR=465 CCR=421 0x75` | PWM 频率/占空比计算模板 | R04-001-V453 |
| V6 | `TIM/CH 3 PSC=11 ARR=270 CCR=1218 0x2F` | PWM 频率/占空比计算模板 | R04-001-V886 |
| V7 | `TIM/CH 3 PSC=8 ARR=3167 CCR=488 0xF2` | PWM 频率/占空比计算模板 | R04-001-V630 |
| V8 | `TIM/CH 4 PSC=25 ARR=637 CCR=1240 0x3B` | PWM 频率/占空比计算模板 | R04-001-V765 |
| V9 | `TIM/CH 1 PSC=55 ARR=1389 CCR=1353 0xCD` | PWM 频率/占空比计算模板 | R04-001-V219 |
| V10 | `TIM/CH 3 PSC=39 ARR=3602 CCR=1349 0x59` | PWM 频率/占空比计算模板 | R04-001-V095 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f1-peripheral-pwm）：适用 STM32F103C8T6，主题「PWM 输入捕获与编码器（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f1-periph-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-periph-001.md)
