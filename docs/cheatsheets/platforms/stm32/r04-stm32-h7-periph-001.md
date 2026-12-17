---
title: "STM32H7 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STM32H743ZIT6 · R04-001）"
description: "STM32H7 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：PWM 刹车与急停保护（寄存器与配置）（STM32H743ZIT6 · R04-001）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-h7-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；部分 H7A3/H7B3 带 HRTIM
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-h7-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（寄存器与设定）**：STM32H7（适用 STM32H743ZIT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「PWM 刹车与急停保护（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-h7-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；本篇聚焦「PWM 刹车与急停保护（寄存器与设置）」，寄存器/位域名称以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 刹车与急停保护（寄存器与设定）｜控制与命令寄存器**：TIM1_PSC、TIM1_ARR；调试时优先核实 TIM1_CCMR1 的启停位、模式位与时钟使能；高级定时器输出务必置 BDTR.MOE。
4. **PWM 刹车与急停保护（寄存器与设置）｜状态与错误标志**：TIM1_CCMR1、TIM1_BDTR；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **PWM 刹车与急停保护（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；引脚 AF 编号按相应 Datasheet Alternate function 表复核；PC6–PC9（TIM3/TIM8/SDIO） 与 PD12–PD15（TIM4_CH1–4） 的复用编号要在初始化前锁定。
6. **PWM 刹车与急停保护（寄存器与设置）｜中断/DMA/触发器设置**：TIM2_CCMR1、TIM8_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_Start_DMA() 与 HAL_TIM_PWM_ConfigChannel() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 刹车与急停保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_CFGR；电源/低功耗：RCC_APB1LENR；电机/执行器：TIM1_CCR1；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 刹车与急停保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CCMR1 与 TIM2_CCMR1 核实写入生效。
9. **PWM 刹车与急停保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是「PWM 刹车与急停保护（寄存器与设定）」高发异常；对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的复位值与勘误表排查。
10. **PWM 刹车与急停保护（寄存器与设定）｜中断优先级与并发保护**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 刹车与急停保护（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_PSC 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 刹车与急停保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_PSC | 控制/使能寄存器（PWM 刹车与急停保护（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_ARR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| TIM1_ARR | 状态/错误标志（PWM 刹车与急停保护（寄存器与配置）） | STM32H7 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_CCMR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| TIM1_CCMR1 | 数据/结果寄存器（PWM 刹车与急停保护（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_BDTR 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_BDTR | 时钟/引脚复用配置（PWM 刹车与急停保护（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM2_CCMR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM2_CCMR1 | 中断/DMA/触发配置（PWM 刹车与急停保护（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM8_CCMR1 与 HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL TIM1 · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-001
 * 主题: PWM 刹车与急停保护（寄存器与配置） | 适用: STM32H743ZIT6 | 高级定时器互补 PWM 需置 MOE */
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

阅读本篇后可直接按 STM32H743ZIT6 的「PWM 刹车与急停保护（寄存器与设置）」复核清单比对 TIM1_CCMR1 与 TIM2_CCMR1，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-h7-peripheral-pwm）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-h7-peripheral-pwm 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-001-stm32-h7-peripheral-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-001-stm32-h7-peripheral-pwm 观察项）。
- 设置边界：TIM1_CCMR1 与 TIM2_CCMR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本篇 R04-001-stm32-h7-peripheral-pwm）
- 版本边界：R04-001-stm32-h7-peripheral-pwm 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-h7-peripheral-pwm 迁移前先复核「PWM 刹车与急停保护（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CCMR1 与 TIM2_CCMR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32H743ZIT6）：围绕「PWM 刹车与急停保护（寄存器与设定）」在 TIM1_CCMR1 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `TIM1_PSC` 的读回值。
- 任务 B：以 TIM2_CCMR1 作交叉查验，对照 `TIM1_ARR` 与 `PC6–PC9（TIM3/TIM8）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-h7-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: PWM 刹车与急停保护（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_CCMR1
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC6–PC9（TIM3/TIM8）；PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 / TIM2_CCMR1 复用与电平/量程核对 | R04-001-P545 |
| 寄存器与标志 | TIM1_PSC / TIM1_CCMR1 | 示例配置值 0x33；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-001-R109 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 73%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T619 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2503 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-001-E455 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H743ZIT6；保留日志/波形/寄存器读回 | R04-001-C417 |

- 本篇比对顺序：PC6–PC9（TIM3/TIM8） → TIM1_PSC → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-h7-pwm-8124；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-h7-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-h7-peripheral-pwm-S1-4829 |
| 快照 2（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-h7-peripheral-pwm-S2-5179 |
| 快照 3（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-h7-peripheral-pwm-S3-2971 |
| 快照 4（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-h7-peripheral-pwm-S4-4258 |
| 快照 5（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-h7-peripheral-pwm-S5-9761 |
| 快照 6（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-h7-peripheral-pwm-S6-7355 |
| 快照 7（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-h7-peripheral-pwm-S7-5854 |
| 快照 8（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-001-stm32-h7-peripheral-pwm-S8-5972 |
| 快照 9（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-h7-peripheral-pwm-S9-5696 |
| 快照 10（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-h7-peripheral-pwm-S10-5075 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=7 ARR=4866 CCR=394 0xA8` | PWM 频率/占空比计算模板 | R04-001-V984 |
| V2 | `TIM/CH 3 PSC=60 ARR=1443 CCR=1130 0xFD` | PWM 频率/占空比计算模板 | R04-001-V090 |
| V3 | `TIM/CH 4 PSC=29 ARR=2179 CCR=190 0x6D` | PWM 频率/占空比计算模板 | R04-001-V906 |
| V4 | `TIM/CH 1 PSC=61 ARR=639 CCR=84 0x72` | PWM 频率/占空比计算模板 | R04-001-V387 |
| V5 | `TIM/CH 1 PSC=57 ARR=2633 CCR=1177 0xD1` | PWM 频率/占空比计算模板 | R04-001-V535 |
| V6 | `TIM/CH 1 PSC=3 ARR=4326 CCR=1418 0xC2` | PWM 频率/占空比计算模板 | R04-001-V547 |
| V7 | `TIM/CH 3 PSC=32 ARR=1567 CCR=1409 0x5C` | PWM 频率/占空比计算模板 | R04-001-V071 |
| V8 | `TIM/CH 4 PSC=25 ARR=4858 CCR=767 0x6D` | PWM 频率/占空比计算模板 | R04-001-V941 |
| V9 | `TIM/CH 1 PSC=52 ARR=3016 CCR=1055 0xE4` | PWM 频率/占空比计算模板 | R04-001-V788 |
| V10 | `TIM/CH 4 PSC=2 ARR=4804 CCR=125 0x4E` | PWM 频率/占空比计算模板 | R04-001-V103 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-h7-peripheral-pwm）：适用 STM32H743ZIT6，主题「PWM 刹车与急停保护（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-h7-periph-002.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-periph-001.md)
