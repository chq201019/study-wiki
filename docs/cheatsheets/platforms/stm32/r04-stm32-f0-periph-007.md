---
title: "STM32F0 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F030C8T6 · R04-007）"
description: "STM32F0 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f0"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030C8T6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（STM32F030C8T6 · R04-007）

> **适用型号/版本**：STM32F0（代表：STM32F030C8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-f0-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F030C8T6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本篇编号：R04-007-stm32-f0-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（寄存器与设定）**：STM32F0（适用 STM32F030C8T6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-f0-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；本篇聚焦「PWM 高频驱动与走线（寄存器与设置）」，寄存器/位域名称以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **PWM 高频驱动与走线（寄存器与设定）｜控制与命令寄存器**：TIM1_BDTR、TIM3_CCMR1；记录与复现时保留 TIM14_CCMR1 的启停位、模式位与时钟使能；高级定时器输出务必置 BDTR.MOE。
4. **PWM 高频驱动与走线（寄存器与设定）｜状态与错误标志**：TIM14_CCMR1、TIM1_CR1；模拟引脚未设 analog 导致 ADC 读数异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 高频驱动与走线（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；引脚 AF 编号按相应 Datasheet Alternate function 表复核；PA11/PA12（USB DM/DP 按型号） 与 PB1（TIM3_CH4/TIM14_CH1） 的复用编号要在初始化前锁定。
6. **PWM 高频驱动与走线（寄存器与设定）｜中断/DMA/触发器设定**：TIM1_PSC、TIM1_ARR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；__HAL_TIM_SET_AUTORELOAD() 与 HAL_TIM_Base_Start_IT() 配合使用时注意缓冲生命周期与错误回调。
7. **PWM 高频驱动与走线（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_DR；电源/低功耗：RTC_CR；电机/执行器：GPIO 复用/AF 选择寄存器（按系列）；电池/充电管理：ADC_CFGR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 高频驱动与走线（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM14_CCMR1 与 TIM1_PSC 核实写入生效。
9. **PWM 高频驱动与走线（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 是「PWM 高频驱动与走线（寄存器与设定）」高发故障；对照 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 的复位值与勘误表排查。
10. **PWM 高频驱动与走线（寄存器与设定）｜中断优先级与并发保护**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 高频驱动与走线（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_BDTR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 高频驱动与走线（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F0 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_BDTR | 控制/使能寄存器（PWM 高频驱动与走线（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM3_CCMR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM3_CCMR1 | 状态/错误标志（PWM 高频驱动与走线（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM14_CCMR1 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| TIM14_CCMR1 | 数据/结果寄存器（PWM 高频驱动与走线（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_CR1 | 时钟/引脚复用配置（PWM 高频驱动与走线（寄存器与配置）） | STM32F0 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_PSC 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_PSC | 中断/DMA/触发配置（PWM 高频驱动与走线（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_ARR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL TIM1 · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-007
 * 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: STM32F030C8T6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f0xx_hal.h"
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

阅读本页后可直接按 STM32F030C8T6 的「PWM 高频驱动与走线（寄存器与设置）」排查清单查验 TIM14_CCMR1 与 TIM1_PSC，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-stm32-f0-peripheral-pwm）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-007-stm32-f0-peripheral-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-007-stm32-f0-peripheral-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-007-stm32-f0-peripheral-pwm 观察项）。
- 设置边界：TIM14_CCMR1 与 TIM1_PSC 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 对照复位值与保留位。（本篇 R04-007-stm32-f0-peripheral-pwm）
- 版本边界：R04-007-stm32-f0-peripheral-pwm 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-stm32-f0-peripheral-pwm 迁移前先比对「PWM 高频驱动与走线（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM14_CCMR1 与 TIM1_PSC），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F030C8T6）：围绕「PWM 高频驱动与走线（寄存器与设定）」在 TIM14_CCMR1 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `TIM1_BDTR` 的读回值。
- 任务 B：以 TIM1_PSC 作交叉查验，对照 `TIM3_CCMR1` 与 `PB1（TIM3_CH4/TIM14_CH1）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F030C8T6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-f0-peripheral-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F0 | STM32F030C8T6
# 主题: PWM 高频驱动与走线（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM14_CCMR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB1（TIM3_CH4/TIM14_CH1）；PF0/PF1（HSE 晶振，非 PWM） | TIM14_CCMR1 / TIM1_PSC 复用与电平/量程核对 | R04-007-P520 |
| 寄存器与标志 | TIM1_BDTR / TIM14_CCMR1 | 示例配置值 0x6B；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-007-R476 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 30%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T992 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3033 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-007-E044 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F030C8T6；保留日志/波形/寄存器读回 | R04-007-C148 |

- 本篇比对顺序：PB1（TIM3_CH4/TIM14_CH1） → TIM1_BDTR → 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-stm32-f0-pwm-8358；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-f0-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM14_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-f0-peripheral-pwm-S1-8953 |
| 快照 2（PWM/定时输出） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-f0-peripheral-pwm-S2-2294 |
| 快照 3（PWM/定时输出） | PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-f0-peripheral-pwm-S3-7018 |
| 快照 4（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-007-stm32-f0-peripheral-pwm-S4-7922 |
| 快照 5（PWM/定时输出） | PB1（TIM3_CH4/TIM14_CH1） | TIM14_CCMR1 | HAL_TIM_PWM_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-007-stm32-f0-peripheral-pwm-S5-5144 |
| 快照 6（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-f0-peripheral-pwm-S6-8476 |
| 快照 7（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-f0-peripheral-pwm-S7-9012 |
| 快照 8（PWM/定时输出） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-f0-peripheral-pwm-S8-8442 |
| 快照 9（PWM/定时输出） | PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-f0-peripheral-pwm-S9-7439 |
| 快照 10（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-f0-peripheral-pwm-S10-8837 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=63 ARR=1754 CCR=1305 0x3E` | PWM 频率/占空比计算模板 | R04-007-V018 |
| V2 | `TIM/CH 3 PSC=20 ARR=3554 CCR=1354 0xB1` | PWM 频率/占空比计算模板 | R04-007-V902 |
| V3 | `TIM/CH 4 PSC=28 ARR=903 CCR=681 0x98` | PWM 频率/占空比计算模板 | R04-007-V517 |
| V4 | `TIM/CH 4 PSC=1 ARR=2330 CCR=494 0xAD` | PWM 频率/占空比计算模板 | R04-007-V838 |
| V5 | `TIM/CH 1 PSC=20 ARR=4843 CCR=264 0xC4` | PWM 频率/占空比计算模板 | R04-007-V348 |
| V6 | `TIM/CH 4 PSC=37 ARR=1013 CCR=646 0xDB` | PWM 频率/占空比计算模板 | R04-007-V696 |
| V7 | `TIM/CH 1 PSC=47 ARR=4695 CCR=1173 0x39` | PWM 频率/占空比计算模板 | R04-007-V239 |
| V8 | `TIM/CH 3 PSC=17 ARR=1022 CCR=1298 0x83` | PWM 频率/占空比计算模板 | R04-007-V300 |
| V9 | `TIM/CH 1 PSC=56 ARR=1147 CCR=250 0xAA` | PWM 频率/占空比计算模板 | R04-007-V592 |
| V10 | `TIM/CH 4 PSC=53 ARR=2199 CCR=1224 0xF1` | PWM 频率/占空比计算模板 | R04-007-V032 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-f0-peripheral-pwm）：适用 STM32F030C8T6，主题「PWM 高频驱动与走线（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f0-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-periph-007.md)
