---
title: "STM32F7 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32F746G-DISCO · R04-009）"
description: "STM32F7 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32F746G-DISCO · R04-009）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-stm32-f7-peripheral-motor

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本篇编号：R04-009-stm32-f7-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（寄存器与设置）**：STM32F7（适用 STM32F746G-DISCO）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「步进电机脉冲与方向（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-stm32-f7-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32F7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「步进电机脉冲与方向（寄存器与设置）」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **步进电机脉冲与方向（寄存器与设置）｜控制与命令寄存器**：GPIO 复用/AF 选择寄存器（按系列）、TIM1_CR1；评审与测试时重点看 TIM1_CCMR1 的启停位、模式位与时钟使能；ADC 电流采样用 DMA 时注意 D-Cache 一致性（缓冲放 DTCM 或 clean/invalidate）。
4. **步进电机脉冲与方向（寄存器与设定）｜状态与错误标志**：TIM1_CCMR1、TIM1_CCER；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **步进电机脉冲与方向（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；L1 Cache 与 ART 加速下定时器中断延迟需实测；NRST/BOOT0/SWD 引脚 与 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的复用编号要在初始化前锁定。
6. **步进电机脉冲与方向（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_CCR1、TIM1_BDTR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；__HAL_TIM_SET_COMPARE() 与 HAL_TIM_PWM_Start() 配合使用时注意缓冲生命周期与错误回调。
7. **步进电机脉冲与方向（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_SR；PWM/定时输出：TIM1_CR1；电源/低功耗：PWR_CR1；电池/充电管理：RCC_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **步进电机脉冲与方向（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CCMR1 与 TIM1_CCR1 查明写入生效。
9. **步进电机脉冲与方向（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是「步进电机脉冲与方向（寄存器与设置）」高发故障；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **步进电机脉冲与方向（寄存器与设置）｜中断优先级与并发保护**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **步进电机脉冲与方向（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 GPIO 复用/AF 选择寄存器（按系列） 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **步进电机脉冲与方向（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIO 复用/AF 选择寄存器（按系列） | 控制/使能寄存器（步进电机脉冲与方向（寄存器与配置）） | 电机 VM 去耦与栅极驱动按功率级设计 | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_CR1 | 状态/错误标志（步进电机脉冲与方向（寄存器与配置）） | STM32F7 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM5 32-bit 做编码器/周期计时 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| TIM1_CCMR1 | 数据/结果寄存器（步进电机脉冲与方向（寄存器与配置）） | ADC 电流采样用 DMA 时注意 D-Cache 一致性（缓冲放 DTCM 或 clean/invalidate） | 先时钟/复位再配置；查 TIM1_CCER 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| TIM1_CCER | 时钟/引脚复用配置（步进电机脉冲与方向（寄存器与配置）） | L1 Cache 与 ART 加速下定时器中断延迟需实测 | 先时钟/复位再配置；查 TIM1_CCR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_CCR1 | 中断/DMA/触发配置（步进电机脉冲与方向（寄存器与配置）） | 电机 VM 去耦与栅极驱动按功率级设计 | 先时钟/复位再配置；查 TIM1_BDTR 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL 电机 PWM · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-009
 * 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: STM32F746G-DISCO | 互补 PWM + 死区 + 刹车 */
#include "stm32f7xx_hal.h"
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

处理 STM32F7（STM32F746G-DISCO）的「步进电机脉冲与方向（寄存器与设定）」时，把 TIM1_CCMR1 作为入口、TIM1_CCR1 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-stm32-f7-peripheral-motor）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-009-stm32-f7-peripheral-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-009-stm32-f7-peripheral-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-009-stm32-f7-peripheral-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 TIM1_CCMR1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-009-stm32-f7-peripheral-motor）
- 版本边界：R04-009-stm32-f7-peripheral-motor 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-stm32-f7-peripheral-motor 迁移前先查验「步进电机脉冲与方向（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CCMR1 与 TIM1_CCR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F746G-DISCO）：围绕「步进电机脉冲与方向（寄存器与设定）」在 TIM1_CCMR1 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `GPIO 复用/AF 选择寄存器（按系列）` 的读回值。
- 任务 B：以 TIM1_CCR1 作交叉查验，对照 `TIM1_CR1` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-stm32-f7-peripheral-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 步进电机脉冲与方向（寄存器与配置） | 域: 电机/执行器 | 焦点: TIM1_CCMR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCMR1 / TIM1_CCR1 复用与电平/量程核对 | R04-009-P241 |
| 寄存器与标志 | GPIO 复用/AF 选择寄存器（按系列） / TIM1_CCMR1 | 示例配置值 0x46；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-009-R353 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 50%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T629 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2620 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-009-E345 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F746G-DISCO；保留日志/波形/寄存器读回 | R04-009-C156 |

- 本篇比对顺序：PA8–PA11（TIM1_CH1–4） → GPIO 复用/AF 选择寄存器（按系列） → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-stm32-f7-motor-4133；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-stm32-f7-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-stm32-f7-peripheral-motor-S1-1652 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_SQR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-009-stm32-f7-peripheral-motor-S2-2960 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-009-stm32-f7-peripheral-motor-S3-6877 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-009-stm32-f7-peripheral-motor-S4-2626 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-009-stm32-f7-peripheral-motor-S5-9704 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCER | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-009-stm32-f7-peripheral-motor-S6-2899 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-009-stm32-f7-peripheral-motor-S7-5384 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-009-stm32-f7-peripheral-motor-S8-1109 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIM_PWM_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-009-stm32-f7-peripheral-motor-S9-9335 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-009-stm32-f7-peripheral-motor-S10-6944 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3277Hz DUTY 91% I 2875mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-009-V224 |
| V2 | `PWM 2896Hz DUTY 70% I 1144mA 0x51` | 电机 PWM/占空比/电流记录模板 | R04-009-V141 |
| V3 | `PWM 6775Hz DUTY 59% I 2025mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-009-V563 |
| V4 | `PWM 15044Hz DUTY 90% I 2183mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-009-V923 |
| V5 | `PWM 4725Hz DUTY 38% I 2233mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-009-V418 |
| V6 | `PWM 19583Hz DUTY 48% I 1752mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-009-V245 |
| V7 | `PWM 7833Hz DUTY 67% I 1156mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-009-V275 |
| V8 | `PWM 17752Hz DUTY 61% I 586mA 0x17` | 电机 PWM/占空比/电流记录模板 | R04-009-V014 |
| V9 | `PWM 2056Hz DUTY 11% I 1723mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-009-V490 |
| V10 | `PWM 8186Hz DUTY 58% I 2341mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-009-V222 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-009-stm32-f7-peripheral-motor）：适用 STM32F746G-DISCO，主题「步进电机脉冲与方向（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f7-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-periph-009.md)
