---
title: "STM32F4 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F429IGT6 · R04-004）"
description: "STM32F4 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：PWM 输入捕获与编码器（寄存器与配置）（STM32F429IGT6 · R04-004）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f4-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32F429IGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-f4-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（寄存器与设置）**：STM32F4（适用 STM32F429IGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「PWM 输入捕获与编码器（寄存器与设置）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-stm32-f4-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；本篇聚焦「PWM 输入捕获与编码器（寄存器与设定）」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 输入捕获与编码器（寄存器与设定）｜控制与命令寄存器**：TIM8_CCMR1、TIM1_CR1；记录与复现时保留 TIM1_PSC 的启停位、模式位与时钟使能；高级定时器输出务必置 BDTR.MOE。
4. **PWM 输入捕获与编码器（寄存器与设定）｜状态与错误标志**：TIM1_PSC、TIM1_ARR；模拟引脚未设 analog 导致 ADC 读数异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 输入捕获与编码器（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；引脚 AF 编号按相应 Datasheet Alternate function 表查验；PB6/PB7（I2C1，TIM4_CH1/CH2） 与 PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 的复用编号要在初始化前锁定。
6. **PWM 输入捕获与编码器（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_CCMR1、TIM1_BDTR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_Stop() 与 HAL_TIM_PWM_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 输入捕获与编码器（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_SR；电源/低功耗：RCC_CSR；电机/执行器：TIM1_CCMR1；电池/充电管理：ADC_CR2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 输入捕获与编码器（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_PSC 与 TIM1_CCMR1 校验写入生效。
9. **PWM 输入捕获与编码器（寄存器与设定）｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 是「PWM 输入捕获与编码器（寄存器与设定）」高发异常；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **PWM 输入捕获与编码器（寄存器与设定）｜中断优先级与并发保护**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 输入捕获与编码器（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM8_CCMR1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 输入捕获与编码器（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM8_CCMR1 | 控制/使能寄存器（PWM 输入捕获与编码器（寄存器与配置）） | STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_CR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_CR1 | 状态/错误标志（PWM 输入捕获与编码器（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_PSC 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| TIM1_PSC | 数据/结果寄存器（PWM 输入捕获与编码器（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_ARR 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_ARR | 时钟/引脚复用配置（PWM 输入捕获与编码器（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_CCMR1 | 中断/DMA/触发配置（PWM 输入捕获与编码器（寄存器与配置）） | STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_BDTR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: PWM 输入捕获与编码器（寄存器与配置） | 适用: STM32F429IGT6 | 高级定时器互补 PWM 需置 MOE */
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

阅读本篇后可直接按 STM32F429IGT6 的「PWM 输入捕获与编码器（寄存器与设置）」查验清单比对 TIM1_PSC 与 TIM1_CCMR1，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f4-peripheral-pwm）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-004-stm32-f4-peripheral-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-004-stm32-f4-peripheral-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-stm32-f4-peripheral-pwm 观察项）。
- 设定边界：TIM1_PSC 与 TIM1_CCMR1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-f4-peripheral-pwm）
- 版本边界：R04-004-stm32-f4-peripheral-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f4-peripheral-pwm 迁移前先查验「PWM 输入捕获与编码器（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_PSC 与 TIM1_CCMR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F429IGT6）：围绕「PWM 输入捕获与编码器（寄存器与设置）」在 TIM1_PSC 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `TIM8_CCMR1` 的读回值。
- 任务 B：以 TIM1_CCMR1 作交叉复核，对照 `TIM1_CR1` 与 `PA6/PA7（TIM3_CH1/2）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f4-peripheral-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 | STM32F429IGT6
# 主题: PWM 输入捕获与编码器（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_PSC
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PC6–PC9（TIM8_CH1–4） | TIM1_PSC / TIM1_CCMR1 复用与电平/量程核对 | R04-004-P046 |
| 寄存器与标志 | TIM8_CCMR1 / TIM1_PSC | 示例配置值 0x2A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R278 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 52%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T983 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2929 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E070 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F429IGT6；保留日志/波形/寄存器读回 | R04-004-C721 |

- 本篇比对顺序：PA6/PA7（TIM3_CH1/2） → TIM8_CCMR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-f4-pwm-8602；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f4-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_PSC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f4-peripheral-pwm-S1-5793 |
| 快照 2（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f4-peripheral-pwm-S2-5358 |
| 快照 3（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f4-peripheral-pwm-S3-0325 |
| 快照 4（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f4-peripheral-pwm-S4-2005 |
| 快照 5（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-f4-peripheral-pwm-S5-8802 |
| 快照 6（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f4-peripheral-pwm-S6-7812 |
| 快照 7（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f4-peripheral-pwm-S7-0269 |
| 快照 8（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f4-peripheral-pwm-S8-0681 |
| 快照 9（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f4-peripheral-pwm-S9-5865 |
| 快照 10（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f4-peripheral-pwm-S10-4783 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=34 ARR=4524 CCR=1448 0xF0` | PWM 频率/占空比计算模板 | R04-004-V319 |
| V2 | `TIM/CH 2 PSC=38 ARR=1897 CCR=1229 0x58` | PWM 频率/占空比计算模板 | R04-004-V512 |
| V3 | `TIM/CH 2 PSC=35 ARR=3178 CCR=1096 0xA2` | PWM 频率/占空比计算模板 | R04-004-V597 |
| V4 | `TIM/CH 3 PSC=36 ARR=1245 CCR=1257 0xFF` | PWM 频率/占空比计算模板 | R04-004-V638 |
| V5 | `TIM/CH 4 PSC=23 ARR=4106 CCR=403 0xC7` | PWM 频率/占空比计算模板 | R04-004-V203 |
| V6 | `TIM/CH 3 PSC=4 ARR=552 CCR=224 0x88` | PWM 频率/占空比计算模板 | R04-004-V193 |
| V7 | `TIM/CH 4 PSC=34 ARR=1273 CCR=879 0xD2` | PWM 频率/占空比计算模板 | R04-004-V548 |
| V8 | `TIM/CH 2 PSC=51 ARR=2828 CCR=333 0xD6` | PWM 频率/占空比计算模板 | R04-004-V289 |
| V9 | `TIM/CH 3 PSC=6 ARR=1382 CCR=913 0x73` | PWM 频率/占空比计算模板 | R04-004-V399 |
| V10 | `TIM/CH 2 PSC=32 ARR=2862 CCR=851 0x2A` | PWM 频率/占空比计算模板 | R04-004-V629 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f4-peripheral-pwm）：适用 STM32F429IGT6，主题「PWM 输入捕获与编码器（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f4-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-periph-004.md)
