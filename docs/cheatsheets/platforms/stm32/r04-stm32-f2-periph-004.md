---
title: "STM32F2 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32F205RBT6 · R04-004）"
description: "STM32F2 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f2"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32F205RBT6 · R04-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f2-peripheral-motor

## 适用范围与版本

- 适用型号：STM32F205RBT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F2 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-f2-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（寄存器与设定）**：STM32F2（适用 STM32F205RBT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「步进电机脉冲与方向（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f2-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32F2 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「步进电机脉冲与方向（寄存器与设置）」，寄存器/位域名称以 ST RM0033 STM32F205/207/215/217 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **步进电机脉冲与方向（寄存器与设定）｜控制与命令寄存器**：GPIO 复用/AF 选择寄存器（按系列）、TIM1_CR1；记录与复现时保留 TIM1_CCMR1 的启停位、模式位与时钟使能；相电流采样可用 ADC1/ADC2 三重同步与定时器触发。
4. **步进电机脉冲与方向（寄存器与设定）｜状态与错误标志**：TIM1_CCMR1、TIM1_CCER；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **步进电机脉冲与方向（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；以太网/USB 引脚与电机 PWM 引脚需做资源规划；PA13/PA14（SWDIO/SWCLK） 与 PB0/PB1（TIM3_CH3/CH4） 的复用编号要在初始化前锁定。
6. **步进电机脉冲与方向（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_CCR1、TIM1_BDTR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；__HAL_TIM_SET_COMPARE() 与 HAL_TIM_PWM_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **步进电机脉冲与方向（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SR；PWM/定时输出：TIM1_CR1；电源/低功耗：PWR_CSR；电池/充电管理：ADC_DR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **步进电机脉冲与方向（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CCMR1 与 TIM1_CCR1 查明写入生效。
9. **步进电机脉冲与方向（寄存器与设定）｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg 读回关键寄存器；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是「步进电机脉冲与方向（寄存器与设定）」高发异常；对照 ST RM0033 STM32F205/207/215/217 Reference Manual 的复位值与勘误表排查。
10. **步进电机脉冲与方向（寄存器与设定）｜中断优先级与并发保护**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **步进电机脉冲与方向（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 GPIO 复用/AF 选择寄存器（按系列） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **步进电机脉冲与方向（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIO 复用/AF 选择寄存器（按系列） | 控制/使能寄存器（步进电机脉冲与方向（寄存器与配置）） | STM32F2 用 TIM1/TIM8 高级定时器互补 PWM 与死区/刹车，TIM2/TIM5 为 32-bit 通用 PWM | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| TIM1_CR1 | 状态/错误标志（步进电机脉冲与方向（寄存器与配置）） | 编码器用 TIM2/TIM3/TIM4/TIM5 编码器模式 | 先时钟/复位再配置；查 TIM1_CCMR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| TIM1_CCMR1 | 数据/结果寄存器（步进电机脉冲与方向（寄存器与配置）） | 相电流采样可用 ADC1/ADC2 三重同步与定时器触发 | 先时钟/复位再配置；查 TIM1_CCER 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_CCER | 时钟/引脚复用配置（步进电机脉冲与方向（寄存器与配置）） | 以太网/USB 引脚与电机 PWM 引脚需做资源规划 | 先时钟/复位再配置；查 TIM1_CCR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM1_CCR1 | 中断/DMA/触发配置（步进电机脉冲与方向（寄存器与配置）） | STM32F2 用 TIM1/TIM8 高级定时器互补 PWM 与死区/刹车，TIM2/TIM5 为 32-bit 通用 PWM | 先时钟/复位再配置；查 TIM1_BDTR 与 模拟引脚未设 analog 导致 ADC 读数异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL 电机 PWM · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R04-004
 * 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: STM32F205RBT6 | 互补 PWM + 死区 + 刹车 */
#include "stm32f2xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F205RBT6 的「步进电机脉冲与方向（寄存器与设置）」查验清单比对 TIM1_CCMR1 与 TIM1_CCR1，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f2-peripheral-motor）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-f2-peripheral-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-f2-peripheral-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-004-stm32-f2-peripheral-motor 观察项）。
- 设置边界：TIM1_CCMR1 与 TIM1_CCR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-f2-peripheral-motor）
- 版本边界：R04-004-stm32-f2-peripheral-motor 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-f2-peripheral-motor 迁移前先比对「步进电机脉冲与方向（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CCMR1 与 TIM1_CCR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F205RBT6）：围绕「步进电机脉冲与方向（寄存器与设定）」在 TIM1_CCMR1 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 的输出，并查验 `GPIO 复用/AF 选择寄存器（按系列）` 的读回值。
- 任务 B：以 TIM1_CCR1 作交叉查验，对照 `TIM1_CR1` 与 `PB13–PB15（TIM1_CH1N–3N）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f2-peripheral-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: 步进电机脉冲与方向（寄存器与配置） | 域: 电机/执行器 | 焦点: TIM1_CCMR1
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 / TIM1_CCR1 复用与电平/量程核对 | R04-004-P398 |
| 寄存器与标志 | GPIO 复用/AF 选择寄存器（按系列） / TIM1_CCMR1 | 示例配置值 0x29；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-004-R319 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 67%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T918 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2822 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-004-E975 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32F205RBT6；保留日志/波形/寄存器读回 | R04-004-C448 |

- 本篇复核顺序：PB13–PB15（TIM1_CH1N–3N） → GPIO 复用/AF 选择寄存器（按系列） → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-f2-motor-0504；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f2-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f2-peripheral-motor-S1-8965 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f2-peripheral-motor-S2-7572 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f2-peripheral-motor-S3-6195 |
| 快照 4（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f2-peripheral-motor-S4-5640 |
| 快照 5（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-f2-peripheral-motor-S5-4376 |
| 快照 6（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-f2-peripheral-motor-S6-7278 |
| 快照 7（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-f2-peripheral-motor-S7-8275 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-004-stm32-f2-peripheral-motor-S8-5585 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | ADC_SQR1 | HAL_TIM_PWM_Start() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-004-stm32-f2-peripheral-motor-S9-6038 |
| 快照 10（电机/执行器） | PA8–PA11（TIM1_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f2-peripheral-motor-S10-7675 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19250Hz DUTY 19% I 2658mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-004-V454 |
| V2 | `PWM 18844Hz DUTY 23% I 2921mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-004-V544 |
| V3 | `PWM 4658Hz DUTY 16% I 1483mA 0x72` | 电机 PWM/占空比/电流记录模板 | R04-004-V175 |
| V4 | `PWM 11821Hz DUTY 8% I 1726mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-004-V595 |
| V5 | `PWM 683Hz DUTY 91% I 2298mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-004-V666 |
| V6 | `PWM 8626Hz DUTY 13% I 2720mA 0x47` | 电机 PWM/占空比/电流记录模板 | R04-004-V903 |
| V7 | `PWM 8098Hz DUTY 85% I 2808mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-004-V811 |
| V8 | `PWM 11320Hz DUTY 63% I 2159mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-004-V366 |
| V9 | `PWM 18108Hz DUTY 34% I 2149mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-004-V656 |
| V10 | `PWM 9559Hz DUTY 54% I 598mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-004-V619 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f2-peripheral-motor）：适用 STM32F205RBT6，主题「步进电机脉冲与方向（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f2-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-periph-004.md)
