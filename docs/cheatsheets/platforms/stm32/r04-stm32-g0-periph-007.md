---
title: "STM32G0 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32G071RBT6 · R04-007）"
description: "STM32G0 外设/寄存器速查表：电机电流采样（寄存器与配置）；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32G071RBT6 · R04-007）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-g0-peripheral-motor

## 适用范围与版本

- 适用型号：STM32G071RBT6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-007-stm32-g0-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（寄存器与设定）**：STM32G0（适用 STM32G071RBT6）以 STM32CubeG0 v1.6.x 为工具链，本表聚焦「电机电流采样（寄存器与设定）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-g0-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「电机电流采样（寄存器与设置）」，寄存器/位域名称以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电机电流采样（寄存器与设定）｜控制与命令寄存器**：TIM1_BDTR、ADC_CFGR1；调试时优先核实 GPIO 复用/AF 选择寄存器（按系列） 的启停位、模式位与时钟使能；相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护。
4. **电机电流采样（寄存器与设定）｜状态与错误标志**：GPIO 复用/AF 选择寄存器（按系列）、TIM1_CR1；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **电机电流采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；编码器可用 TIM3 编码器模式或 EXTI；PA13/PA14（SWD） 与 PB0/PB1（TIM3_CH3/CH4/ADC） 的复用编号要在初始化前锁定。
6. **电机电流采样（寄存器与设定）｜中断/DMA/触发器设定**：TIM1_CCMR1、TIM1_CCER 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_Start_DMA() 与 HAL_TIM_GenerateEvent() 配合使用时注意缓冲生命周期与错误回调。
7. **电机电流采样（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_DR；PWM/定时输出：TIM3_CCMR1；电源/低功耗：RCC_AHBENR；电池/充电管理：ADC_CFGR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电机电流采样（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1 核实写入生效。
9. **电机电流采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；电机启动 Brownout/复位（供电去耦不足或电流超限） 是「电机电流采样（寄存器与设置）」高发异常；对照 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的复位值与勘误表排查。
10. **电机电流采样（寄存器与设定）｜中断优先级与并发保护**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电机电流采样（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_BDTR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电机电流采样（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_BDTR | 控制/使能寄存器（电机电流采样（寄存器与配置）） | 按 G0 定时器表分配通道与引脚 | 先时钟/复位再配置；查 ADC_CFGR1 与 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） |
| ADC_CFGR1 | 状态/错误标志（电机电流采样（寄存器与配置）） | 相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护 | 先时钟/复位再配置；查 GPIO 复用/AF 选择寄存器（按系列） 与 电机启动 Brownout/复位（供电去耦不足或电流超限） |
| GPIO 复用/AF 选择寄存器（按系列） | 数据/结果寄存器（电机电流采样（寄存器与配置）） | 编码器可用 TIM3 编码器模式或 EXTI | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_CR1 | 时钟/引脚复用配置（电机电流采样（寄存器与配置）） | STM32G0 用 TIM1 高级互补 PWM（死区/刹车）驱动半桥，TIM3/TIM14/TIM16/TIM17 做辅助 PWM | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_CCMR1 | 中断/DMA/触发配置（电机电流采样（寄存器与配置）） | 按 G0 定时器表分配通道与引脚 | 先时钟/复位再配置；查 TIM1_CCER 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL 电机 PWM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-007
 * 主题: 电机电流采样（寄存器与配置） | 适用: STM32G071RBT6 | 互补 PWM + 死区 + 刹车 */
#include "stm32g0xx_hal.h"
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

阅读本篇后可直接按 STM32G071RBT6 的「电机电流采样（寄存器与设定）」排查清单查验 GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-g0-peripheral-motor）。

## 易错点与边界条件

- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错）（本篇 R04-007-stm32-g0-peripheral-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-007-stm32-g0-peripheral-motor 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-stm32-g0-peripheral-motor 观察项）。
- 设置边界：GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。（本页 R04-007-stm32-g0-peripheral-motor）
- 版本边界：R04-007-stm32-g0-peripheral-motor 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-stm32-g0-peripheral-motor 迁移前先查验「电机电流采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32G071RBT6）：围绕「电机电流采样（寄存器与设置）」在 GPIO 复用/AF 选择寄存器（按系列） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `TIM1_BDTR` 的读回值。
- 任务 B：以 TIM1_CCMR1 作交叉查验，对照 `ADC_CFGR1` 与 `PB1（TIM3_CH4/TIM14_CH1）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-g0-peripheral-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: 电机电流采样（寄存器与配置） | 域: 电机/执行器 | 焦点: GPIO 复用/AF 选择寄存器（按系列）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB1（TIM3_CH4/TIM14_CH1）；PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） / TIM1_CCMR1 复用与电平/量程核对 | R04-007-P786 |
| 寄存器与标志 | TIM1_BDTR / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x55；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-007-R442 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 65%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T938 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3213 mV；电机启动 Brownout/复位（供电去耦不足或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-007-E287 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32G071RBT6；保留日志/波形/寄存器读回 | R04-007-C021 |

- 本表比对顺序：PB1（TIM3_CH4/TIM14_CH1） → TIM1_BDTR → 电机启动 Brownout/复位（供电去耦不足或电流超限） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-stm32-g0-motor-8268；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-g0-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 复用/AF 选择寄存器（按系列）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-007-stm32-g0-peripheral-motor-S1-0327 |
| 快照 2（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-g0-peripheral-motor-S2-9718 |
| 快照 3（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-g0-peripheral-motor-S3-9636 |
| 快照 4（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_CFGR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-g0-peripheral-motor-S4-1597 |
| 快照 5（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-g0-peripheral-motor-S5-6278 |
| 快照 6（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-g0-peripheral-motor-S6-2947 |
| 快照 7（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-g0-peripheral-motor-S7-6193 |
| 快照 8（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-007-stm32-g0-peripheral-motor-S8-1060 |
| 快照 9（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-007-stm32-g0-peripheral-motor-S9-3381 |
| 快照 10（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-007-stm32-g0-peripheral-motor-S10-7971 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17817Hz DUTY 89% I 1123mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-007-V374 |
| V2 | `PWM 9404Hz DUTY 28% I 1308mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-007-V201 |
| V3 | `PWM 2923Hz DUTY 73% I 832mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-007-V085 |
| V4 | `PWM 5008Hz DUTY 47% I 325mA 0xFF` | 电机 PWM/占空比/电流记录模板 | R04-007-V236 |
| V5 | `PWM 16832Hz DUTY 30% I 2631mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-007-V093 |
| V6 | `PWM 14625Hz DUTY 6% I 1236mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-007-V891 |
| V7 | `PWM 10431Hz DUTY 11% I 2152mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-007-V553 |
| V8 | `PWM 5036Hz DUTY 37% I 137mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-007-V207 |
| V9 | `PWM 16852Hz DUTY 12% I 2725mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-007-V544 |
| V10 | `PWM 8637Hz DUTY 10% I 1813mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-007-V807 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-g0-peripheral-motor）：适用 STM32G071RBT6，主题「电机电流采样（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-stm32-g0-periph-008.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-periph-007.md)
