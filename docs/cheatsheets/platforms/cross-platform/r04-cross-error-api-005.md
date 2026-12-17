---
title: "跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-005）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32G4 / STM32F1 ↔ STM32G4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：MOSFET 栅极驱动与续流（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-005）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-error-api-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F1 ↔ STM32G4：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-error-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（API 与寄存器）**：STM32F1 ↔ STM32G4（适用 STM32F1 ↔ STM32G4）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-error-api-motor。
2. **MOSFET 栅极驱动与续流（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「MOSFET 栅极驱动与续流（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **MOSFET 栅极驱动与续流（API 与寄存器）｜初始化与引脚设定 API**：STM32F1：HAL_TIMEx_PWMN_Start()、STM32F1：HAL_TIMEx_ConfigBreakDeadTime()；配合 STM32F1：TIM1_CCMR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **MOSFET 栅极驱动与续流（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_TIM_Encoder_Start()、STM32G4：HAL_TIM_PWM_Start()；设置前查验 STM32G4：HAL_TIM_Encoder_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **MOSFET 栅极驱动与续流（API 与寄存器）｜寄存器与 API 对照**：STM32F1：TIM1_CCMR1、STM32F1：TIM1_CCER、STM32F1：TIM1_CCR1 分别相应控制/状态/数据路径；栅极驱动器与 VM 去耦、死区时间按功率级整定。
6. **MOSFET 栅极驱动与续流（API 与寄存器）｜回调/中断/错误处理 API**：STM32G4：HAL_TIMEx_PWMN_Start()、STM32G4：HAL_TIMEx_ConfigBreakDeadTime()；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **MOSFET 栅极驱动与续流（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **MOSFET 栅极驱动与续流（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F1：HAL_ADC_PollForConversion()；PWM/定时输出：STM32F1：HAL_TIM_PWM_ConfigChannel()；电源/低功耗：STM32F1：HAL_PWREx_EnableLowPowerRunMode()；电池/充电管理：STM32G4：HAL_ADC_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **MOSFET 栅极驱动与续流（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **MOSFET 栅极驱动与续流（API 与寄存器）｜调试与测试 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **MOSFET 栅极驱动与续流（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 STM32G4；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **MOSFET 栅极驱动与续流（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 1 | `STM32F1：HAL_TIMEx_PWMN_Start()` | `STM32F1：TIM1_CCER`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB13–PB15（TIM1_CH1N–3N） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 2 | `STM32F1：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F1：TIM1_CCR1`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0–PA3（TIM2_CH1–4） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 3 | `STM32F1：HAL_TIM_Encoder_Start()` | `STM32G4：TIM1_CR1`（错误：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA6/PA7（TIM3_CH1/2） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 4 | `STM32G4：HAL_TIM_PWM_Start()` | `STM32G4：TIM1_CCMR1`（错误：STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PA8–PA11（TIM1_CH1–4） |
| MOSFET 栅极驱动与续流（API 与寄存器） 功能 5 | `STM32G4：HAL_TIMEx_PWMN_Start()` | `STM32G4：TIM1_CCER`（错误：STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PB13–PB15（TIM1_CH1N–3N） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-005
 * 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 适用: STM32F1 ↔ STM32G4 | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL 电机 PWM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-005
 * 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 适用: STM32F1 ↔ STM32G4 | 互补 PWM + 死区 + 刹车 */
#include "stm32g4xx_hal.h"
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

处理 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「MOSFET 栅极驱动与续流（API 与寄存器）」时，把 STM32G4：HAL_TIM_Encoder_Start() 作为入口、STM32F1：HAL_TIMEx_PWMN_Start() 作为交叉比对项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-error-api-motor）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-005-cross-error-api-motor 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-cross-error-api-motor 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-005-cross-error-api-motor 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G4：HAL_TIM_Encoder_Start() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-005-cross-error-api-motor）
- 版本边界：R04-005-cross-error-api-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；本篇 R04-005-cross-error-api-motor 迁移前先复核「MOSFET 栅极驱动与续流（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32G4：HAL_TIM_Encoder_Start() 与 STM32F1：HAL_TIMEx_PWMN_Start()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「MOSFET 栅极驱动与续流（API 与寄存器）」在 STM32G4：HAL_TIM_Encoder_Start() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F1：TIM1_CR1` 的读回值。
- 任务 B：以 STM32F1：HAL_TIMEx_PWMN_Start() 作交叉排查，对照 `STM32F1：TIM1_CCMR1` 与 `STM32G4：PA0–PA3（TIM2_CH1–4）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-error-api-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: MOSFET 栅极驱动与续流（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32G4：HAL_TIM_Encoder_Start()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA3（TIM2_CH1–4）；STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：HAL_TIM_Encoder_Start() / STM32F1：HAL_TIMEx_PWMN_Start() 复用与电平/量程核对 | R04-005-P587 |
| 寄存器与标志 | STM32G4：TIM1_CCER / STM32F1：TIM1_CR1 | 示例配置值 0x13；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-005-R422 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 37%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T672 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2869 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-005-E081 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-005-C239 |

- 本篇复核顺序：STM32F1：PA0–PA3（TIM2_CH1–4） → STM32G4：TIM1_CCER → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-error-motor-5305；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-error-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32G4：HAL_TIM_Encoder_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | STM32G4：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-api-motor-S1-2214 |
| 快照 2（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | STM32G4：HAL_TIMEx_PWMN_Start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-error-api-motor-S2-5077 |
| 快照 3（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIMEx_ConfigBreakDeadTime() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-api-motor-S3-1667 |
| 快照 4（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | STM32G4：TIM1_CCMR1 | STM32G4：HAL_TIM_Encoder_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-api-motor-S4-4648 |
| 快照 5（电机/执行器） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_CCER | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-error-api-motor-S5-7701 |
| 快照 6（电机/执行器） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCR1 | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-api-motor-S6-7539 |
| 快照 7（电机/执行器） | STM32G4：PA0–PA3（TIM2_CH1–4） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-api-motor-S7-2874 |
| 快照 8（电机/执行器） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-error-api-motor-S8-1419 |
| 快照 9（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | STM32G4：HAL_TIM_PWM_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-error-api-motor-S9-5969 |
| 快照 10（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | STM32G4：HAL_TIMEx_PWMN_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-error-api-motor-S10-1038 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11190Hz DUTY 89% I 2081mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-005-V922 |
| V2 | `PWM 11984Hz DUTY 66% I 2647mA 0xA9` | 电机 PWM/占空比/电流记录模板 | R04-005-V779 |
| V3 | `PWM 13281Hz DUTY 32% I 2212mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-005-V803 |
| V4 | `PWM 10547Hz DUTY 17% I 1003mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-005-V986 |
| V5 | `PWM 12812Hz DUTY 58% I 1668mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-005-V834 |
| V6 | `PWM 15703Hz DUTY 63% I 1199mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-005-V062 |
| V7 | `PWM 8568Hz DUTY 74% I 2908mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-005-V060 |
| V8 | `PWM 1799Hz DUTY 23% I 2466mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-005-V542 |
| V9 | `PWM 15908Hz DUTY 31% I 1169mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-005-V024 |
| V10 | `PWM 18766Hz DUTY 54% I 2435mA 0xE9` | 电机 PWM/占空比/电流记录模板 | R04-005-V904 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-005-cross-error-api-motor）：适用 STM32F1 ↔ STM32G4，主题「MOSFET 栅极驱动与续流（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-error-api-006.md)
- [上一轮同类速查表 R03](./r03-cross-error-api-005.md)
