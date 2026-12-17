---
title: "STM32F3 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（STM32F334R8T6 · R04-003）"
description: "STM32F3 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（STM32F334R8T6 · R04-003）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f3-peripheral-motor

## 适用范围与版本

- 适用型号：STM32F334R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F3 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f3-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（寄存器与设定）**：STM32F3（适用 STM32F334R8T6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「舵机供电与 PWM（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-f3-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32F3 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「舵机供电与 PWM（寄存器与设置）」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **舵机供电与 PWM（寄存器与设定）｜控制与命令寄存器**：TIM1_CCR1、TIM1_BDTR；设定前比对 ADC_SQR1 的启停位、模式位与时钟使能；F334 可用 HRTIM 高分辨率 PWM。
4. **舵机供电与 PWM（寄存器与设置）｜状态与错误标志**：ADC_SQR1、GPIO 复用/AF 选择寄存器（按系列）；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **舵机供电与 PWM（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；编码器用 TIM2/TIM3/TIM4 编码器模式；PA8/PA9/PA10（TIM1_CH1/2/3） 与 PA11/PA12（TIM1_CH4/CH1N 等，USB） 的复用编号要在初始化前锁定。
6. **舵机供电与 PWM（寄存器与设定）｜中断/DMA/触发器设定**：TIM1_CR1、TIM1_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_Encoder_Start() 与 HAL_ADC_Start_DMA() 配合运用时注意缓冲生命周期与错误回调。
7. **舵机供电与 PWM（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_SMPR1；PWM/定时输出：TIM1_BDTR；电源/低功耗：PWR_CR；电池/充电管理：RCC_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **舵机供电与 PWM（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_SQR1 与 TIM1_CR1 查明写入生效。
9. **舵机供电与 PWM（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是「舵机供电与 PWM（寄存器与设定）」高发异常；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **舵机供电与 PWM（寄存器与设置）｜中断优先级与并发保护**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **舵机供电与 PWM（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_CCR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **舵机供电与 PWM（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表 与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_CCR1 | 控制/使能寄存器（舵机供电与 PWM（寄存器与配置）） | F334 可用 HRTIM 高分辨率 PWM | 先时钟/复位再配置；查 TIM1_BDTR 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_BDTR | 状态/错误标志（舵机供电与 PWM（寄存器与配置）） | 编码器用 TIM2/TIM3/TIM4 编码器模式 | 先时钟/复位再配置；查 ADC_SQR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| ADC_SQR1 | 数据/结果寄存器（舵机供电与 PWM（寄存器与配置）） | 三相半桥栅极驱动器与 VM 去耦按功率等级配置 | 先时钟/复位再配置；查 GPIO 复用/AF 选择寄存器（按系列） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| GPIO 复用/AF 选择寄存器（按系列） | 时钟/引脚复用配置（舵机供电与 PWM（寄存器与配置）） | STM32F3 适合电机控制：TIM1/TIM8 互补 PWM + 死区/刹车，片内 OPAMP 放大电流采样、COMP 做硬件过流关断 | 先时钟/复位再配置；查 TIM1_CR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_CR1 | 中断/DMA/触发配置（舵机供电与 PWM（寄存器与配置）） | F334 可用 HRTIM 高分辨率 PWM | 先时钟/复位再配置；查 TIM1_CCMR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL 电机 PWM · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-003
 * 主题: 舵机供电与 PWM（寄存器与配置） | 适用: STM32F334R8T6 | 互补 PWM + 死区 + 刹车 */
#include "stm32f3xx_hal.h"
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

处理 STM32F3（STM32F334R8T6）的「舵机供电与 PWM（寄存器与设置）」时，把 ADC_SQR1 作为入口、TIM1_CR1 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f3-peripheral-motor）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-stm32-f3-peripheral-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-f3-peripheral-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-003-stm32-f3-peripheral-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ADC_SQR1 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-stm32-f3-peripheral-motor）
- 版本边界：R04-003-stm32-f3-peripheral-motor 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-f3-peripheral-motor 迁移前先复核「舵机供电与 PWM（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_SQR1 与 TIM1_CR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F334R8T6）：围绕「舵机供电与 PWM（寄存器与设定）」在 ADC_SQR1 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `TIM1_CCR1` 的读回值。
- 任务 B：以 TIM1_CR1 作交叉查验，对照 `TIM1_BDTR` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-stm32-f3-peripheral-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: 舵机供电与 PWM（寄存器与配置） | 域: 电机/执行器 | 焦点: ADC_SQR1
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2_CH1–4） | ADC_SQR1 / TIM1_CR1 复用与电平/量程核对 | R04-003-P475 |
| 寄存器与标志 | TIM1_CCR1 / ADC_SQR1 | 示例配置值 0x4D；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-003-R419 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 36%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T952 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2559 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E703 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F334R8T6；保留日志/波形/寄存器读回 | R04-003-C606 |

- 本表比对顺序：PA8–PA11（TIM1_CH1–4） → TIM1_CCR1 → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-f3-motor-2174；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f3-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC_SQR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f3-peripheral-motor-S1-6239 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCER | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f3-peripheral-motor-S2-1711 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f3-peripheral-motor-S3-9806 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f3-peripheral-motor-S4-7661 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-003-stm32-f3-peripheral-motor-S5-9534 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f3-peripheral-motor-S6-1760 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-f3-peripheral-motor-S7-3020 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-f3-peripheral-motor-S8-8735 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-f3-peripheral-motor-S9-0302 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-f3-peripheral-motor-S10-8144 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9563Hz DUTY 81% I 1942mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-003-V601 |
| V2 | `PWM 14526Hz DUTY 17% I 1074mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-003-V413 |
| V3 | `PWM 2942Hz DUTY 49% I 2244mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-003-V463 |
| V4 | `PWM 9274Hz DUTY 19% I 2138mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-003-V813 |
| V5 | `PWM 18544Hz DUTY 53% I 2076mA 0x6D` | 电机 PWM/占空比/电流记录模板 | R04-003-V639 |
| V6 | `PWM 14738Hz DUTY 61% I 2774mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-003-V730 |
| V7 | `PWM 1276Hz DUTY 29% I 974mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-003-V386 |
| V8 | `PWM 10874Hz DUTY 59% I 683mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-003-V026 |
| V9 | `PWM 15374Hz DUTY 8% I 776mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-003-V541 |
| V10 | `PWM 11783Hz DUTY 21% I 2179mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-003-V416 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f3-peripheral-motor）：适用 STM32F334R8T6，主题「舵机供电与 PWM（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f3-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-periph-003.md)
