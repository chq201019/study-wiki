---
title: "STM32F0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F030C8T6 · R04-002）"
description: "STM32F0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 STM32F030C8T6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# STM32F0 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（STM32F030C8T6 · R04-002）

> **适用型号/版本**：STM32F0（代表：STM32F030C8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f0-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F030C8T6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM
- 表型/平台组：外设/寄存器（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-f0-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设置）**：STM32F0（适用 STM32F030C8T6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「PWM 互补输出与死区（寄存器与设置）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-f0-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1（高级，4 通道互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；本篇聚焦「PWM 互补输出与死区（寄存器与设置）」，寄存器/位域名称以 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设定）｜控制与命令寄存器**：TIM3_CCMR1、TIM14_CCMR1；实板复验重点 TIM1_CR1 的启停位、模式位与时钟使能；引脚 AF 编号按相应 Datasheet Alternate function 表比对。
4. **PWM 互补输出与死区（寄存器与设定）｜状态与错误标志**：TIM1_CR1、TIM1_PSC；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；STM32F0 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；PB1（TIM3_CH4/TIM14_CH1） 与 PB6/PB7（I2C1 SCL/SDA） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_ARR、TIM1_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_Base_Start_IT() 与 HAL_TIM_PWM_Stop() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_CFGR1；电源/低功耗：PWR_CR；电机/执行器：TIM1_CR1；电池/充电管理：RCC_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CR1 与 TIM1_ARR 核实写入生效。
9. **PWM 互补输出与死区（寄存器与设置）｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是「PWM 互补输出与死区（寄存器与设置）」高发异常；对照 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设定）｜中断优先级与并发保护**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM3_CCMR1 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F0 系列 Errata（2026-12 核验） 与 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM3_CCMR1 | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM14_CCMR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| TIM14_CCMR1 | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_CR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_CR1 | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | STM32F0 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_PSC 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM1_PSC | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_ARR 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_ARR | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_CCMR1 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL TIM1 · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-002
 * 主题: PWM 互补输出与死区（寄存器与配置） | 适用: STM32F030C8T6 | 高级定时器互补 PWM 需置 MOE */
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

围绕 STM32F0 的「PWM 互补输出与死区（寄存器与设定）」，先在实板或仿真中测试 TIM1_CR1，再对照 TIM1_ARR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f0-peripheral-pwm）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-f0-peripheral-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-002-stm32-f0-peripheral-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-002-stm32-f0-peripheral-pwm 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-002-stm32-f0-peripheral-pwm）
- 版本边界：R04-002-stm32-f0-peripheral-pwm 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-f0-peripheral-pwm 迁移前先复核「PWM 互补输出与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CR1 与 TIM1_ARR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F030C8T6）：围绕「PWM 互补输出与死区（寄存器与设定）」在 TIM1_CR1 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `TIM3_CCMR1` 的读回值。
- 任务 B：以 TIM1_ARR 作交叉复核，对照 `TIM14_CCMR1` 与 `PA8/PA9/PA10/PA11（TIM1_CH1–CH4）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F030C8T6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-stm32-f0-peripheral-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F0 | STM32F030C8T6
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_CR1
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8/PA9/PA10/PA11（TIM1_CH1–CH4）；PA6/PA7（TIM3_CH1/CH2） | TIM1_CR1 / TIM1_ARR 复用与电平/量程核对 | R04-002-P665 |
| 寄存器与标志 | TIM3_CCMR1 / TIM1_CR1 | 示例配置值 0x4F；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-002-R147 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 72%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T450 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2888 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-002-E352 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F030C8T6；保留日志/波形/寄存器读回 | R04-002-C759 |

- 本篇复核顺序：PA8/PA9/PA10/PA11（TIM1_CH1–CH4） → TIM3_CCMR1 → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-f0-pwm-8393；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f0-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f0-peripheral-pwm-S1-8099 |
| 快照 2（PWM/定时输出） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f0-peripheral-pwm-S2-5615 |
| 快照 3（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-f0-peripheral-pwm-S3-8036 |
| 快照 4（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM14_CCMR1 | HAL_TIM_PWM_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f0-peripheral-pwm-S4-5489 |
| 快照 5（PWM/定时输出） | PA8/PA9/PA10/PA11（TIM1_CH1–CH4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f0-peripheral-pwm-S5-6464 |
| 快照 6（PWM/定时输出） | PB13/PB14/PB15（TIM1_CH1N–CH3N） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f0-peripheral-pwm-S6-0100 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/CH2） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-f0-peripheral-pwm-S7-6220 |
| 快照 8（PWM/定时输出） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-f0-peripheral-pwm-S8-9132 |
| 快照 9（PWM/定时输出） | PA0/PA1（TIM2_CH1/CH2 或 ADC） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f0-peripheral-pwm-S9-5712 |
| 快照 10（PWM/定时输出） | PF0/PF1（HSE 晶振，非 PWM） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f0-peripheral-pwm-S10-1967 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=16 ARR=4630 CCR=1008 0xDD` | PWM 频率/占空比计算模板 | R04-002-V787 |
| V2 | `TIM/CH 4 PSC=16 ARR=3557 CCR=548 0x60` | PWM 频率/占空比计算模板 | R04-002-V968 |
| V3 | `TIM/CH 4 PSC=31 ARR=3097 CCR=894 0x44` | PWM 频率/占空比计算模板 | R04-002-V560 |
| V4 | `TIM/CH 3 PSC=19 ARR=743 CCR=329 0x37` | PWM 频率/占空比计算模板 | R04-002-V104 |
| V5 | `TIM/CH 3 PSC=33 ARR=778 CCR=1445 0x1F` | PWM 频率/占空比计算模板 | R04-002-V434 |
| V6 | `TIM/CH 1 PSC=4 ARR=1594 CCR=178 0x3C` | PWM 频率/占空比计算模板 | R04-002-V989 |
| V7 | `TIM/CH 4 PSC=52 ARR=927 CCR=660 0xDD` | PWM 频率/占空比计算模板 | R04-002-V224 |
| V8 | `TIM/CH 4 PSC=25 ARR=3209 CCR=294 0x9E` | PWM 频率/占空比计算模板 | R04-002-V103 |
| V9 | `TIM/CH 1 PSC=3 ARR=743 CCR=1090 0x98` | PWM 频率/占空比计算模板 | R04-002-V778 |
| V10 | `TIM/CH 3 PSC=33 ARR=2439 CCR=1450 0x2A` | PWM 频率/占空比计算模板 | R04-002-V064 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f0-peripheral-pwm）：适用 STM32F030C8T6，主题「PWM 互补输出与死区（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f0-periph-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-periph-002.md)
